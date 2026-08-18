# Shared Rules — TypeScript

- `strict: true`.
- No `any`. Use `unknown` and narrow.
- Export types next to the module that owns them.
- Content objects are typed (or `as const`) so pages cannot drift from copy.
- Prefer discriminated unions over boolean soup.
- `tsc --noEmit` is a required code-quality gate for TS projects.
