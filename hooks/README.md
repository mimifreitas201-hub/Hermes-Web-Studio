# Hooks

These are **agent checklists**, not silent production deploys.

Hermes users may later map them to `hermes hooks` if they want. Until then, the supervisor runs the matching file after the event.

| Event | File | Allowed | Forbidden |
|-------|------|---------|-----------|
| After a code edit | `after-code-edit.md` | typecheck, lint | deploy |
| After a UI change | `after-ui-change.md` | open page, critique | ship |
| Before saying a task is complete | `before-completion.md` | build, tests, DoD table | fake PASS |
| Before commit | `before-commit.md` | secret scan, lint, typecheck | force-push |

No hook runs `git push`, host deploys, or destructive rm.
