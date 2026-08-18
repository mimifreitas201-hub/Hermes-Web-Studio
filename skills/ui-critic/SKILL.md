---
name: ui-critic
description: Use when reviewing a built website for visual design quality. Identifies hierarchy, alignment, spacing, contrast, consistency, and generic-design issues. Produces a prioritized fix list (CRITICAL/HIGH/MEDIUM/LOW) without writing code.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [design-review, critique, quality-assurance, visual-design, ui-audit]
    related_skills: [frontend-designer, website-builder, responsive-fixer, browser-tester]
---

# UI Critic

The UI Critic reviews a implemented website as a design director would. It does not code—it observes, analyzes, and produces a prioritized actionable fix list. The goal: eliminate amateur decisions, enforce the design system, and elevate visual quality.

## When to Use

- After `website-builder` or `landing-page-builder` completes a build
- Before `responsive-fixer` and `browser-tester`
- When the user asks "does this look professional?"
- As a quality gate in the supervisor pipeline

## Don't Use For

- Writing or fixing code (→ `website-builder`, `responsive-fixer`)
- Accessibility audits (→ `accessibility-auditor`)
- SEO audits (→ `seo-auditor`)
- Performance analysis (→ `performance-optimizer`)

## Review Process

### 1. Load Context

Read:
- `design/direction.md` (intent, concept, differentiator)
- `design/tokens.json` (the system to enforce)
- `design/components.md` (component specs)
- Live site via `browser-tester` screenshots or dev server

### 2. Systematic Review Categories

#### A. Visual Hierarchy
- [ ] One clear H1 per page (hero headline)
- [ ] H2s mark major sections, H3s for subsections
- [ ] No skipped heading levels
- [ ] Visual weight matches semantic importance
- [ ] Hero headline is the most prominent element
- [ ] CTAs visually distinct from body text
- [ ] Eye flow: logical top-to-bottom, left-to-right

#### B. Alignment & Spacing
- [ ] Consistent grid alignment (nothing "floats" randomly)
- [ ] Spacing follows 4px/8px base unit (tokens)
- [ ] Equal padding on left/right edges (container)
- [ ] Consistent section vertical rhythm
- [ ] No accidental misalignments (off-by-4px)
- [ ] Text alignment intentional (not default centered)

#### C. Color & Contrast
- [ ] Only token colors used (no hex in components)
- [ ] Accent color used purposefully (CTAs, links, key accents)
- [ ] Text contrast ≥ 4.5:1 (WCAG AA)
- [ ] Non-text contrast ≥ 3:1 (borders, icons, focus rings)
- [ ] No "gray on gray" readability issues
- [ ] Dark mode tested (if implemented)

#### D. Typography
- [ ] Display font used only for display (headlines, hero)
- [ ] Body font for 90%+ of text
- [ ] Type scale followed (no arbitrary font sizes)
- [ ] Line heights from tokens (not defaults)
- [ ] Letter spacing from tokens (not defaults)
- [ ] Max line width ~65-75ch for body text
- [ ] No orphan words in headlines

#### E. Component Consistency
- [ ] Buttons: same height, padding, radius across site
- [ ] Cards: same padding, shadow, border, radius
- [ ] Inputs: same height, padding, focus state
- [ ] Icons: same size, stroke weight, style
- [ ] Spacing between repeated elements consistent
- [ ] Hover/focus/active states defined for all interactive

#### F. Generic Design Detection
- [ ] **Centered hero with headline + subheadline + 2 buttons** → Flag unless justified
- [ ] **3-column icon cards with 01/02/03** → Flag if not sequential process
- [ ] **Cream bg + terracotta + serif display** → Flag as "AI default"
- [ ] **Dark bg + acid green + monospace** → Flag as "dev tool default"
- [ ] **Purple gradient hero + glassmorphism cards** → Flag as "SaaS default"
- [ ] **Excessive box shadows** → Flag (tokens define 4 levels max)
- [ ] **Random decorative icons** → Flag (icons must have meaning)
- [ ] **Excessive border-radius (rounded-xl everywhere)** → Flag
- [ ] **Stock photography as hero** → Flag (use real product/team/illustration)

#### G. Content & Microcopy
- [ ] No placeholder text ("Lorem ipsum," "Coming soon")
- [ ] Button labels are actions ("Save," "Download," not "Submit")
- [ ] Error states helpful, not technical
- [ ] Empty states guide to action
- [ ] Consistent terminology (not "Sign Up" / "Register" / "Join")

#### H. Layout & Composition
- [ ] Hero: not just centered text box (asymmetry, visual interest)
- [ ] Sections: varied layouts (not all 2-col text+image)
- [ ] White space: generous, not cramped
- [ ] Visual breathing room around CTAs
- [ ] No horizontal scroll at any breakpoint

### 3. Output: Prioritized Fix List

Create `.web-studio/reviews/ui-critique.md`:

