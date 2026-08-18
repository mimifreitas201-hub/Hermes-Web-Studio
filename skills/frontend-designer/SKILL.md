---
name: frontend-designer
description: Use when creating a visual design system for a website: color palette, typography, spacing, grid, component styles, and visual direction. Produces design tokens and component specs that guide implementation.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [design, design-system, typography, color, components, visual-direction, ui-design]
    related_skills: [website-planner, template-selector, website-builder, ui-critic, popular-web-designs]
---

# Frontend Designer

The Frontend Designer creates a distinctive, intentional visual identity for a website. It produces a complete design system (tokens + component specs) that the builder implements. It avoids generic AI-design defaults and creates a coherent visual language specific to the project.

## When to Use

- After planning is complete, before any code is written
- When a project needs a custom visual identity (not a template clone)
- Redesign projects where the visual direction must change
- When the user wants "premium," "distinctive," or "not generic" design

## Don't Use For

- Minor visual tweaks to existing designs
- When a design system already exists and is approved
- Pure template customization (→ `template-selector` handles structure)

## Design Philosophy

**Ground it in the subject.** The design must emerge from the business, its audience, and its unique value. A law firm and a creative agency should not look similar.

**The hero is a thesis.** The first screen communicates the essence of the brand. It is not a placeholder.

**Typography carries personality.** Font choices, scale, weights, and spacing are deliberate—not default.

**Structure encodes meaning.** Numbered steps only if sequence matters. Dividers only if they separate distinct concepts.

**Motion is deliberate.** One orchestrated moment > scattered micro-interactions.

**Restraint.** One signature element. Everything else quiet and disciplined.

## Process

### 1. Analyze Context

Read from `website-planner` outputs:
- Business type, value proposition, audience
- Primary goal (conversion, showcase, trust, etc.)
- Page goals and key messages
- Content hierarchy

### 2. Define Design Direction

Write `design/direction.md`:
```markdown
# Design Direction

## Concept Statement
[One paragraph: the visual metaphor, the feeling, the "why"]

## Brand Personality Keywords
- [e.g., precise, trustworthy, innovative]
- [e.g., warm, approachable, expert]

## Visual Metaphor
[What real-world thing inspires this? E.g., "architectural blueprints," "editorial magazine," "technical documentation," "craft workshop"]

## Differentiator
[The one thing that makes this look like THIS brand, not any other]
```

### 3. Create Design Tokens

Output `design/tokens.json`:
```json
{
  "color": {
    "palette": {
      "background": "#FAFAFA",
      "surface": "#FFFFFF",
      "surface-elevated": "#FFFFFF",
      "text-primary": "#0F0F0F",
      "text-secondary": "#525252",
      "text-muted": "#A3A3A3",
      "border": "#E5E5E5",
      "border-strong": "#D4D4D4",
      "accent": "#0066CC",
      "accent-hover": "#0052A3",
      "accent-light": "#E8F0FE",
      "success": "#007A33",
      "warning": "#B54708",
      "error": "#B42318"
    },
    "semantic": {
      "btn-primary-bg": "{color.palette.accent}",
      "btn-primary-text": "#FFFFFF",
      "btn-secondary-bg": "transparent",
      "btn-secondary-text": "{color.palette.text-primary}",
      "btn-secondary-border": "{color.palette.border-strong}",
      "link": "{color.palette.accent}",
      "link-hover": "{color.palette.accent-hover}",
      "focus-ring": "{color.palette.accent}"
    }
  },
  "typography": {
    "fontFamilies": {
      "display": "var(--font-display)",
      "body": "var(--font-body)",
      "mono": "var(--font-mono)"
    },
    "scale": {
      "display-xl": { "size": "clamp(3rem, 8vw, 5rem)", "weight": 700, "lineHeight": 1.05, "letterSpacing": "-0.03em" },
      "display-lg": { "size": "clamp(2.25rem, 6vw, 3.5rem)", "weight": 700, "lineHeight": 1.1, "letterSpacing": "-0.02em" },
      "display-md": { "size": "clamp(1.75rem, 4vw, 2.5rem)", "weight": 600, "lineHeight": 1.15, "letterSpacing": "-0.01em" },
      "heading-lg": { "size": "1.5rem", "weight": 600, "lineHeight": 1.25 },
      "heading-md": { "size": "1.25rem", "weight": 600, "lineHeight": 1.3 },
      "heading-sm": { "size": "1.125rem", "weight": 600, "lineHeight": 1.35 },
      "body-lg": { "size": "1.125rem", "weight": 400, "lineHeight": 1.65 },
      "body": { "size": "1rem", "weight": 400, "lineHeight": 1.6 },
      "body-sm": { "size": "0.875rem", "weight": 400, "lineHeight": 1.55 },
      "caption": { "size": "0.75rem", "weight": 500, "lineHeight": 1.5, "letterSpacing": "0.02em" },
      "overline": { "size": "0.625rem", "weight": 600, "lineHeight": 1.5, "letterSpacing": "0.1em", "textTransform": "uppercase" }
    }
  },
  "spacing": {
    "base": "0.25rem",
    "scale": [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96]
  },
  "borderRadius": {
    "none": "0",
    "sm": "0.25rem",
    "md": "0.5rem",
    "lg": "0.75rem",
    "xl": "1rem",
    "full": "9999px"
  },
  "shadows": {
    "none": "none",
    "sm": "0 1px 2px 0 rgb(0 0 0 / 0.05)",
    "md": "0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)",
    "lg": "0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)",
    "xl": "0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)"
  },
  "breakpoints": {
    "sm": "640px",
    "md": "768px",
    "lg": "1024px",
    "xl": "1280px",
    "2xl": "1536px"
  },
  "container": {
    "maxWidth": "1280px",
    "padding": "1.5rem"
  },
  "transitions": {
    "fast": "150ms ease",
    "base": "200ms ease",
    "slow": "300ms ease"
  },
  "zIndex": {
    "dropdown": 100,
    "sticky": 200,
    "modal": 300,
    "popover": 400,
    "tooltip": 500
  }
}
```

