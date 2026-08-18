# Workflow: visual-polish

## Trigger
`/critique` or `/polish`.

## Inputs
Running site or screenshots.

## Steps
1. `ui-critic` only — produce the ranked list.
2. If `/critique`: stop and show the list.
3. If `/polish`: builder fixes CRITICAL then HIGH.
4. Re-critique changed views.
5. `responsive-fixer` + `browser-tester` on those views.

## Required skills
ui-critic

## Optional skills
website-builder, responsive-fixer, browser-tester

## Validation
CRITICAL = 0 after polish. User rejection (“ficou feio”) means stop, do not autodoodle.

## Completion
Review file in `.web-studio/reviews/`.
