# Architecture

Hermes Web Studio is an **agentic web development framework**. It is not a general coding harness and not a visual site builder.

```
User
 │
 ▼
Supervisor          commands/ + workflows/
 │
 ├── .web-studio/   shared project context + decisions
 │
 ├── Agents         coordinate
 │      └── Skills  execute
 │
 ├── Rules          shared policy (do not paste into every skill)
 │
 └── Quality loop   implement → run → inspect → critique → fix → test
        │
        ▼
     scripts/       install + validate
        │
        ▼
   Quality gate     code / functional / visual
```

## Layers

| Layer | Job |
|-------|-----|
| **Command** | Named user intent (`/build-landing`) |
| **Workflow** | Ordered steps, required vs optional skills |
| **Agent** | Stance + which skills to load |
| **Skill** | Procedure an agent follows |
| **Rule** | Policy reused by many skills |
| **Context** | Markdown memory in the **consumer** site |
| **Hook** | Checklist after edit / before commit / before “done” |
| **Template** | Starting IA for a business type |

## Three quality axes

`npm run build` is **code** quality only. Functional quality needs a browser (or an honest SKIP). Visual quality needs critique of the rendered page.

See `quality/definition-of-done.md` and `quality/visual-quality-loop.md`.

## Compatibility

| Harness | Status |
|---------|--------|
| Hermes Agent | Supported (`scripts/install.py`, skills, bundles) |
| Claude Code / Codex / OpenCode / Gemini CLI | Planned — do not claim adapters exist |

Folder `adapters/hermes/` documents the supported path. Empty promises are not adapters.

## What we refused to copy

Generalist harnesses ship dozens of unrelated agents and hundreds of skills. This repo only adds a layer when it changes how a website gets built, reviewed, or prepared for deploy.
