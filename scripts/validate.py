#!/usr/bin/env python3
"""Validate Hermes Web Studio catalog, skills, and cross-references."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_NAME = 64
MAX_DESC = 1024
SECRET_HINTS = (
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----\s+[A-Za-z0-9+/=\n]{40,}"),
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        raise ValueError("SKILL.md must start with ---")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("SKILL.md frontmatter not closed")
    raw = text[3:end].strip()
    meta: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith(" ") or line.startswith("\t"):
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    body = text[end + 4 :]
    return meta, body


def yaml_string_list(text: str, key: str) -> list[str]:
    """Pull a simple YAML list of scalars under `key:` from framework.yaml."""
    lines = text.splitlines()
    items: list[str] = []
    capture = False
    indent = None
    for line in lines:
        if re.match(rf"^{re.escape(key)}:\s*$", line):
            capture = True
            continue
        if capture:
            if line and not line[0].isspace() and not line.startswith("-"):
                break
            m = re.match(r"^(\s+)-\s+(\S+)\s*$", line)
            if m:
                indent = len(m.group(1)) if indent is None else indent
                if len(m.group(1)) == indent:
                    items.append(m.group(2))
    return items


def yaml_ids(text: str, key: str) -> list[str]:
    """Pull `id:` values under a top-level mapping list (agents, commands)."""
    lines = text.splitlines()
    ids: list[str] = []
    capture = False
    for i, line in enumerate(lines):
        if re.match(rf"^{re.escape(key)}:\s*$", line):
            capture = True
            continue
        if capture:
            if line and not line[0].isspace():
                break
            m = re.match(r"^\s+-\s+id:\s+(\S+)\s*$", line)
            if m:
                ids.append(m.group(1))
    return ids


def collect_md_links(text: str) -> list[str]:
    return re.findall(r"\[[^\]]*\]\(([^)]+)\)", text)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    catalog_path = ROOT / "framework.yaml"
    if not catalog_path.is_file():
        print("FAIL  framework.yaml missing")
        return 1
    catalog = catalog_path.read_text(encoding="utf-8")

    skill_dirs = sorted(
        p for p in (ROOT / "skills").iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    skill_names = [p.name for p in skill_dirs]
    if len(skill_names) != len(set(skill_names)):
        errors.append("Duplicate skill directory names")

    listed_skills = yaml_string_list(catalog, "skills")
    if listed_skills and sorted(listed_skills) != sorted(skill_names):
        only_catalog = sorted(set(listed_skills) - set(skill_names))
        only_disk = sorted(set(skill_names) - set(listed_skills))
        if only_catalog:
            errors.append(f"framework.yaml skills missing on disk: {only_catalog}")
        if only_disk:
            errors.append(f"skills on disk not in framework.yaml: {only_disk}")

    related_re = re.compile(r"related_skills:\s*\[([^\]]*)\]")

    for folder in skill_dirs:
        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{folder.name}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"{folder.name}: SKILL.md is empty")
            continue
        try:
            meta, body = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{folder.name}: {exc}")
            continue
        name = meta.get("name", "")
        desc = meta.get("description", "")
        if not name:
            errors.append(f"{folder.name}: missing name")
        elif name != folder.name:
            errors.append(f"{folder.name}: name {name!r} != directory")
        if len(name) > MAX_NAME:
            errors.append(f"{folder.name}: name longer than {MAX_NAME}")
        if not desc:
            errors.append(f"{folder.name}: missing description")
        elif len(desc) > MAX_DESC:
            errors.append(f"{folder.name}: description longer than {MAX_DESC}")
        if not body.strip():
            errors.append(f"{folder.name}: empty body")
        rel_m = related_re.search(text)
        if rel_m:
            rels = [p.strip() for p in rel_m.group(1).split(",") if p.strip()]
            for rel in rels:
                if rel not in skill_names:
                    errors.append(f"{folder.name}: related_skills unknown {rel!r}")
        for pat in SECRET_HINTS:
            if pat.search(text):
                errors.append(f"{folder.name}: possible secret material in SKILL.md")

    # Agents / commands / workflows / rules exist and are non-empty
    for group, listed in (
        ("agents", yaml_ids(catalog, "agents")),
        ("commands", yaml_ids(catalog, "commands")),
        ("workflows", yaml_string_list(catalog, "workflows")),
        ("rules", yaml_string_list(catalog, "rules")),
    ):
        folder = ROOT / group
        if not folder.is_dir():
            errors.append(f"missing directory {group}/")
            continue
        disk = {p.stem for p in folder.glob("*.md") if p.name != "README.md"}
        if listed:
            missing = set(listed) - disk
            extra = disk - set(listed)
            if missing:
                errors.append(f"{group}: catalog ids missing files: {sorted(missing)}")
            if extra:
                warnings.append(f"{group}: files not in catalog: {sorted(extra)}")
        for md in folder.glob("*.md"):
            if md.stat().st_size == 0:
                errors.append(f"{md.relative_to(ROOT)} is empty")

    # Workflows/commands/agents must only mention existing skills when they list them
    skill_token = re.compile(
        r"`([a-z0-9-]+)`|(?:skills?|Skills)(?:\s*\(required\)|\s*\(optional\))?\s*\n((?:[^\n]+\n)+)"
    )
    mentioned = re.compile(r"\b(" + "|".join(re.escape(s) for s in skill_names) + r")\b")
    for folder_name in ("workflows", "commands", "agents"):
        folder = ROOT / folder_name
        if not folder.is_dir():
            continue
        for md in folder.glob("*.md"):
            text = md.read_text(encoding="utf-8")
            for token in mentioned.findall(text):
                if token not in skill_names:
                    errors.append(f"{md.relative_to(ROOT)} references unknown skill {token}")

    # Internal relative links that look like repo paths
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for href in collect_md_links(text):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = (md.parent / href.split("#", 1)[0]).resolve()
            try:
                target.relative_to(ROOT.resolve())
            except ValueError:
                continue
            if href.split("#", 1)[0] and not target.exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {href}")

    print(f"Skills:    {len(skill_names)}")
    print(f"Errors:    {len(errors)}")
    print(f"Warnings:  {len(warnings)}")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"FAIL  {e}")
    if errors:
        return 1
    print("OK    catalog valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
