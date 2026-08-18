---
name: landing-page-builder
description: Use when building a single conversion-focused landing page. Constructs all sections: hero, social proof, problem/solution, benefits, features, use cases, process, testimonials, pricing, FAQ, CTA, footer. Prioritizes clarity, conversion, hierarchy, speed, mobile-first.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [landing-page, conversion, marketing, single-page, copywriting, components]
    related_skills: [website-planner, frontend-designer, template-selector, copywriter, website-builder, ui-critic, responsive-fixer, browser-tester]
---

# Landing Page Builder

The Landing Page Builder specializes in high-converting single-page websites. It knows the proven section sequence for conversion, implements each section with the design system, and optimizes for clarity and speed.

## When to Use

- Building a standalone landing page (campaign, product launch, lead gen)
- When the planner outputs a single-page structure
- When the user asks for a "landing page" specifically

## Don't Use For

- Multi-page websites (→ `website-builder`)
- Full site builds with blog, docs, etc.
- When a template already provides the structure (use `website-builder` with template)

## Section Architecture (Proven Order)

### 1. Hero (Above Fold)
**Purpose**: Communicate value instantly, drive primary action
**Elements**:
- Eyebrow/Category label (optional)
- Headline (primary value prop, < 10 words ideal)
- Subheadline (clarify + emotional hook, 1-2 sentences)
- Primary CTA (action verb: "Start Free Trial," "Get Quote," "Download")
- Secondary CTA (lower commitment: "See Demo," "Learn More")
- Hero visual (product screenshot, illustration, video, interactive demo)
- Trust indicator (logo bar, "Trusted by 500+ companies," rating)

**Mobile**: Stack vertically, CTA full-width, visual below fold OK

### 2. Problem / Pain Points
**Purpose**: Visitor recognizes their situation
**Elements**:
- Section headline ("The problem with [current way]")
- 3-4 pain point cards: Icon + Title + 1-sentence description
- Transition line: "There's a better way."

### 3. Solution / Benefits
**Purpose**: Show the outcome, not just features
**Elements**:
- Headline ("How [Product] solves this")
- 3-4 benefit cards: Icon + Benefit Title + Outcome description
- Each benefit = "So you can [outcome]" not "Has [feature]"

### 4. Social Proof (Early)
**Purpose**: Build trust before asking for commitment
**Elements**:
- Logo cloud (clients, partners, publications)
- OR 1-2 strong testimonials with photo, name, role, company
- OR metric bar: "10,000+ users," "4.9/5 stars," "50M processed"

### 5. Features / How It Works
**Purpose**: Prove the solution works, show depth
**Elements**:
- Headline ("Everything you need to [achieve outcome]")
- 6-8 feature cards in 2-3 columns
- Each: Icon/Illustration + Title + 2-sentence description + Link to detail
- OR "How It Works": 3-4 numbered steps (sequential process)

### 6. Use Cases / Industries
**Purpose**: Show relevance to visitor's specific situation
**Elements**:
- 4-6 use case cards: Title + Description + "See how →" link
- Industry-specific: "For Agencies," "For Enterprise," "For Startups"

### 7. Testimonials / Case Studies
**Purpose**: Detailed proof from peers
**Elements**:
- 3-4 testimonial cards: Quote + Author (photo, name, role, company) + Result metric
- OR 2-3 case study cards: Client + Challenge + Result + "Read case study"
- Carousel on desktop, stack on mobile

### 8. Pricing (If Applicable)
**Purpose**: Reduce friction, qualify leads
**Elements**:
- 3 tiers (Starter, Pro, Enterprise) with monthly/annual toggle
- Each: Price + 5-7 key features + CTA
- "Most Popular" badge on middle tier
- Enterprise: "Contact Sales" CTA
- Money-back guarantee / Free trial note

### 9. FAQ
**Purpose**: Address objections, reduce support load
**Elements**:
- 6-8 questions (accordion)
- Focus on: pricing, implementation, security, support, cancellation
- Each answer: 2-3 sentences, link to docs/contact if needed

### 10. Final CTA
**Purpose**: Last chance to convert
**Elements**:
- Compelling headline (rephrase hero headline)
- Supporting sentence
- Primary CTA (same as hero)
- Trust micro-copy ("No credit card · Cancel anytime · SOC2 certified")

### 11. Footer
**Purpose**: Navigation, legal, secondary actions
**Elements**:
- Logo + tagline
- Link columns (Product, Company, Resources, Legal)
- Newsletter signup
- Social links
- Copyright

## Component Requirements

