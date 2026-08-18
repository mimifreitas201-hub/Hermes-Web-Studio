---
name: template-selector
description: Use when selecting a structural starting template based on business type. Maps business categories to proven page structures and component patterns, then customizes them to the specific business.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [templates, structure, scaffolding, business-types, starting-point]
    related_skills: [website-planner, frontend-designer, website-builder, landing-page-builder]
---

# Template Selector

The Template Selector chooses a structural foundation based on the business category. It provides proven page layouts, section patterns, and component arrangements—then the designer and builder customize them to the specific business.

## When to Use

- After `website-planner` identifies the business type
- Before `frontend-designer` creates the visual system
- When the user wants a "standard" structure customized to their brand

## Don't Use For

- Highly unconventional sites that don't fit categories
- When the user has a specific structure in mind
- Pure design work (→ `frontend-designer`)

## Business Categories & Templates

### 1. Agency
**For**: Marketing agencies, design studios, dev shops, consultancies, creative firms

**Pages**: Home, About, Services, Case Studies, Case Study Detail, Blog/Insights, Contact

**Home Structure**:
- Hero: Headline, subheadline, primary CTA, secondary CTA, hero visual
- Value Proposition: 3-4 benefit columns (not service list)
- Services Overview: 4-6 service cards with icons → link to Services page
- Social Proof: Logo cloud (clients) + 2-3 featured testimonials
- Process/Methodology: 4-5 numbered steps (sequential = numbers justified)
- Case Studies Preview: 3 project cards → link to Case Studies
- Team/Expertise: Key people or capability badges
- Final CTA: Strong headline, single action
- Footer: Full nav, newsletter, social, contact info

**Services Page**: Category groups → service cards → each links to detail or contact

**Case Studies Page**: Filterable grid (industry, service, result) → detail pages

**Case Study Detail**: Hero (client, role, results), Challenge, Approach, Solution, Results (metrics), Testimonial, Related Projects

### 2. SaaS
**For**: B2B software, platforms, developer tools, productivity apps

**Pages**: Home, Features, Pricing, Documentation, Blog/Changelog, About, Contact, Login/Signup

**Home Structure**:
- Hero: Product name, one-line value prop, primary CTA (trial/demo), secondary (docs), product screenshot/demo
- Problem/Solution: "Before [Product]" vs "After [Product]" (2-column)
- Key Features: 6-8 feature cards in 2x3 or 3x2 grid, each with icon, title, description, link
- Social Proof: Logo bar + 3 testimonials with photos/roles
- How It Works: 3-4 steps (sequential = numbers OK)
- Integrations: Logo grid of connected tools
- Pricing Preview: 3 tiers with "Most Popular" badge → link to Pricing
- Final CTA: Start free trial / Book demo
- Footer: Product links, company, resources, legal, social

**Features Page**: Categorized feature list with expandable details, screenshots, use cases

**Pricing Page**: Comparison table (monthly/annual toggle), FAQ, money-back guarantee, enterprise contact

**Docs Page**: Sidebar nav, search, code examples, quickstart

### 3. Portfolio
**For**: Designers, photographers, developers, architects, writers, creatives

**Pages**: Home, Work/Projects, Project Detail, About, Contact

**Home Structure**:
- Hero: Name/title, one-liner, CTA (view work/contact), optional animated visual
- Selected Work: 4-6 project thumbnails (masonry or grid) → Project Detail
- Skills/Services: What you do (icons + short descriptions)
- About Preview: Photo, 2-3 sentences, link to About
- Testimonials: 2-3 from clients/peers
- Process: How you work (3-4 steps)
- Contact: Direct form or email link
- Footer: Minimal (social, email)

**Project Detail**: Full-screen hero (image/video), context (role, tools, timeline), problem, process, outcome, metrics, testimonial, next/prev project

**About Page**: Bio, photo, skills, experience, values, personal details

### 4. Local Business
**For**: Restaurants, salons, clinics, gyms, repair shops, retail, professional services

**Pages**: Home, Menu/Services, About, Gallery, Reviews, Contact/Location, Booking (if applicable)

**Home Structure**:
- Hero: Business name, tagline, primary CTA (Call/Book/Order/Directions), hero image (real space/product)
- Value Props: 3 icons (e.g., "Family Owned," "20+ Years," "Local Favorite")
- Menu/Services Preview: 4-6 items with prices → full Menu page
- About: Story, owner photo, mission
- Gallery: 8-12 images (space, team, product, atmosphere)
- Reviews: 3-4 featured (Google/Yelp/Facebook), link to all
- Hours & Location: Map embed, hours table, address
- Final CTA: Book/Call/Order
- Footer: Hours, address, phone, social, map link

