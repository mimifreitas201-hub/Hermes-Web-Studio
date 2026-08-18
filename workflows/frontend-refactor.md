# Workflow: frontend-refactor

## Trigger
“this file is huge”, inconsistent components, token drift.

## Inputs
Paths that hurt. Do not boil the ocean.

## Steps
1. Map current components (`architecture.md`).
2. Extract primitives vs sections.
3. Replace hardcoded values with tokens.
4. Keep visuals identical unless a listed defect is being fixed.
5. Build + browser smoke.

## Required skills
website-builder

## Optional skills
frontend-designer, browser-tester, ui-critic

## Validation
`tsc` / lint / build green. Screenshot parity on key pages.

## Completion
Smaller files, same product.