```markdown
# UI Critique Report

## Project: [Name]
## Date: [Date]
## Reviewer: UI Critic
## Build Commit: [SHA]

---

## CRITICAL (Blockers - Must Fix Before Proceeding)

### 1. Hero uses centered headline + subheadline + 2 buttons (Generic Default)
**Location**: Homepage, Hero section
**Issue**: Matches the #1 AI default pattern. No visual differentiation.
**Fix**: Implement asymmetric layout per design direction. Use design tokens for unique composition.
**Token Reference**: `design/direction.md` → "Visual Metaphor: Architectural blueprints"

### 2. Accent color not used on primary CTAs
**Location**: All pages, Buttons
**Issue**: Primary buttons use `--color-text` instead of `--color-accent`
**Fix**: Update Button component variants to use semantic token `btn-primary-bg`

---

## HIGH (Significant Quality Issues)

### 3. Inconsistent card padding (24px vs 32px vs 16px)
**Location**: Service cards, Case study cards, Feature cards
**Issue**: Three different padding values. Token defines `spacing[6]` (24px).
**Fix**: Standardize all cards to `p-6` (24px) via Card component

### 4. Heading hierarchy broken on Services page
**Location**: `/services`, line 45
**Issue**: H3 followed by H2 (skipped level)
**Fix**: Restructure to H2 → H3 → H4

### 5. Focus rings missing on custom interactive elements
**Location**: Testimonial carousel arrows, Tab triggers
**Issue**: Keyboard users cannot see focus
**Fix**: Add `focus-visible:ring-2 focus-visible:ring-accent` to all interactive

---

## MEDIUM (Polish Issues)

### 6. Line length exceeds 80ch on blog posts
**Location**: `/blog/[slug]`
**Issue**: Body text reads at ~95ch on desktop
**Fix**: Add `max-w-prose` (65ch) container to article content

### 7. Icon stroke weight inconsistent (1.5px vs 2px)
**Location**: Header nav icons vs Feature icons
**Issue**: Lucide `strokeWidth` not standardized
**Fix**: Set `strokeWidth={2}` globally in Icon wrapper

### 8. Section spacing varies (py-16 vs py-20 vs py-24)
**Location**: Multiple pages
**Issue**: Token defines `section` = py-16 md:py-24, `section-compact` = py-10 md:py-16
**Fix**: Audit all sections, apply correct utility class

---

## LOW (Nice to Have)

### 9. Missing entrance animations on scroll
**Location**: All sections below fold
**Issue**: Content appears instantly, feels static
**Fix**: Add `animate-fade-in` + `animate-slide-up` with IntersectionObserver (respect prefers-reduced-motion)

### 10. Footer link hover state uses opacity only
**Location**: Footer
**Issue**: No color change, subtle
**Fix**: Add `hover:text-accent transition-colors`

---

## Positive Observations (What Works)

- ✅ Design tokens correctly implemented in Tailwind config
- ✅ Semantic HTML structure excellent
- ✅ Mobile navigation well-executed
- ✅ Form validation UX clear and accessible
- ✅ Image optimization via next/image working

---

## Summary

| Priority | Count |
|----------|-------|
| CRITICAL | 2 |
| HIGH     | 3 |
| MEDIUM   | 3 |
| LOW      | 2 |

**Verdict**: CONDITIONAL PASS — Fix CRITICAL + HIGH before next phase.
```

### 4. Scoring Rubric

| Score | Meaning |
|-------|---------|
| 0 CRITICAL, 0 HIGH | **PASS** — Proceed to next phase |
| 0 CRITICAL, ≤ 2 HIGH | **CONDITIONAL PASS** — Fix HIGH, then proceed |
| ≥ 1 CRITICAL | **FAIL** — Fix all CRITICAL, re-review |
| > 5 HIGH | **FAIL** — Systemic issues, return to builder |

## Integration

Called by `web-studio-supervisor` after build, before responsive/accessibility/SEO.

Inputs:
- `design/direction.md`, `design/tokens.json`, `design/components.md`
- Live site (via `browser-tester` screenshots or dev server URL)

Outputs:
- `.web-studio/reviews/ui-critique.md`
- Fix list passed to `website-builder` for iteration

## Common Pitfalls

1. **Reviewing code instead of rendered output** → Must see the visual result
2. **Nitpicking without token reference** → Every issue must cite a token/spec violation
3. **Ignoring the design direction** → Critique against *this* project's intent, not generic "good design"
4. **No positive feedback** → Acknowledge what works to calibrate
5. **Vague fixes** → "Make it pop" → "Change button bg to --color-accent per tokens.btn-primary-bg"

## Verification Checklist

- [ ] Reviewed against design direction (not generic preferences)
- [ ] Every issue cites specific token/spec violation
- [ ] Priorities are actionable (CRITICAL = blocks progress)
- [ ] Fixes are specific (component, property, token value)
- [ ] Positive observations included
- [ ] Output written to `.web-studio/reviews/ui-critique.md`
- [ ] Summary table with counts
- [ ] Clear verdict: PASS / CONDITIONAL PASS / FAIL