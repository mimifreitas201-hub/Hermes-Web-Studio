# Workflow: full-audit

## Trigger
`/audit` or “is this ready?”

## Inputs
Dev server URL or project path.

## Steps
1. `browser-tester` (functional + console).
2. `ui-critic`.
3. `responsive-fixer` (report; fix only if asked).
4. `accessibility-auditor`.
5. `seo-auditor`.
6. `performance-optimizer` (measure; change only if asked).
7. Roll up into `issues.md` and `reviews/done.md`.

## Required skills
browser-tester, ui-critic, accessibility-auditor, seo-auditor

## Optional skills
responsive-fixer, performance-optimizer

## Validation
Every area has a file. SKIP explained.

## Completion
Owner has a single prioritized backlog.
