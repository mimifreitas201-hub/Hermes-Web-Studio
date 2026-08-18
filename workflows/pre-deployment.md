# Workflow: pre-deployment

## Trigger
`/deploy-check` or “prepare to ship”.

## Inputs
Production-like build, intended host.

## Steps
1. Confirm publish was **not** requested — this workflow stops at ready.
2. `deploy-preparer` checklist.
3. Secret scan + `.gitignore`.
4. Build, typecheck, lint.
5. Optional performance snapshot.
6. Write `.web-studio/reviews/deploy-checklist.md`.

## Required skills
deploy-preparer

## Optional skills
performance-optimizer, browser-tester

## Validation
`rules/security.md` + `rules/publishing.md`.

## Completion
Checklist PASS. Deploy happens only after a separate, explicit yes.
