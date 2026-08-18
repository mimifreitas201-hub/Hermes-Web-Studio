# Workflow: bug-fix

## Trigger
`/fix-responsive`, `/test-browser`, or a concrete bug.

## Inputs
Repro, viewport, expected vs actual.

## Steps
1. Reproduce first (`browser-tester` or described steps).
2. Smallest fix (`responsive-fixer` or `website-builder`).
3. Re-test the repro and one nearby flow.
4. Log in `issues.md` if it stays open.

## Required skills
browser-tester

## Optional skills
responsive-fixer, website-builder

## Validation
Repro no longer fails. No drive-by refactors.

## Completion
Issue closed or documented.
