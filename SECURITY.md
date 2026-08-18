# Security

## This repository

Hermes Web Studio is documentation, skills, and small Python scripts. It should never ship live secrets.

If you find a secret in git history, open a [private advisory](https://github.com/mimifreitas201-hub/Hermes-Web-Studio/security/advisories/new) if available, or an issue without pasting the secret.

## What the toolkit must not do

- Commit `.env` or keys
- Print full tokens in logs
- Deploy or force-push without the operator
- Run destructive shell by default

See `rules/security.md` and `hooks/before-commit.md`.

## Consumer sites

A site built **with** this toolkit is the operator’s responsibility. Run `/deploy-check` before any production host.
