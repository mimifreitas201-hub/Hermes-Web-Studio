# /deploy-check

## Objective
Production readiness checklist. Does not deploy.

## Agents
deployment-engineer

## Skills (required)
deploy-preparer

## Rules
`rules/security.md`, `rules/publishing.md`

## Workflow
`workflows/pre-deployment.md`

## Definition of done
Build, typecheck, lint, secret scan, `.env.example`. Explicit user yes required before any host publish.
