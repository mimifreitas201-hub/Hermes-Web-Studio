# Hook: after UI change

When: markup, CSS, tokens, or images that affect the rendered page changed.

1. Ensure the dev server is running.
2. If a browser tool exists: open the changed route, capture, look.
3. Run a short `ui-critic` pass on that view (not the whole site).
4. Check 320px overflow on the changed view.
5. Follow `quality/visual-quality-loop.md`.

If no browser tool: mark visual checks SKIP.
