# Workflow: redesign

## Trigger
`/redesign` or “this looks generic / wrong, keep the content.”

## Inputs
Existing repo. What to keep. What must change.

## Steps
1. Read current `.web-studio/decisions.md` and the live UI.
2. `ui-critic` on the current site (baseline).
3. `frontend-designer` new direction — write a DESIGN DECISION.
4. `website-planner` only if IA must change.
5. `website-builder` implements against tokens.
6. Quality loop on every changed route.

## Required skills
ui-critic, frontend-designer, website-builder, browser-tester

## Optional skills
website-planner, copywriter, responsive-fixer

## Validation
No silent stack rewrite. Identity matches the new decision, not a second random look.

## Completion
Decision recorded. Baseline issues closed or listed.
