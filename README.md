# Hermes Web Studio

**Agentic web development framework** — plan, design, build, critique, test, and prepare websites with AI coding agents.

v1 was a folder of skills. v2 is a small system: supervisor, specialist agents, skills, commands, workflows, shared project context, decision memory, rules, hooks, quality gates, templates, and an installer.

It is **not** a general coding harness. Hermes Web Studio only exists to make better websites.

> **Hermes Agent:** supported  
> **Claude Code, Codex, OpenCode, Gemini CLI:** planned

## Why it exists

Coding agents can emit a green `next build` and still ship a generic, broken-on-mobile page. This framework splits **code quality**, **functional quality**, and **visual quality**, and it refuses to treat a compiler as a design review.

## Features

- Supervisor that picks a **short** path (not every skill every time)
- Six agents that coordinate; fifteen skills that execute
- Commands such as `/build-site`, `/build-landing`, `/audit`, `/critique`, `/deploy-check`
- `.web-studio/` Markdown context so later sessions do not reverse decisions
- Shared rules (React, Next.js, UI, a11y, SEO, security, **publishing**)
- Visual quality loop: implement → run → inspect → critique → fix → test
- Lead capture (forms, optional quiz modal) without wiring Pixel/CRM unless asked
- Installer profiles: `core`, `design`, `development`, `audit`, `full`
- Catalog validator and CI

## Architecture

```
User → Supervisor → Context
                 → Agents → Skills
                 → Rules
                 → Workflows → Tooling → Tests → Quality gate
```

Details: [docs/architecture.md](docs/architecture.md)

## Skills

| Skill | Role |
|-------|------|
| `web-studio-supervisor` | Route the request |
| `website-planner` | Brief, sitemap, stack |
| `frontend-designer` | Tokens and direction |
| `template-selector` | Agency / SaaS / portfolio / local / ecommerce IA |
| `copywriter` | Specific copy |
| `website-builder` | Next.js / React / TS / Tailwind implementation |
| `landing-page-builder` | Conversion page |
| `lead-capture` | Forms, modal, WhatsApp link (number required) |
| `ui-critic` | Ranked visual defects |
| `responsive-fixer` | Overflow and breakpoints |
| `accessibility-auditor` | WCAG 2.1 AA |
| `seo-auditor` | Technical SEO |
| `browser-tester` | Real browser, or honest SKIP |
| `performance-optimizer` | Core Web Vitals |
| `deploy-preparer` | Ready checklist — does not deploy |

## Install

```bash
git clone https://github.com/mimifreitas201-hub/Hermes-Web-Studio.git
cd Hermes-Web-Studio
python scripts/install.py --profile full
```

Then in Hermes load `/web-studio-full` (or `/web-studio-core`, …).

Single skill via Hermes:

```bash
hermes skills install https://raw.githubusercontent.com/mimifreitas201-hub/Hermes-Web-Studio/main/skills/web-studio-supervisor/SKILL.md
```

Uninstall: `python scripts/uninstall.py`

Full notes: [docs/installation.md](docs/installation.md)

## Example

```
Build a complete website for a digital marketing agency.
Use Next.js, TypeScript and Tailwind.
Create a premium visual identity.
Test the website in the browser.
Audit mobile responsiveness, accessibility and SEO.
Iterate until there are no critical issues.
```

Do not connect Git hosting, domain, Pixel, WhatsApp API, or CRM unless the owner asks. Review locally first.

## Development

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

## Roadmap

See [ROADMAP.md](ROADMAP.md). Next useful work is a real consumer Playwright pack and harness adapters **when someone needs them**.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

Good first issues: documentation, a new **distinct** template, tests, a skill that is not a clone of an existing one.

## License

[MIT](LICENSE) © 2026 mimifreitas201-hub
