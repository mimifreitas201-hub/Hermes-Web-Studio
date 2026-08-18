# Hook: before completion

When: about to tell the user the work is done.

1. Fill `quality/definition-of-done.md` for this request.
2. Production build if code changed.
3. Tests if the project has them.
4. Refuse to say “ready to publish” unless `/deploy-check` passed **and** the user asked to publish.
