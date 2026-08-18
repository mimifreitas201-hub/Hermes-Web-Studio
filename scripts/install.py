#!/usr/bin/env python3
"""Install Hermes Web Studio skills + optional Hermes bundles.

Idempotent. Safe to re-run. Does not deploy anything or read .env files.

Usage:
  python scripts/install.py
  python scripts/install.py --profile core
  python scripts/install.py --dry-run
  python scripts/install.py --hermes-home /path/to/hermes
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "framework.yaml"
MARKER_NAME = ".hermes-web-studio-install.json"

PROFILES = {
    "core": [
        "web-studio-supervisor",
        "website-planner",
        "frontend-designer",
        "website-builder",
        "browser-tester",
    ],
    "design": [
        "frontend-designer",
        "template-selector",
        "copywriter",
        "ui-critic",
        "lead-capture",
    ],
    "development": [
        "website-builder",
        "landing-page-builder",
        "lead-capture",
        "responsive-fixer",
        "browser-tester",
    ],
    "audit": [
        "ui-critic",
        "responsive-fixer",
        "seo-auditor",
        "accessibility-auditor",
        "performance-optimizer",
        "browser-tester",
    ],
    "full": None,  # all skills on disk
}


def hermes_home(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()
    import os

    env = os.environ.get("HERMES_HOME")
    if env:
        return Path(env).expanduser().resolve()
    # Windows packaged Hermes, then ~/.hermes
    win = Path.home() / "AppData" / "Local" / "hermes"
    if win.is_dir():
        return win
    return Path.home() / ".hermes"


def list_skill_names() -> list[str]:
    skills_dir = ROOT / "skills"
    names = []
    for child in sorted(skills_dir.iterdir()):
        if child.is_dir() and (child / "SKILL.md").is_file():
            names.append(child.name)
    return names


def resolve_profile(name: str) -> list[str]:
    if name not in PROFILES:
        raise SystemExit(f"Unknown profile {name!r}. Choose: {', '.join(PROFILES)}")
    listed = PROFILES[name]
    available = list_skill_names()
    if listed is None:
        return available
    missing = [s for s in listed if s not in available]
    if missing:
        raise SystemExit(f"Profile {name} references missing skills: {missing}")
    return listed


def write_bundle(dest: Path, profile: str, skills: list[str], dry: bool) -> Path:
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / f"web-studio-{profile}.yaml"
    body = (
        f"name: web-studio-{profile}\n"
        f"description: Hermes Web Studio ({profile}) — website plan/design/build/QA.\n"
        "skills:\n"
        + "".join(f"  - {s}\n" for s in skills)
        + "instruction: |\n"
        "  You are running Hermes Web Studio. Load rules/general.md and\n"
        "  rules/publishing.md from the toolkit if available. Do not publish\n"
        "  or connect Pixel/WhatsApp API/CRM/Git remotes without permission.\n"
        "  npm run build is not visual proof. Use the visual quality loop.\n"
    )
    if dry:
        print(f"DRY  write {path}")
    else:
        path.write_text(body, encoding="utf-8")
        print(f"OK   bundle {path}")
    return path


def install(profile: str, home: Path, dry: bool) -> None:
    skills = resolve_profile(profile)
    target_root = home / "skills" / "web-studio"
    bundles_dir = home / "skill-bundles"
    copied: list[str] = []

    for name in skills:
        src = ROOT / "skills" / name
        dst = target_root / name
        if dry:
            print(f"DRY  copy {src} -> {dst}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
            print(f"OK   skill  {name}")
        copied.append(name)

    bundle = write_bundle(bundles_dir, profile, skills, dry)
    marker = {
        "profile": profile,
        "skills": copied,
        "skill_root": str(target_root),
        "bundle": str(bundle),
        "installed_at": datetime.now(timezone.utc).isoformat(),
        "source": str(ROOT),
    }
    marker_path = bundles_dir / MARKER_NAME
    if dry:
        print(f"DRY  marker {marker_path}")
    else:
        bundles_dir.mkdir(parents=True, exist_ok=True)
        marker_path.write_text(json.dumps(marker, indent=2), encoding="utf-8")
        print(f"OK   marker {marker_path}")

    print()
    print(f"Profile: {profile}")
    print(f"Skills:  {len(skills)}")
    print(f"Home:    {home}")
    print("Invoke in Hermes: /web-studio-" + profile)
    print("Remove with: python scripts/uninstall.py")


def main() -> None:
    parser = argparse.ArgumentParser(description="Install Hermes Web Studio into Hermes Agent.")
    parser.add_argument("--profile", default="full", choices=sorted(PROFILES))
    parser.add_argument("--hermes-home", default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    home = hermes_home(args.hermes_home)
    if not args.dry_run:
        home.mkdir(parents=True, exist_ok=True)
    install(args.profile, home, args.dry_run)


if __name__ == "__main__":
    sys.exit(main() or 0)
