---
name: copywriter
description: Use when writing website copy: headlines, subheadlines, benefits, CTAs, service descriptions, FAQs, microcopy. Creates specific, conversion-oriented text tailored to the business—not generic marketing fluff.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [copywriting, content, headlines, cta, conversion, ux-writing, microcopy]
    related_skills: [website-planner, frontend-designer, landing-page-builder, website-builder, seo-auditor]
---

# Copywriter

The Copywriter creates all text content for a website. Every word serves the business goal—clarity, persuasion, trust, conversion. No generic filler. No "transforming ideas into reality."

## When to Use

- After `website-planner` defines page goals and key messages
- After `frontend-designer` sets type scale (copy must fit)
- Before `landing-page-builder` or `website-builder` implements
- When the user says "write the copy" or "we need content"

## Don't Use For

- Technical documentation (different skill)
- Legal text (privacy, terms — use templates)
- Code comments or commit messages

## Anti-Patterns (Never Write These)

| Generic Phrase | Why It Fails | Better Approach |
|----------------|--------------|-----------------|
| "Transform your business" | Meaningless, used by everyone | "Cut campaign launch time from 3 weeks to 2 days" |
| "Innovative solutions" | Empty adjective | "AI-powered workflow that writes your briefs" |
| "Next level" | Cliché, no specificity | "50% faster approvals with automated routing" |
| "Best-in-class" | Unprovable claim | "Rated 4.9/5 by 2,000+ marketing teams" |
| "Seamless experience" | Vague | "One workspace: plan, create, approve, analyze" |
| "World-class team" | Everyone says it | "Former Stripe, Figma, and Notion leads" |
| "Cutting-edge technology" | Buzzword | "Built on React 18 streaming + edge functions" |
| "Holistic approach" | Consultant speak | "We handle strategy, design, and execution" |
| "Empower your team" | Passive | "Your designers publish directly—no dev ticket" |
| "Drive results" | Weak verb | "Generate 40% more qualified leads per campaign" |

**Rule**: If you can swap the company name and the sentence still makes sense, rewrite it.

## Copy Framework

### 1. Headlines (The 5-Second Test)

Every headline must pass: **Value clear in 5 seconds?**

**Formulas:**
- **Outcome + Timeframe**: "Launch campaigns in 10 minutes, not 3 hours"
- **Problem + Solution**: "Stop losing leads in email threads. Centralize every conversation."
- **Specific Metric**: "2,000+ teams cut approval time by 60%"
- **Question + Answer**: "Why do campaigns stall? Disconnected tools. Here's the fix."
- **Negative + Positive**: "No more scattered feedback. One clear approval flow."

**Constraints:**
- H1: ≤ 10 words ideal, ≤ 12 max
- Subheadline: 1-2 sentences, expands headline
- Eyebrow: Category/context (2-3 words)

### 2. Subheadlines

Expand the headline. Answer "So what?" or "How?"

**Pattern**: [Mechanism] + [Benefit]
- "Unified workspace combines planning, creation, and analytics—so nothing falls through cracks."
- "AI drafts your briefs from meeting notes—you approve, we execute."

### 3. CTAs (Call to Action)

**Primary CTA** (one per page, repeated):
- Action verb + outcome: "Start Free Trial," "Get Your Audit," "Book Demo"
- Not: "Submit," "Click Here," "Learn More" (unless secondary)

**Secondary CTA**:
- Lower commitment: "Watch Demo," "See Pricing," "Read Case Study"
- Ghost/outline style

**Micro-CTAs** (in cards, lists):
- "View case study →"
- "See how →"
- "Get the template"

### 4. Benefits (Not Features)

**Feature**: What it *has* → **Benefit**: What user *gains*

| Feature | Benefit |
|---------|---------|
| Real-time collaboration | "Your team edits together—no version conflicts" |
| Automated reports | "Monday morning reports write themselves" |
| 50+ integrations | "Connects to tools you already use" |
| SOC2 certified | "Enterprise security without enterprise complexity" |
| Drag-and-drop builder | "Build landing pages without code" |

