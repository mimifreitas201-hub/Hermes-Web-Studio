# Shared Rules — Accessibility

Target: WCAG 2.1 AA on pages we ship.

## Must

- One H1 per page. No skipped heading levels.
- Labels on every input (`for`/`id` or wrapping label).
- Alt text on meaningful images. Empty alt on decorative images.
- Keyboard path through every flow. No traps.
- Visible focus. Contrast ≥ 4.5:1 for text, ≥ 3:1 for UI chrome.
- `lang` on `<html>`. Skip link to `#main`.
- `prefers-reduced-motion` honored.

## Do not

- Use color as the only indicator.
- Replace semantic HTML with ARIA theater.
- Change the visual identity just to chase a contrast ratio — adjust the token, keep the direction.

Full procedure lives in `skills/accessibility-auditor/SKILL.md`.