### 4. Specify Component Styles

Output `design/components.md` with specs for every component from the planner's inventory:

```markdown
# Component Specifications

## Button

### Primary
- Background: `color.semantic.btn-primary-bg`
- Text: `color.semantic.btn-primary-text`
- Padding: `spacing[3] spacing[6]` (12px 24px)
- Border Radius: `borderRadius.md`
- Font: `typography.scale.body-sm` (weight 600)
- Hover: `color.palette.accent-hover`
- Active: scale(0.98)
- Focus: `shadows.md` + `color.semantic.focus-ring` ring
- Disabled: opacity 0.5, cursor not-allowed

### Secondary
- Background: `color.semantic.btn-secondary-bg`
- Text: `color.semantic.btn-secondary-text`
- Border: 1px solid `color.semantic.btn-secondary-border`
- Padding: `spacing[3] spacing[6]`
- Border Radius: `borderRadius.md`
- Hover: `color.palette.surface-elevated`

### Ghost
- Background: transparent
- Text: `color.palette.text-primary`
- Padding: `spacing[3] spacing[6]`
- Hover: `color.palette.accent-light`

## Card

### Service Card
- Container: `color.palette.surface`, `borderRadius.lg`, `border: 1px solid color.palette.border`
- Padding: `spacing[6]` (24px)
- Hover: `shadows.lg`, border `color.palette.border-strong`
- Icon: 48px, `color.palette.accent`
- Title: `typography.scale.heading-md`
- Description: `typography.scale.body`, `color.palette.text-secondary`
- Transition: `transitions.base`

## Navigation

### Header
- Height: 72px (desktop), 64px (mobile)
- Background: `color.palette.surface` with `backdrop-blur`
- Border Bottom: 1px `color.palette.border`
- Logo: `typography.scale.heading-sm`, weight 700
- Nav Links: `typography.scale.body-sm`, weight 500, `color.palette.text-secondary`
- Nav Link Hover: `color.palette.text-primary`
- CTA Button: Primary variant

## Hero

### Primary (Homepage)
- Min Height: 90vh (desktop), auto (mobile)
- Padding: `spacing[16] spacing[6]` (top/bottom), container padding sides
- Headline: `typography.scale.display-xl`
- Subheadline: `typography.scale.body-lg`, `color.palette.text-secondary`
- CTA Group: Gap `spacing[4]`, flex wrap
- Background: Subtle pattern/gradient from `color.palette.accent-light` at 5% opacity

## Form

### Input
- Height: 48px
- Padding: `spacing[3] spacing[4]`
- Border: 1px `color.palette.border`
- Border Radius: `borderRadius.md`
- Background: `color.palette.surface`
- Placeholder: `color.palette.text-muted`
- Focus: Border `color.semantic.focus-ring`, ring `color.semantic.focus-ring` / 20%
- Error: Border `color.palette.error`, focus ring `color.palette.error` / 20%

### Label
- `typography.scale.body-sm`, weight 500, `color.palette.text-primary`
- Margin Bottom: `spacing[1.5]`

## Section Layout

### Default
- Padding Y: `spacing[16]` (64px) desktop, `spacing[10]` (40px) mobile
- Container: `container.maxWidth`, centered

### Compact
- Padding Y: `spacing[10]` / `spacing[6]`

### Hero
- Padding Y: `spacing[20]` / `spacing[12]`
```

### 5. Review Against Generic Defaults