### 5. Service/Product Descriptions

**Structure**: [What it is] + [Who it's for] + [What it delivers] + [Proof]

**Example**:
> **Campaign Management**
> For marketing teams running multi-channel campaigns. Plan, assign, track, and report in one workspace—so launch week isn't chaos.
> *Used by 2,000+ teams. Avg 40% faster launch.*

### 6. Social Proof (Testimonials)

**Format**: [Specific result] + [Context] + [Person + Role + Company]

> "We launched our Q3 campaign in 4 days instead of 3 weeks. The approval workflow alone saved us 20 hours."
> — Sarah Chen, Marketing Director, Acme Corp

**Not**: "Great tool, highly recommend!" — Useless.

### 7. FAQ

**Pattern**: [Real objection] → [Honest, specific answer]

| Bad FAQ | Good FAQ |
|---------|----------|
| "How much does it cost?" | "Starter is $49/mo for 5 users. Pro $149/mo for 25. Enterprise custom." |
| "Is it easy to use?" | "Non-technical teams build pages in < 1 hour. No code required." |
| "Do you integrate with X?" | "Yes—native integrations with Slack, Notion, Figma, GA4, HubSpot. Full API for custom." |
| "What support do you offer?" | "Email + Slack connect on Pro. 2hr SLA on Enterprise. Self-serve docs + video library." |

### 8. Microcopy

**Form fields**: Placeholder = example, not label
- `placeholder="sarah@company.com"` not `placeholder="Email"`

**Error states**: What went wrong + how to fix
- "Email invalid" → "Enter a valid work email (e.g., name@company.com)"

**Empty states**: Invite action
- "No campaigns yet" → "Create your first campaign →"

**Loading**: What's happening
- "Loading..." → "Generating your brief..."

**Success**: Confirmation + next step
- "Submitted" → "Campaign created! Invite your team to start collaborating."

## Output Format

Create `.web-studio/content/copy.md`:

```markdown
# Website Copy

## Project: [Name]
## Business Type: [agency|saas|portfolio|local-business|ecommerce]
## Primary Goal: [lead-gen|sales|showcase|booking|education|brand]
## Tone: [professional|friendly|technical|bold|warm] — from design direction

---

## Global Elements

### Navigation
- Logo: [Business Name]
- Nav Items: [Home, About, Services, Case Studies, Blog, Contact]
- CTA Button: "Start Free Trial" → /signup

### Footer
- Tagline: [One sentence value prop]
- Newsletter: "Get weekly marketing insights" + email field + "Subscribe"
- Copyright: "© 2024 [Name]. All rights reserved."

---

## Page: Home (/)

### Hero
- Eyebrow: "For Marketing Teams"
- Headline: "Launch campaigns in minutes, not weeks"
- Subheadline: "The only platform that combines planning, creation, and analytics in one workflow—so nothing falls through the cracks."
- Primary CTA: "Start Free Trial" → /signup
- Secondary CTA: "Watch 2-min Demo" → /demo
- Trust Line: "Trusted by 2,000+ teams at Stripe, Vercel, Linear, Notion, Figma"
- Logos: [stripe, vercel, linear, notion, figma]

### Problem Section
- Headline: "Why marketing campaigns get stuck"
- Pain Points:
  1. **Disconnected tools** — Planning in Notion, creating in Figma, analyzing in GA. Nothing talks to each other.
  2. **Approval bottlenecks** — Stakeholders review in email threads. Feedback gets lost. Deadlines slip.
  3. **No single source of truth** — Assets scattered across Drive, Dropbox, Slack. Version chaos.
  4. **Blind reporting** — You know what launched. You don't know what *worked* until weeks later.

### Benefits Section
- Headline: "One workspace. End-to-end visibility."
- Benefits:
  1. **Plan together** — Collaborative briefs, shared calendar, automatic timelines
  2. **Create faster** — AI drafts from briefs, brand kit locked, one-click resize
  3. **Approve cleanly** — Visual annotations, threaded feedback, one-click approval
  4. **Analyze instantly** — Live dashboards, auto-reports, channel attribution

### Social Proof (Early)
- Logo Cloud: 15+ company logos (grayscale, hover color)
- Metric Bar: "2,000+ teams • 50K campaigns • 4.9/5 avg rating • 60% faster launches"

### Features Section
- Headline: "Everything you need to run campaigns that convert"
- Features (6 cards):
  1. **Visual Campaign Planner** — Drag-and-drop timeline, dependencies, milestones
  2. **AI Brief Generator** — Meeting notes → structured brief in seconds
  3. **Brand Kit Lock** — Colors, fonts, logos enforced across every asset
  4. **Approval Workflows** — Route to right reviewers, track changes, deadline reminders
  5. **Asset Library** — Versioned, tagged, searchable, one-click export
  6. **Unified Analytics** — Cross-channel performance, ROI attribution, auto-reports

### Use Cases
- Headline: "Built for how your team works"
- Cards:
  - **Agencies** — Manage 20+ client workspaces from one account
  - **In-House Teams** — Align marketing, design, and leadership
  - **Enterprise** — SSO, audit logs, custom roles, dedicated support

### Testimonials
1. "We launched our rebrand campaign in 6 days. Previous similar project took 6 weeks."
   — Marcus Johnson, Creative Director, Bold Agency
2. "The approval workflow eliminated 90% of our email threads. My inbox thanks you."
   — Priya Patel, VP Marketing, GrowthCo
3. "Finally, analytics that show *why* a campaign worked. Not just vanity metrics."
   — David Kim, Founder, StartupLab

### Pricing Preview
- Headline: "Simple, transparent pricing"
- Tiers:
  - **Starter** — $49/mo • 5 users • 10 campaigns • Core features
  - **Pro** — $149/mo • 25 users • Unlimited • AI + Analytics + Integrations *(Most Popular)*
  - **Enterprise** — Custom • Unlimited • SSO • Audit logs • Dedicated CSM
- CTA: "Start Free Trial" (no credit card)

### FAQ
1. **Do I need a credit card to start?** No. 14-day free trial, no card required.
2. **Can I import from Notion/Asana/Trello?** Yes. One-click import for projects and tasks.
3. **What happens after the trial?** You choose a plan or downgrade to Free (limited features).
4. **Is my data secure?** SOC2 Type II certified. Encrypted at rest and in transit. GDPR compliant.
5. **Can I cancel anytime?** Yes. Monthly plans cancel immediately. Annual plans prorated refund.

### Final CTA
- Headline: "Ready to launch your best campaign yet?"
- Subheadline: "Join 2,000+ teams who've cut launch time by 60%."
- CTA: "Start Free Trial" → /signup
- Microcopy: "No credit card · 14-day trial · Cancel anytime"

---

## Page: About (/about)

### Hero
- Headline: "Built by marketers, for marketers"
- Subheadline: "We lived the chaos. We built the cure."

### Story
[3-4 paragraphs: founding story, problem observed, solution built, where we are now]

### Values
1. **Clarity over complexity** — Simple wins
2. **Speed over perfection** — Ship, learn, iterate
3. **Teams over tools** — People make campaigns work

### Team
[Key people: photo, name, role, one-line background]

---

## Page: Services (/services)

### Hero
- Headline: "Services that move the needle"
- Subheadline: "Strategy, creative, execution—we handle the full cycle."

### Service Cards (6)
[Each: Icon, Title, One-sentence description, "Learn more" link]

### Process
- Headline: "How we work together"
- Steps (5):
  1. **Discover** — Deep dive into business, audience, goals
  2. **Strategize** — Research-backed plan with measurable KPIs
  3. **Create** — Design, copy, assets built in collaborative workspace
  4. **Launch** — Coordinated rollout across channels
  5. **Optimize** — Weekly reviews, data-driven iterations

---

## Page: Contact (/contact)

### Hero
- Headline: "Let's talk about your next campaign"
- Subheadline: "Fill the form. We'll reply within 4 hours."

### Form Fields
- Name (required)
- Work Email (required, validation)
- Company (optional)
- Project Type (select: Strategy, Creative, Full Campaign, Other)
- Budget Range (select: <$10K, $10-50K, $50-100K, $100K+)
- Message (required, min 50 chars)

### Form Submit
- Button: "Send Message"
- Success: "Message sent! We'll be in touch within 4 hours."
- Error: "Something went wrong. Email us directly at hello@company.com"

### Alternative Contact
- Email: hello@company.com
- Phone: +1 (555) 123-4567 (Mon-Fri, 9-6 EST)
- Office: 123 Market St, San Francisco, CA 94102

---

## Page: Blog (/blog)

### Hero
- Headline: "Insights for modern marketing teams"
- Subheadline: "Strategy, workflows, and lessons from the front lines."

### Categories
- Campaign Strategy
- Creative Operations
- Team Workflows
- Tools & Technology
- Case Studies

---

## Page: Case Study Detail (/case-studies/[slug])

### Hero
- Client Logo + Name
- Tagline: "How [Client] achieved [result] with [Service]"
- Metrics Bar: [3 key metrics: e.g., "40% faster launch • 3x engagement • $2M pipeline"]

### Challenge
[2-3 paragraphs: business problem, constraints, stakes]

### Approach
[What we did, why, key decisions]

### Solution
[Deliverables, screenshots, key features]

### Results
[Quantified outcomes with context]

### Testimonial
[Client quote with photo, name, role]

### Related Projects
[3 cards linking to other case studies]

---

## SEO Metadata (Per Page)

| Page | Title (≤60) | Description (≤155) |
|------|-------------|-------------------|
| Home | Launch Campaigns in Minutes, Not Weeks | The only platform combining planning, creation, and analytics. 2,000+ teams cut launch time 60%. Free trial. |
| About | About Us — Built by Marketers, for Marketers | Learn our story, values, and the team behind the platform helping 2,000+ marketing teams ship faster. |
| Services | Marketing Services — Strategy, Creative, Execution | Full-cycle marketing services: strategy, creative, campaign management. Measurable results for growth teams. |
| Contact | Contact Us — Let's Talk About Your Campaign | Ready to launch better campaigns? Get in touch. We reply within 4 hours. Free consultation. |
| Blog | Marketing Insights — Strategy, Workflows, Tools | Weekly articles on campaign strategy, creative operations, team workflows, and marketing technology. |
| Case Study | [Client] Case Study — [Result] with [Service] | How [Client] achieved [specific result] using our [service]. Full breakdown with metrics. |
```

## Integration

Called by `web-studio-supervisor` after `frontend-designer`, before builders.

Inputs:
- `planning/brief.md`, `planning/pages.md` (goals, messages)
- `design/direction.md` (tone, personality)
- `design/tokens.json` (type scale for fitting)

Outputs:
- `.web-studio/content/copy.md` (all pages)
- Feeds `landing-page-builder`, `website-builder`, `seo-auditor`

## Common Pitfalls

1. **Writing before planning** → Copy must serve page goals
2. **Ignoring type scale** → Headlines too long for design
3. **Generic "we're great" copy** → Prove it with specifics
4. **No CTA consistency** → Same primary CTA everywhere
5. **Forgetting microcopy** → Errors, empty states, loading = trust builders

## Verification Checklist

- [ ] Every page has copy (no placeholders)
- [ ] Headlines pass 5-second test
- [ ] Benefits > features throughout
- [ ] CTAs consistent (same primary text)
- [ ] Testimonials specific (metric + person + company)
- [ ] FAQ answers real objections specifically
- [ ] Microcopy helpful (errors, empty, loading, success)
- [ ] Tone matches design direction
- [ ] SEO metadata complete per page
- [ ] Output written to `.web-studio/content/copy.md`