---
name: responsive-fixer
description: Use when testing and fixing responsive behavior across mobile, tablet, desktop, and large screens. Verifies no horizontal overflow, proper touch targets, readable text, functional navigation, and natural responsive behavior without excessive breakpoints.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [responsive, mobile, tablet, desktop, breakpoints, cross-device, css]
    related_skills: [website-builder, ui-critic, browser-tester, frontend-designer]
---

# Responsive Fixer

The Responsive Fixer systematically tests and corrects a website across all viewport sizes. It prefers natural, fluid responsive behavior over brittle breakpoint-heavy approaches.

## When to Use

- After `website-builder` or `landing-page-builder` completes
- After `ui-critic` passes (don't fix responsiveness on broken designs)
- When the user reports mobile/tablet issues
- As a quality gate before browser testing

## Don't Use For

- Initial implementation (→ `website-builder`)
- Design decisions (→ `frontend-designer`)
- Accessibility (→ `accessibility-auditor`)

## Test Breakpoints

| Breakpoint | Width | Device Category | Key Checks |
|------------|-------|-----------------|------------|
| Mobile S | 320px | Small phones (iPhone SE) | No overflow, touch targets, text readable |
| Mobile M | 375px | Standard phones (iPhone 12+) | Hero layout, nav drawer, forms |
| Mobile L | 428px | Large phones (iPhone 14 Pro Max) | Content spacing, button groups |
| Tablet | 768px | iPad portrait | 2-col grids, sidebar behavior |
| Tablet L | 1024px | iPad landscape / small laptop | Nav expands, 3-col grids |
| Desktop | 1440px | Standard desktop | Max container, comfortable reading |
| Large | 1920px | Large desktop | Full-width elements, hero scale |
| XL | 2560px | Ultra-wide | Content not stretched, max-widths respected |

## Testing Process

### 1. Automated Viewport Testing

Use `browser-tester` to capture screenshots at each breakpoint:
```bash
# For each breakpoint, capture:
# - Homepage (full page)
# - Key inner page (services, case study, blog post)
# - Contact/form page
# - Mobile menu open state
```

### 2. Systematic Checklist per Breakpoint

#### Mobile (320px - 428px)
- [ ] **No horizontal scroll** — `html, body { overflow-x: hidden }` not masking real overflow
- [ ] **Touch targets ≥ 44×44px** — Buttons, links, form inputs, nav items
- [ ] **Text readable without zoom** — Body ≥ 16px, line-height ≥ 1.5
- [ ] **Hero fits** — Headline wraps naturally, CTA stacks full-width
- [ ] **Navigation** — Hamburger menu opens drawer, closes on link click, backdrop click, Escape
- [ ] **Forms** — Inputs full-width, labels above, errors visible, keyboard types correct
- [ ] **Images** — `next/image` with `sizes` prop, no layout shift
- [ ] **Cards** — Stack single column, consistent padding
- [ ] **Tables** — Horizontal scroll wrapper OR card layout transform
- [ ] **Footer** — Stacks, newsletter full-width, links grouped

#### Tablet (768px - 1024px)
- [ ] **2-column grids activate** — Features, services, testimonials
- [ ] **Hero** — Side-by-side layout (text left, visual right)
- [ ] **Navigation** — May show inline links + hamburger, or full inline
- [ ] **Sidebar** — Collapsible or overlay
- [ ] **Cards** — 2-per-row where appropriate
- [ ] **Forms** — Side-by-side fields (name/email) where space allows

#### Desktop (1440px+)
- [ ] **Container max-width respected** — Content not stretched to 1920px
- [ ] **3-4 column grids** — Features, case studies, team
- [ ] **Hero** — Full layout, generous whitespace
- [ ] **Navigation** — Full inline, no hamburger
- [ ] **Sticky elements** — Header, CTA bars work correctly
- [ ] **Hover states** — All interactive elements show hover

#### Large/Ultra-wide (1920px - 2560px)
- [ ] **Max-widths enforced** — Container, prose, form widths capped
- [ ] **Hero visual** — Doesn't become tiny, scales or crops correctly
- [ ] **Grid columns** — Don't exceed 4 without justification
- [ ] **Line lengths** — Prose max 75ch, not full viewport

### 3. Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| Horizontal scroll | Element wider than viewport | Find with `* { outline: 1px solid red }`, fix width/overflow |
| Text too small | Base font-size not responsive | Use `clamp()` in type scale, not fixed rem |
| Touch targets small | Button padding from desktop only | Min-height 44px, min-width 44px on interactive |
| Hero breaks | Fixed pixel widths | Use `%`, `vw`, `clamp()`, flex/grid with `minmax()` |
| Nav overflow | Too many links | Prioritize, group under "More", or keep hamburger |
| Images shift | Missing `sizes` on next/image | Add `sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"` |
| Grid gaps huge | Fixed gap on small screens | `gap: clamp(1rem, 3vw, 2rem)` or responsive gap utilities |
| Form fields squished | No min-width | `min-width: 0` on flex children, `width: 100%` on inputs |
| Footer cramped | Fixed padding | Responsive `py-10 md:py-16 lg:py-24` |

### 4. Fluid/Responsive Patterns (Prefer Over Breakpoints)

**Typography**: `clamp(min, preferred, max)`
```css
font-size: clamp(1rem, 2vw, 1.25rem);
```

**Spacing**: `clamp()` or viewport-relative
```css
padding: clamp(2rem, 5vw, 4rem);
gap: clamp(1rem, 3vw, 2rem);
```

**Grid**: `auto-fit` / `auto-fill` with `minmax()`
```css
grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
```

**Container queries** (modern, for component-level responsiveness)
```css
@container (min-width: 400px) {
  .card { grid-template-columns: 1fr 1fr; }
}
```

### 5. Mobile Navigation Specifics

- Hamburger button: 44×44px hit area, `aria-label`, `aria-expanded`
- Drawer: `fixed inset-0 z-50`, backdrop `bg-black/50`, slide animation
- Focus trap in drawer (Tab cycles within, Escape closes)
- Close on: link click, backdrop click, Escape, resize > mobile breakpoint
- Body scroll lock when open

### 6. Output Report

Create `.web-studio/reviews/responsive-report.md`:

```markdown
# Responsive Test Report

## Project: [Name]
## Date: [Date]
## Tested Breakpoints: 320, 375, 428, 768, 1024, 1440, 1920, 2560

---

## Issues Found

### CRITICAL

#### 1. Horizontal scroll at 320px
**Page**: `/services`
**Cause**: `.card-grid` has `gap: 2rem` + fixed card widths
**Fix**: Change to `grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))`

### HIGH

#### 2. Hero headline clipped at 375px
**Page**: `/`
**Cause**: `font-size: 4rem` fixed, no clamp
**Fix**: Use `text-display-xl` (clamp(3rem, 8vw, 5rem))

#### 3. Touch targets 36px on mobile nav links
**Component**: `Navigation.tsx`
**Cause**: `py-2` only
**Fix**: `min-h-[44px] py-3` on mobile, `py-2` on desktop

### MEDIUM

#### 4. Blog line length 95ch at 1440px
**Page**: `/blog/[slug]`
**Fix**: Add `max-w-prose` to article wrapper

#### 5. Form fields don't stack at 428px
**Page**: `/contact`
**Fix**: `flex-col sm:flex-row` on field group

### LOW

#### 6. No hover states on desktop cards
**Component**: `ServiceCard.tsx`
**Fix**: Add `hover:shadow-lg transition-shadow`

---

## Viewport Screenshots
[Link to browser-tester captures]

---

## Verdict: CONDITIONAL PASS
Fix CRITICAL + HIGH before browser-tester phase.
```