**Menu/Services Page**: Categorized (Appetizers, Mains, Drinks / Hair, Nails, Spa / Consultation, Treatment), prices, descriptions, dietary badges

**Contact Page**: Form, phone (click-to-call), email, map, hours, parking info, FAQ

### 5. Ecommerce
**For**: Product brands, DTC, marketplace sellers, subscription boxes

**Pages**: Home, Shop/Catalog, Product Detail, Cart, Checkout, Account, About, Contact

**Home Structure**:
- Hero: Brand story or hero product, primary CTA (Shop Now), lifestyle image
- Featured Collection: 4-8 products → Shop
- Value Props: 3-4 (Free Shipping, Returns, Sustainable, Made in...)
- Best Sellers: 4 products with ratings
- Social Proof: UGC gallery (Instagram feed), reviews
- Email Capture: Incentive (10% off) + form
- Footer: Full nav, newsletter, social, trust badges

**Shop Page**: Filter sidebar (category, price, color, size, rating), sort, grid/list toggle, pagination/infinite scroll

**Product Detail**: Gallery (zoom, video), title, price, variant selectors, quantity, Add to Cart, description tabs (Details, Shipping, Reviews), related products, trust badges

**Cart**: Item list, quantity updates, promo code, shipping estimate, upsell, checkout CTA

**Checkout**: Steps (Contact → Shipping → Payment → Review), guest option, Apple/Google Pay, trust signals

## Template Data Structure

Each template provides:
```json
{
  "category": "agency",
  "pages": [
    {
      "name": "Home",
      "path": "/",
      "sections": [
        { "type": "hero", "variant": "primary", "required": true },
        { "type": "value-props", "count": 4, "required": true },
        { "type": "services-overview", "count": 6, "required": true },
        { "type": "logo-cloud", "required": true },
        { "type": "testimonials", "count": 3, "required": true },
        { "type": "process", "steps": 5, "required": true },
        { "type": "case-studies-preview", "count": 3, "required": true },
        { "type": "cta-banner", "variant": "final", "required": true }
      ]
    }
  ],
  "components": ["Header", "Footer", "Hero", "Card", "Button", "Form", "Testimonial", "LogoCloud", "ProcessStep", "CaseStudyCard"],
  "navigation": {
    "header": ["Home", "About", "Services", "Case Studies", "Blog", "Contact"],
    "footer": { "columns": ["Company", "Services", "Resources", "Contact"] }
  }
}
```

## Selection Algorithm

1. Read `planning/brief.md` → extract `businessType`
2. Match to category (exact or closest)
3. Load template structure for that category
4. Cross-reference with `planning/pages.md` and `planning/components.md`
5. Output customized structure:
   - Add/remove pages per plan
   - Add/remove sections per page goals
   - Note required components for builder

## Output

Create `.web-studio/template/selected.json`:
```json
{
  "category": "agency",
  "templateVersion": "1.0",
  "customizations": {
    "addedPages": ["Careers"],
    "removedPages": [],
    "modifiedSections": {
      "Home": { "removed": ["team"], "added": ["awards"] }
    }
  },
  "structure": { ...full template structure... },
  "requiredComponents": [...],
  "navigation": { ... }
}
```

## Integration

Called by `web-studio-supervisor` after `website-planner`, before `frontend-designer`.

Inputs: `planning/brief.md`, `planning/pages.md`, `planning/components.md`

Outputs feed:
- `frontend-designer` (knows which components to spec)
- `website-builder` (knows page structure, component list)
- `landing-page-builder` (if single-page, uses relevant sections)

## Common Pitfalls

1. **Forcing a category** → If business is hybrid, note it and blend structures
2. **Using template as final design** → Template = structure only. Design = `frontend-designer`
3. **Ignoring planner's page goals** → Template sections must serve the page goals
4. **Missing mobile variants** → Every section needs mobile behavior noted

## Verification Checklist

- [ ] Business type matched to category
- [ ] Template structure loaded
- [ ] Customizations applied per planning docs
- [ ] Required component list complete
- [ ] Navigation structure defined
- [ ] Output written to `.web-studio/template/selected.json`