Before finalizing, check each decision:
- Is this color palette used by default templates? → Change it.
- Is this font pair Inter + Inter? → Pick a distinctive display face.
- Is the hero a centered headline + subheadline + button? → Change the layout.
- Are cards a 3-column grid with icons? → Change the structure.
- Are there numbered steps (01/02/03) without sequential meaning? → Remove numbers.
- Is there a gradient "just because"? → Remove or justify.

### 6. Create CSS Variables Template

Output `design/css-variables.css` for the builder:
```css
:root {
  /* Color */
  --color-bg: #FAFAFA;
  --color-surface: #FFFFFF;
  --color-text: #0F0F0F;
  --color-text-secondary: #525252;
  --color-text-muted: #A3A3A3;
  --color-border: #E5E5E5;
  --color-border-strong: #D4D4D4;
  --color-accent: #0066CC;
  --color-accent-hover: #0052A3;
  --color-accent-light: #E8F0FE;
  --color-success: #007A33;
  --color-warning: #B54708;
  --color-error: #B42318;

  /* Typography */
  --font-display: "Fraunces", "Georgia", serif;
  --font-body: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", monospace;

  /* Spacing (4px base) */
  --space-1: 0.25rem;  /* 4px */
  --space-2: 0.5rem;   /* 8px */
  --space-3: 0.75rem;  /* 12px */
  --space-4: 1rem;     /* 16px */
  --space-5: 1.25rem;  /* 20px */
  --space-6: 1.5rem;   /* 24px */
  --space-8: 2rem;     /* 32px */
  --space-10: 2.5rem;  /* 40px */
  --space-12: 3rem;    /* 48px */
  --space-16: 4rem;    /* 64px */
  --space-20: 5rem;    /* 80px */
  --space-24: 6rem;    /* 96px */

  /* Border Radius */
  --radius-sm: 0.25rem;
  --radius-md: 0.5rem;
  --radius-lg: 0.75rem;
  --radius-xl: 1rem;
  --radius-full: 9999px;

  /* Shadows */
  --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
  --shadow-md: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1);
  --shadow-lg: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1);
  --shadow-xl: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1);

  /* Transitions */
  --transition-fast: 150ms ease;
  --transition-base: 200ms ease;
  --transition-slow: 300ms ease;

  /* Container */
  --container-max: 1280px;
  --container-padding: 1.5rem;
}
```

## Font Selection Guide

| Brand Personality | Display Font | Body Font | Why |
|-------------------|--------------|-----------|-----|
| Editorial, premium | Fraunces, Playfair Display, Editorial New | Inter, Source Sans 3 | High contrast, sophisticated |
| Technical, precise | Space Grotesk, JetBrains Mono, Syne | IBM Plex Sans, Inter | Monospace influence, structured |
| Warm, human | DM Serif Display, Lora, Cormorant Garamond | DM Sans, Inter | Organic, approachable |
| Modern, clean | Syne, Clash Display, General Sans | Inter, General Sans | Geometric, contemporary |
| Bold, expressive | PP Neue Montreal, Sohne, ABC Diatype | Inter, Source Sans 3 | Distinctive character |

**Rule**: The display face is used SPARINGLY (headlines only). Body face does 90% of the work.

## Anti-Patterns to Avoid

1. **Cream background (#F4F1EA) + Terracotta accent + Serif display** → The "AI default"
2. **Near-black + Acid green/vermilion + Monospace** → The "dev tool default"
3. **Broadsheet + Hairline rules + Zero border-radius + Dense columns** → The "editorial default"
4. **Purple gradient + Glassmorphism + Rounded everything** → The "SaaS default"
5. **3-column icon cards with 01/02/03** → Only if sequence matters

If the brief explicitly asks for one of these, deliver it well. Otherwise, choose differently.

## Integration

Called by `web-studio-supervisor` as Phase 2. Inputs:
- `planning/brief.md`, `planning/pages.md`, `planning/components.md`
- `template-selector` output (structural template)

Outputs feed:
- `website-builder` (tokens → CSS, components → React components)
- `copywriter` (typography scale → copy fitting)
- `ui-critic` (design specs → critique criteria)

## Common Pitfalls

1. **Creating tokens without component specs** → Builder guesses, inconsistency results.
2. **Too many colors** → 8-10 semantic colors max. Rest are derived.
3. **No mobile specs** → Desktop-only designs break on mobile.
4. **Generic font choices** → Inter + Inter = no personality.
5. **Skipping the "review against defaults" step** → Ships generic-looking work.

## Verification Checklist

- [ ] Direction document explains the "why" behind visual choices
- [ ] Tokens JSON is complete (color, type, spacing, radius, shadows, breakpoints, transitions, z-index)
- [ ] Component specs cover every component in the planner's inventory
- [ ] CSS variables file ready for builder
- [ ] Font choices are deliberate and paired (not both Inter)
- [ ] Mobile specs included for every component
- [ ] Reviewed against generic defaults — at least 3 deliberate differences
- [ ] All artifacts in `.web-studio/design/`