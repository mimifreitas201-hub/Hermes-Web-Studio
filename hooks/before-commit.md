# Hook: before commit

When: about to `git commit` in a consumer site or this repo.

1. `git status` — no `.env`, `*.pem`, key files.
2. Scan staged diff for secret patterns (`sk-`, `ghp_`, `AKIA`, `BEGIN PRIVATE`, `postgres://`).
3. Lint + typecheck if this is an application repo.
4. Conventional commit message. No secrets in the message.

Do not `git push --force` to `main`.
