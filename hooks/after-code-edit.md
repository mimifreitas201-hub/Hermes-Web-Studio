# Hook: after code edit

When: a source file in the consumer site changed.

1. If TypeScript: `npx tsc --noEmit` (or the project's typecheck script).
2. If a linter exists: `npm run lint`.
3. If either fails, fix or report. Do not continue a happy-path narrative.
