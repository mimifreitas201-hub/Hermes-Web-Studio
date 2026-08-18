"""Tests for the Hermes Web Studio catalog validator and installer."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
VALIDATE = SCRIPTS / "validate.py"
INSTALL = SCRIPTS / "install.py"
UNINSTALL = SCRIPTS / "uninstall.py"


class ValidateCatalogTests(unittest.TestCase):
    def test_repo_validates(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VALIDATE)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("OK", proc.stdout)

    def test_every_skill_has_skill_md(self) -> None:
        skills = ROOT / "skills"
        folders = [p for p in skills.iterdir() if p.is_dir()]
        self.assertGreaterEqual(len(folders), 14)
        for folder in folders:
            self.assertTrue((folder / "SKILL.md").is_file(), folder.name)
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---"), folder.name)
            self.assertIn("name:", text)
            self.assertIn("description:", text)

    def test_framework_lists_match_disk(self) -> None:
        catalog = (ROOT / "framework.yaml").read_text(encoding="utf-8")
        self.assertIn("version:", catalog)
        for name in ("web-studio-supervisor", "lead-capture", "browser-tester"):
            self.assertIn(name, catalog)

    def test_no_empty_markdown(self) -> None:
        empties = []
        for md in ROOT.rglob("*.md"):
            if ".git" in md.parts:
                continue
            if md.stat().st_size == 0:
                empties.append(str(md.relative_to(ROOT)))
        self.assertEqual(empties, [])


class InstallerTests(unittest.TestCase):
    def test_dry_run_core_profile(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(INSTALL), "--profile", "core", "--dry-run", "--hermes-home", tempfile.mkdtemp()],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("core", proc.stdout)

    def test_install_and_uninstall_roundtrip(self) -> None:
        home = Path(tempfile.mkdtemp())
        inst = subprocess.run(
            [sys.executable, str(INSTALL), "--profile", "audit", "--hermes-home", str(home)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(inst.returncode, 0, msg=inst.stdout + inst.stderr)
        self.assertTrue((home / "skills" / "web-studio" / "ui-critic" / "SKILL.md").is_file())
        self.assertTrue((home / "skill-bundles" / "web-studio-audit.yaml").is_file())
        self.assertFalse((home / "skills" / "web-studio" / "website-builder").exists())

        un = subprocess.run(
            [sys.executable, str(UNINSTALL), "--hermes-home", str(home)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(un.returncode, 0, msg=un.stdout + un.stderr)
        self.assertFalse((home / "skills" / "web-studio").exists())
        self.assertFalse((home / "skill-bundles" / "web-studio-audit.yaml").exists())


if __name__ == "__main__":
    unittest.main()