Each section uses components from the design system:
- `Section` wrapper (container, padding, background variants)
- `Heading` (eyebrow, H1, H2, H3 from type scale)
- `Text` (body, body-lg, caption)
- `Button` (primary, secondary, ghost, sizes)
- `Card` (feature, benefit, testimonial, pricing, use-case)
- `Icon` (from Lucide or custom SVG)
- `LogoCloud` (grayscale, hover color)
- `TestimonialCard` (quote, author, result)
- `PricingCard` (tier, price, features, CTA, badge)
- `FAQAccordion` (question, answer, animate)
- `Form` (email capture, contact)

## Implementation Rules

1. **Mobile-first CSS**: Base styles = mobile, `@media (min-width: ...)` for larger
2. **Semantic HTML**: `<section>`, `<header>`, `<main>`, `<footer>`, `<article>`, `<aside>`
3. **Heading hierarchy**: One H1 (hero), H2 per section, H3 for cards
4. **Accessibility**: Focus states, ARIA labels, alt text, color contrast
5. **Performance**: Lazy-load below-fold images, defer non-critical JS, minimize layout shift
6. **Animation**: Respect `prefers-reduced-motion`, entrance animations only (no loops)

## Content Integration

Read copy from `content/copy.md` (written by `copywriter`):
```markdown
# Landing Page Copy

## Hero
eyebrow: "For Marketing Teams"
headline: "Launch campaigns in minutes, not weeks"
subheadline: "The only platform that combines planning, creation, and analytics in one workflow."
primaryCTA: "Start Free Trial"
secondaryCTA: "Watch Demo"
trustLine: "Trusted by 2,000+ teams at companies like..."

## Problem
headline: "Why marketing campaigns get stuck"
painPoints:
  - title: "Disconnected tools"
    description: "Planning in Notion, creating in Figma, analyzing in GA — nothing talks to each other."
  - title: "Approval bottlenecks"
    description: "Stakeholders review in email threads. Feedback gets lost. Deadlines slip."
  ...
```

## Output Structure

Creates in `build/` (Next.js App Router example):
```
build/
├── app/
│   ├── layout.tsx          # Root layout, providers, fonts
│   ├── page.tsx            # Landing page - composes all sections
│   ├── globals.css         # CSS variables + Tailwind + global styles
│   └── components/         # Section components
│       ├── Hero.tsx
│       ├── ProblemSection.tsx
│       ├── BenefitsSection.tsx
│       ├── SocialProof.tsx
│       ├── FeaturesSection.tsx
│       ├── UseCasesSection.tsx
│       ├── TestimonialsSection.tsx
│       ├── PricingSection.tsx
│       ├── FAQSection.tsx
│       ├── FinalCTA.tsx
│       └── Footer.tsx
├── components/
│   ├── ui/                 # Primitives (Button, Card, Input, etc.)
│   └── layout/             # Header, Footer, Container, Section
├── lib/
│   └── utils.ts            # cn(), formatters
├── public/
│   └── images/             # Optimized images
├── package.json
├── tsconfig.json
├── tailwind.config.ts
├── next.config.js
└── .eslintrc.json
```

## Integration

Called by `web-studio-supervisor` after `frontend-designer` and `copywriter`.

Inputs:
- `design/tokens.json`, `design/components.md`, `design/css-variables.css`
- `content/copy.md`
- `template/selected.json` (section structure)

Outputs: Complete `build/` directory ready for `browser-tester`

## Common Pitfalls

1. **Too many sections** → 7-9 max. Cut FAQ if not needed. Cut pricing if lead-gen only.
2. **Weak hero headline** → Must pass "5-second test": value clear in 5 seconds.
3. **Generic benefits** → "Save time" → "Launch campaigns in 10 minutes, not 3 hours"
4. **Missing trust signals** → At least 2: logos, testimonials, metrics, certifications
5. **CTA inconsistency** → Same primary CTA text in hero, final CTA, sticky bar
6. **No sticky CTA on mobile** → Add fixed bottom bar with primary CTA after hero

## Verification Checklist

- [ ] All 11 sections implemented (or deliberately omitted with reason)
- [ ] Hero passes 5-second test
- [ ] Benefit-oriented copy throughout (not feature lists)
- [ ] At least 2 trust signals above fold
- [ ] Semantic HTML structure correct
- [ ] Mobile-first responsive (tested at 320, 375, 768, 1024, 1440)
- [ ] Accessibility: focus states, alt text, contrast, heading hierarchy
- [ ] Performance: images optimized, lazy-loaded, no CLS
- [ ] Design tokens applied consistently (no hardcoded values)
- [ ] Build runs: `npm run dev` → no errors
- [ ] Copy matches `content/copy.md` exactly