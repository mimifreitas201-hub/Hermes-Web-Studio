#!/usr/bin/env python3
"""Remove a previous Hermes Web Studio install (skills + bundle + marker)."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

# Reuse home detection from installer
sys.path.insert(0, str(Path(__file__).resolve().parent))
from install import MARKER_NAME, hermes_home  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Uninstall Hermes Web Studio from Hermes Agent.")
    parser.add_argument("--hermes-home", default=None)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    home = hermes_home(args.hermes_home)
    marker_path = home / "skill-bundles" / MARKER_NAME
    if not marker_path.is_file():
        # Still try the conventional skill root
        skill_root = home / "skills" / "web-studio"
        if skill_root.is_dir():
            if args.dry_run:
                print(f"DRY  rmtree {skill_root}")
            else:
                shutil.rmtree(skill_root)
                print(f"OK   removed {skill_root}")
        else:
            print("Nothing to uninstall (no marker, no skills/web-studio).")
        return

    marker = json.loads(marker_path.read_text(encoding="utf-8"))
    skill_root = Path(marker.get("skill_root") or (home / "skills" / "web-studio"))
    bundle = Path(marker["bundle"]) if marker.get("bundle") else None

    if skill_root.is_dir():
        if args.dry_run:
            print(f"DRY  rmtree {skill_root}")
        else:
            shutil.rmtree(skill_root)
            print(f"OK   removed {skill_root}")

    if bundle and bundle.is_file():
        if args.dry_run:
            print(f"DRY  unlink {bundle}")
        else:
            bundle.unlink()
            print(f"OK   removed {bundle}")

    if args.dry_run:
        print(f"DRY  unlink {marker_path}")
    else:
        marker_path.unlink()
        print(f"OK   removed {marker_path}")


if __name__ == "__main__":
    sys.exit(main() or 0)
