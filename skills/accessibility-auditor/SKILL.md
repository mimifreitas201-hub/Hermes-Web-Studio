---
name: accessibility-auditor
description: Use when auditing a website for WCAG 2.1 AA compliance. Checks contrast, headings, labels, alt text, keyboard navigation, focus management, ARIA, semantics, forms, and navigation. Fixes issues while preserving design intent.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [accessibility, wcag, a11y, compliance, audit, inclusive-design]
    related_skills: [website-builder, ui-critic, responsive-fixer, browser-tester]
---

# Accessibility Auditor

The Accessibility Auditor verifies WCAG 2.1 AA compliance across a website. It identifies violations and provides specific fixes that preserve the visual design intent.

## When to Use

- After `responsive-fixer` passes (don't audit broken layouts)
- Before `browser-tester` (accessibility bugs block user flows)
- When the user requires compliance (legal, enterprise, government)
- As a quality gate in the supervisor pipeline

## Don't Use For

- Visual design critique (→ `ui-critic`)
- Responsive layout fixes (→ `responsive-fixer`)
- SEO audits (→ `seo-auditor`)

## WCAG 2.1 AA Checklist

### 1. Perceivable

#### 1.1 Non-text Content (1.1.1)
- [ ] All images have `alt` text (decorative: `alt=""`)
- [ ] SVGs/icons have `aria-hidden="true"` + text alternative or `aria-label`
- [ ] Charts/graphs have data table or text summary
- [ ] Audio/video has captions/transcripts
- [ ] CAPTCHAs have alternatives

#### 1.2 Time-based Media (1.2.1-1.2.5)
- [ ] Video has captions
- [ ] Audio has transcript
- [ ] Live video has live captions
- [ ] Audio description for video (if visual info not in audio)

#### 1.3 Adaptable (1.3.1-1.3.5)
- [ ] Semantic HTML (header, nav, main, section, article, aside, footer)
- [ ] Heading hierarchy (h1-h6, no skips)
- [ ] Labels associated with inputs (`<label for>` or wrapping)
- [ ] Fieldsets/legends for grouped inputs
- [ ] Tables have `<caption>`, `<th scope="col|row">`
- [ ] ARIA landmarks not duplicating semantic elements

#### 1.4 Distinguishable (1.4.1-1.4.13)
- [ ] **Color not sole indicator** — Links have underline/border, not just color
- [ ] **Contrast ≥ 4.5:1** — Text, icons, borders, focus indicators
- [ ] **Large text ≥ 3:1** — 18pt+ or 14pt+ bold
- [ ] **UI components ≥ 3:1** — Borders, focus rings, icons
- [ ] **Text resize 200%** — No loss of content/function (test browser zoom)
- [ ] **Images of text** — Avoid; if used, alt = text content
- [ ] **Reflow** — No horizontal scroll at 320px (320 CSS px)
- [ ] **Text spacing** — Line height 1.5, paragraph 2×, letter 0.12×, word 0.16×
- [ ] **Content on hover/focus** — Dismissible, hoverable, persistent

### 2. Operable

#### 2.1 Keyboard Accessible (2.1.1-2.1.4)
- [ ] All functionality via keyboard
- [ ] No keyboard traps
- [ ] Focus order logical (DOM order = visual order)
- [ ] Focus visible on all interactive elements
- [ ] Skip link: "Skip to main content" (first focusable)

#### 2.2 Enough Time (2.2.1-2.2.6)
- [ ] Auto-advancing content: pause/stop/hide
- [ ] Session timeout: warning + extend option
- [ ] No time limits on forms (or generous)

#### 2.3 Seizures (2.3.1-2.3.2)
- [ ] No flash > 3Hz
- [ ] Reduced motion respected (`prefers-reduced-motion`)

#### 2.4 Navigable (2.4.1-2.4.11)
- [ ] **Page title** descriptive (`<title>`)
- [ ] **Headings** describe section content
- [ ] **Labels** describe purpose
- [ ] **Multiple ways** to find pages (nav, search, sitemap)
- [ ] **Focus visible** — Custom focus styles ≥ 2px, 3:1 contrast
- [ ] **Location** — Breadcrumbs, active nav state
- [ ] **Link purpose** — Clear from link text alone (no "Click here")

### 3. Understandable

#### 3.1 Readable (3.1.1-3.1.2)
- [ ] `lang` attribute on `<html>`
- [ ] Language changes marked (`lang` on elements)

#### 3.2 Predictable (3.2.1-3.2.4)
- [ ] No context change on focus
- [ ] No context change on input (unless warned)
- [ ] Consistent navigation order
- [ ] Consistent identification (same component = same label)

#### 3.3 Input Assistance (3.3.1-3.3.4)
- [ ] Errors identified + described in text
- [ ] Labels/instructions for inputs
- [ ] Error suggestions (how to fix)
- [ ] Error prevention (review/confirm/reversible) for legal/financial/data

### 4. Robust

#### 4.1 Compatible (4.1.1-4.1.3)
- [ ] Valid HTML (no duplicate IDs, proper nesting)
- [ ] ARIA roles/state/properties valid
- [ ] Status messages announced (aria-live, role=status/alert)
- [ ] Custom components: name, role, value exposed

## Testing Tools & Methods

### Automated (run first)
```bash
# axe-core via Playwright
npx playwright test --project=accessibility

# Or in browser console
# axe-core bookmarklet or extension
```

### Manual Testing (required)
1. **Keyboard only** — Tab through entire site, verify:
   - Focus visible everywhere
   - No traps
   - Skip link works
   - All interactions work (menus, modals, tabs, accordions, forms)

2. **Screen reader** — NVDA (Windows), VoiceOver (Mac), Orca (Linux):
   - Navigate by headings (H)
   - Navigate by landmarks (D)
   - Form mode (labels announced)
   - Images (alt read)
   - Dynamic content (announced)

3. **Zoom 200%** — Browser zoom (not text-only):
   - No horizontal scroll
   - All content readable
   - No overlapping

4. **High contrast mode** — Windows HCM / Mac increase contrast:
   - Borders visible
   - Focus rings visible
   - Text readable

## Common Violations & Fixes

| Violation | Location | Fix |
|-----------|----------|-----|
| Missing alt | Images | `alt="Description"` or `alt=""` (decorative) |
| Low contrast | Text on bg | Darken text or lighten bg to 4.5:1 |
| No focus ring | Buttons, links | `focus-visible:ring-2 focus-visible:ring-accent` |
| Heading skip | H1 → H3 | Insert H2 or restructure |
| Input no label | Forms | `<label for="id">` + `id="id"` on input |
| Color only | Links | Add `underline` or `border-bottom` |
| No skip link | Layout | `<a href="#main" class="skip-link">Skip to content</a>` |
| ARIA misuse | Custom components | Use semantic HTML first; ARIA only when needed |
| Modal no trap | Dialogs | Focus trap, Escape closes, return focus |
| Form errors not announced | Forms | `aria-live="polite"` on error container |

## Output Report

Create `.web-studio/reviews/accessibility-report.md`:

```markdown
# Accessibility Audit Report (WCAG 2.1 AA)

## Project: [Name]
## Date: [Date]
## Standard: WCAG 2.1 Level AA
## Tools: axe-core, keyboard testing, NVDA/VoiceOver, 200% zoom

---

## Summary

| Principle | Pass | Fail | Cannot Tell |
|-----------|------|------|-------------|
| Perceivable | 18 | 3 | 0 |
| Operable | 15 | 2 | 0 |
| Understandable | 12 | 1 | 0 |
| Robust | 8 | 1 | 0 |
| **Total** | **53** | **7** | **0** |

---

## Failures (Must Fix)

### 1.4.3 Contrast (Minimum) — FAIL
**Elements**: 3
- Secondary text on light bg: 3.2:1 (needs 4.5:1)
- Border on input: 2.8:1 (needs 3:1)
- Focus ring on ghost button: 2.1:1 (needs 3:1)
**Fix**: Update design tokens: `--color-text-secondary: #404040`, `--color-border: #A0A0A0`, `--color-focus-ring: #0066CC`

### 2.4.7 Focus Visible — FAIL
**Elements**: 5
- Custom carousel arrows
- Tab panel triggers
- Accordion triggers
- Mobile menu button
- Toast dismiss button
**Fix**: Add `focus-visible:ring-2 focus-visible:ring-accent focus-visible:ring-offset-2` to all

### 1.3.1 Info and Relationships — FAIL
**Elements**: 2
- Form fieldset missing for radio group
- Table missing column headers scope
**Fix**: Add `<fieldset><legend>` + `scope="col"` on `<th>`

---

## Warnings (Should Fix)

### 1.4.11 Non-text Contrast — WARNING
**Elements**: Icon buttons in header (2.5:1)
**Fix**: Increase icon stroke weight or darken color

### 2.4.4 Link Purpose — WARNING
**Elements**: "Read more" links in blog cards (3 instances)
**Fix**: Add `aria-label="Read more about {title}"` or visually hidden text

---

## Passed (Verified)

- ✅ 1.1.1 All images have appropriate alt text
- ✅ 1.3.1 Heading hierarchy correct (H1→H2→H3)
- ✅ 2.1.1 Keyboard accessible (all flows work)
- ✅ 2.4.1 Skip link present and functional
- ✅ 3.1.1 Page lang="en" set
- ✅ 4.1.1 Valid HTML (no duplicate IDs)
- ✅ 4.1.3 Status messages announced (form errors, toasts)
- ✅ Reduced motion respected (animations disabled)

---

## Verdict: CONDITIONAL PASS
Fix 7 failures before deploy. Estimated effort: 2-3 hours.
```

## Integration

Called by `web-studio-supervisor` after `responsive-fixer`, before `seo-auditor`.

Inputs:
- Build directory (dev server)
- `design/tokens.json` (contrast values)
- `browser-tester` for keyboard/screen reader testing

Outputs:
- `.web-studio/reviews/accessibility-report.md`
- Fixes applied to `build/` or passed to `website-builder`

## Common Pitfalls

1. **Only running axe-core** → Catches ~30% of issues. Manual testing required.
2. **Testing only desktop** → Mobile keyboard (virtual) behaves differently.
3. **Ignoring focus order** → DOM order must match visual order.
4. **Fixing contrast by changing design** → Adjust tokens, not design intent.
5. **No skip link** → Easy win, often missed.
6. **ARIA over semantic** → Use `<button>`, not `<div role="button">`.

## Verification Checklist

- [ ] Automated axe-core scan: 0 violations
- [ ] Keyboard navigation: full site, no traps, focus visible
- [ ] Screen reader: headings, landmarks, forms, images, live regions
- [ ] 200% zoom: no horizontal scroll, content readable
- [ ] High contrast mode: borders, focus, text visible
- [ ] All 7 failure categories checked
- [ ] Report written with specific element locations and fixes
- [ ] Verdict clear: PASS / CONDITIONAL PASS / FAIL