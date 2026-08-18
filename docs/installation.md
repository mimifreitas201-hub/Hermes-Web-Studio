# Installation

## Requirements

- Git
- Python 3.11+
- [Hermes Agent](https://hermes-agent.nousresearch.com/docs/) for the supported runtime

## Install the toolkit into Hermes

```bash
git clone https://github.com/mimifreitas201-hub/Hermes-Web-Studio.git
cd Hermes-Web-Studio
python scripts/install.py --profile full
```

Profiles: `core`, `design`, `development`, `audit`, `full`.

This copies skills to `$HERMES_HOME/skills/web-studio/` and writes a bundle so Hermes can load `/web-studio-<profile>`.

Idempotent. Remove with:

```bash
python scripts/uninstall.py
```

### Why not only `hermes skills install`?

Hermes installs **one** `SKILL.md` URL at a time. That works for a single skill:

```bash
hermes skills install https://raw.githubusercontent.com/mimifreitas201-hub/Hermes-Web-Studio/main/skills/web-studio-supervisor/SKILL.md
```

The Python installer is what loads the **system** (many skills + a bundle + a profile).

## Validate this repo

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

## Use on a website project

1. Open the site repo in Hermes.
2. Ask for `/build-site` or `/build-landing`, or load `web-studio-supervisor`.
3. The agent should create `.web-studio/` in **that** repo from `context/templates/`.
4. Review locally. Publishing stays opt-in (`rules/publishing.md`).
