---
name: website-planner
description: Use when starting a new website project to define business context, audience, goals, sitemap, page structure, component inventory, and technical stack before writing code.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [planning, strategy, sitemap, information-architecture, project-setup]
    related_skills: [web-studio-supervisor, template-selector, frontend-designer, website-builder]
---

# Website Planner

The Website Planner transforms a vague request into a concrete, actionable plan for building a website. It defines the business context, user needs, site structure, and technical foundation.

## When to Use

- Starting any new website or landing page project
- Redesigning an existing site with changed goals
- When the user says "I want a website for..." without details
- Before any design or development work begins

## Don't Use For

- Minor updates to existing pages
- Single component tasks
- When a detailed brief already exists

## Planning Process

### 1. Business Understanding

Extract or define:
- **Business name** and what it does (one sentence)
- **Business type**: agency, saas, portfolio, local-business, ecommerce, other
- **Value proposition**: What makes them different?
- **Target audience**: Primary and secondary personas
- **Primary goal**: Lead gen, sales, portfolio showcase, booking, education, brand awareness
- **Secondary goals**: Newsletter signup, social follow, download, contact

### 2. Page & Content Strategy

Define every page needed:
- **Home** (always required)
- **About** (story, team, values)
- **Services/Products** (listing + detail pages)
- **Case Studies/Portfolio** (if applicable)
- **Blog/Resources** (if content marketing)
- **Contact** (form, info, map)
- **Legal** (privacy, terms, cookie policy)

For each page, define:
- **Page goal**: What should the visitor do here?
- **Key messages**: 3-5 bullet points
- **Required content**: Headlines, body, images, testimonials, data
- **CTAs**: Primary and secondary actions

### 3. Information Architecture

Create:
- **Sitemap** (hierarchical page tree)
- **Navigation structure** (header, footer, mobile menu)
- **Content hierarchy** per page (H1 → H2 → H3)
- **URL structure** (clean, semantic, SEO-friendly)

### 4. Component Inventory

List every reusable component needed:
- **Layout**: Header, Footer, Navigation, Sidebar
- **Hero**: Primary, Secondary, Split, Video, Interactive
- **Content**: Section, Card, Grid, Accordion, Tabs, Table
- **Forms**: Contact, Newsletter, Booking, Checkout, Search
- **Social Proof**: Testimonial, Logo Cloud, Case Study, Review
- **CTA**: Button, Banner, Sticky Bar, Modal
- **Media**: Image, Video, Gallery, Carousel, Background
- **UI**: Button, Input, Select, Checkbox, Radio, Toast, Modal, Tooltip
- **Navigation**: Breadcrumb, Pagination, Table of Contents, Anchor Links

### 5. Technical Stack Decision

If user hasn't specified, recommend based on project type:

| Project Type | Recommended Stack |
|--------------|-------------------|
| Agency/SaaS/Portfolio | Next.js 14+ (App Router), TypeScript, Tailwind CSS |
| Local Business | Next.js + Tailwind (static export for speed) |
| Ecommerce | Next.js + Tailwind + Medusa/Shopify/Stripe |
| Simple Landing | Astro + Tailwind (best performance) |
| Blog/Content | Next.js + MDX or Astro + MDX |

Include:
- Framework & version
- Styling approach
- TypeScript config (strict mode)
- Linting/formatting (ESLint + Prettier)
- Testing strategy (Vitest + Playwright)
- Deployment target (Vercel, Netlify, Cloudflare, Docker)

### 6. Success Metrics

Define measurable outcomes:
- Conversion rate targets
- Core Web Vitals thresholds
- Accessibility compliance level (WCAG AA)
- SEO technical score target
- Load time budgets

## Output Artifacts

Create in `.web-studio/planning/`:

### `brief.md`
```markdown
# Project Brief

## Business
- Name: [name]
- Type: [agency|saas|portfolio|local-business|ecommerce]
- Value Proposition: [one sentence]
- Target Audience: [primary + secondary]

## Goals
- Primary: [lead-gen|sales|showcase|booking|education|brand]
- Secondary: [list]

## Success Metrics
- Conversion: [X%]
- LCP: [< 2.5s]
- CLS: [< 0.1]
- Accessibility: [WCAG AA]
```

### `sitemap.md`
```markdown
# Sitemap

- Home (/)
- About (/about)
- Services (/services)
  - Service A (/services/a)
  - Service B (/services/b)
- Case Studies (/case-studies)
  - Project 1 (/case-studies/project-1)
- Blog (/blog)
  - Post (/blog/post-slug)
- Contact (/contact)
- Privacy (/privacy)
- Terms (/terms)
```

### `pages.md` (one per page or combined)
```markdown
# Page: Home

## Goal
Convert visitors to qualified leads via contact form

## Key Messages
1. We solve [problem] for [audience]
2. [Unique differentiator]
3. [Social proof indicator]

## Content Requirements
- Hero: Headline, subheadline, primary CTA, hero image
- Problem/Solution section
- Services overview (3-4 cards)
- Social proof (logos + 2 testimonials)
- Process/Methodology (4 steps)
- Final CTA section
- Footer

## CTAs
- Primary: "Start Your Project" → /contact
- Secondary: "View Work" → /case-studies
```

### `components.md`
```markdown
# Component Inventory

## Layout
- [ ] Header (logo, nav, CTA, mobile menu)
- [ ] Footer (links, social, newsletter, copyright)
- [ ] Page Wrapper (max-width, padding)

## Sections
- [ ] Hero (variant: primary)
- [ ] Two-Column (text + image)
- [ ] Three-Card Grid
- [ ] Testimonial Carousel
- [ ] Logo Cloud
- [ ] Process Steps (4)
- [ ] CTA Banner
- [ ] FAQ Accordion

## Forms
- [ ] Contact Form (name, email, company, message)
- [ ] Newsletter Signup (email only)

## UI Primitives
- [ ] Button (primary, secondary, ghost, sizes)
- [ ] Input, Textarea, Select
- [ ] Card (service, case study, team)
```

### `stack.md`
```markdown
# Technical Stack

- Framework: Next.js 14.2 (App Router)
- Language: TypeScript (strict: true)
- Styling: Tailwind CSS 3.4
- Font: Inter (via next/font)
- Icons: Lucide React
- Forms: React Hook Form + Zod
- Animation: Framer Motion (minimal)
- Testing: Vitest + Playwright
- Lint: ESLint (Next.js config) + Prettier
- Deploy: Vercel
```

## Integration

Called by `web-studio-supervisor` as Phase 1. Outputs feed into:
- `template-selector` (business type → template category)
- `frontend-designer` (goals, audience → design direction)
- `copywriter` (page goals, key messages → copy)
- `website-builder` (components, stack → implementation)

## Common Pitfalls

1. **Vague goals** → "More traffic" isn't a goal. "50 qualified leads/month" is.
2. **Too many pages** → Start with 5-7 core pages. Add later.
3. **Missing mobile nav** → Plan hamburger menu, drawer, touch targets.
4. **No component inventory** → Leads to duplicate components, inconsistency.
5. **Stack decided too late** → Changes architecture. Decide in planning.

## Verification Checklist

- [ ] Business type identified and documented
- [ ] Target audience defined (primary + secondary)
- [ ] Primary goal is specific and measurable
- [ ] Sitemap covers all user journeys
- [ ] Every page has a clear goal and CTAs
- [ ] Component inventory is complete (no "we'll figure it out")
- [ ] Technical stack chosen with reasoning
- [ ] Success metrics are quantifiable
- [ ] All artifacts written to `.web-studio/planning/`