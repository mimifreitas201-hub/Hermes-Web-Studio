# Definition of Done

A website is not done when the compiler is green. Score three axes.

## Code quality

| Check | Pass |
|-------|------|
| Production build | exit 0 |
| Typecheck (if TypeScript) | exit 0 |
| Lint | exit 0 (warnings allowed if listed) |
| Secrets in tree | 0 |

## Functional quality

| Check | Pass |
|-------|------|
| Critical runtime / page errors | 0 |
| Broken in-nav links | 0 |
| Critical console errors | 0 |
| Primary form validates | yes |
| Mobile / tablet / desktop nav usable | yes |

## Visual quality

| Check | Pass |
|-------|------|
| `ui-critic` CRITICAL | 0 |
| Horizontal overflow at 320 / 768 / 1440 | none |
| Visual QA against `.web-studio/brand.md` | pass |
| Accessibility CRITICAL | 0 |
| SEO CRITICAL | 0 |

## How to record

Write the table into `.web-studio/reviews/done.md` with PASS / FAIL / SKIP (and why skipped — e.g. no browser tool this session).

`SKIP` is honest. Pretending a skipped browser test passed is not.

## Complete-site vs small task

- **Full site / landing:** all three axes.
- **Single audit command:** only the relevant axis.
- **Copy-only change:** visual + functional smoke, not a full a11y suite.