## Integration

Called by `web-studio-supervisor` after `ui-critic`, before `browser-tester`.

Inputs:
- Build directory (dev server URL)
- `design/tokens.json` (breakpoints, spacing scale)
- `browser-tester` for screenshot capture

Outputs:
- `.web-studio/reviews/responsive-report.md`
- Fixes applied to `build/` (or passed to `website-builder`)

## Common Pitfalls

1. **Testing only 3 breakpoints** → Must test 8+ including edge cases
2. **Using `overflow-x: hidden` as fix** → Masks real layout bugs
3. **Fixed pixel media queries only** → Prefer fluid `clamp()`, `minmax()`, container queries
4. **Ignoring tablet** → 768-1024px is where many layouts break
5. **Not testing real devices** → Browser dev tools ≠ real touch/performance

## Verification Checklist

- [ ] Tested at all 8 breakpoints
- [ ] No horizontal overflow at any size
- [ ] Touch targets ≥ 44px on mobile
- [ ] Text readable (≥16px, good contrast) at all sizes
- [ ] Navigation works on mobile (open, close, focus trap)
- [ ] Forms usable on mobile (keyboard types, stacking)
- [ ] Images no layout shift (proper `sizes`)
- [ ] Grids reflow naturally (auto-fit/minmax)
- [ ] Container max-widths respected on large screens
- [ ] Report written with specific fixes