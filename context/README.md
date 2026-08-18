# Project context (consumer site)

When starting work on a website, create `.web-studio/` in **that project** (not in this toolkit repo) by copying every file from `context/templates/`.

Agents read these files before planning or coding. Update them when a decision sticks.

| File | Holds |
|------|--------|
| `project.md` | Goal, stack, sitemap, constraints |
| `brand.md` | Voice, visual identity, things to avoid |
| `audience.md` | Who the site is for |
| `design-system.md` | Pointers to tokens and component specs |
| `architecture.md` | Folder map, key modules |
| `decisions.md` | Append-only decision memory |
| `issues.md` | Known problems, ranked |
| `progress.md` | What already shipped |

Do not invent a vector database for this. Markdown is the memory.
