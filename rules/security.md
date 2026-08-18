# Shared Rules — Security

## Secrets

- `.env` and `.env.*` stay out of git. Commit `.env.example` with empty values only.
- Never paste a live key, token, or connection string into chat, commits, or reports. Redact to last 4 characters if a hint is required.
- Scan staged files for `sk-`, `ghp_`, `AKIA`, `-----BEGIN`, `postgres://`, `mongodb+srv://` before commit.

## Shell

Do not run, suggest, or automate:

- `rm -rf` on a home, drive, or repo root
- `git push --force` to a shared default branch
- dropping databases
- chmod 777
- piping remote scripts to a shell unless the user named that installer

## Deploy

- Deployment, domain connect, and production env changes require an explicit user yes.
- Preview/staging is the default destination.

## Dependencies

- Do not add a package to hide a one-liner.
- Run `npm audit` before a production checklist. Critical/high must be addressed or explicitly accepted by the user.
