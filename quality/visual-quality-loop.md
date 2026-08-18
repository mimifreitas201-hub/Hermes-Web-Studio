# Visual quality loop

This loop is the product. Code-only delivery is incomplete.

```
IMPLEMENT
   ↓
RUN locally (dev server)
   ↓
OPEN in a browser (or capture if computer-use / Playwright exists)
   ↓
INSPECT (layout, type, contrast, empty states)
   ↓
CRITIQUE (ui-critic — find problems, do not congratulate)
   ↓
FIX (web-builder / responsive-fixer)
   ↓
TEST RESPONSIVE (320, 768, 1440 minimum)
   ↓
TEST FUNCTIONALITY (links, buttons, forms, console)
   ↓
REPEAT until CRITICAL = 0 and HIGH ≤ 2
```

## Roles (do not collapse)

| Step | Who |
|------|-----|
| Implement | web-builder |
| Critique | visual-director + ui-critic |
| Fix | web-builder |
| Break it | qa-engineer |
| Call done | web-studio-supervisor against `definition-of-done.md` |

The same agent may wear two hats in a small session, but it must **change stance**: builder vs critic. The critique pass starts from the rendered page, not from the JSX.

## If no browser is available

1. Still run the dev server and report the URL.
2. Mark visual/functional gates as SKIP with reason.
3. Do not write PASS for those gates.
4. Ask the user to look, or retry when a browser tool is present.

## Stop condition

- CRITICAL visual, a11y, SEO, runtime = 0
- No horizontal scroll on the agreed viewports
- Primary CTA visible and working
- Owner did not reject the look (if they said it is ugly, do not silently redesign — wait)
