# Contributing

Thanks for helping a website-focused agent framework stay small and useful.

## Setup

```bash
git clone https://github.com/mimifreitas201-hub/Hermes-Web-Studio.git
cd Hermes-Web-Studio
python scripts/validate.py
python -m unittest discover -s tests -v
```

## Folder rules

| Add a… | Put it in | Also |
|--------|-----------|------|
| Skill | `skills/<name>/SKILL.md` | Register in `framework.yaml` |
| Agent | `agents/<name>.md` | Register; agents coordinate, they do not replace skills |
| Command | `commands/<name>.md` | Point at a workflow |
| Workflow | `workflows/<name>.md` | List real skill ids |
| Rule | `rules/<name>.md` | Register; keep it short |
| Site template | `templates/<type>/TEMPLATE.md` | Different IA, not a recolor |

Scaffolds: `extending/`.

## Skill conventions

- Frontmatter starts at byte 0 with `---`
- `name` matches the directory
- `description` starts with “Use when …”
- When / don’t / process / output / pitfalls
- Link `rules/*` instead of pasting policy
- English in repo files

## Pull requests

1. One concern per PR.
2. `python scripts/validate.py` and tests stay green.
3. Do not document adapters that do not exist.
4. Do not add an agent that is just a renamed skill.

Labels we use: `good first issue`, `help wanted`, `bug`, `enhancement`, `new-skill`, `template`, `documentation`.
