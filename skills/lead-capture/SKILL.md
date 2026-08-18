---
name: lead-capture
description: Use when adding forms, quiz/pre-diagnosis modals, WhatsApp CTAs, or lead funnels on a landing page. Builds capture UI locally; never wires Pixel, CRM, or WhatsApp API without permission.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [lead-capture, forms, modal, conversion, whatsapp, landing-page]
    related_skills: [landing-page-builder, copywriter, website-builder, browser-tester]
---

# Lead Capture

Builds the conversion machinery of a marketing site: forms, optional pre-diagnosis modals, WhatsApp deep links, success states. UI first. Integrations only with an explicit yes.

## When to Use

- Landing pages whose job is a lead
- “Open the quiz / pre-diagnóstico on load”
- Contact forms, newsletter bars, sticky mobile CTA
- WhatsApp click-to-chat when the owner gave a number

## Don't Use For

- Installing Meta Pixel, GA, or CRM by default
- Inventing a phone number or inbox
- Multi-page product apps with auth (different problem)

## Rules

Load `rules/publishing.md` and `rules/accessibility.md`.

## Patterns

### 1. Standard form

Fields only as needed: name, email, optional company, message or one qualifier.

- Labels + errors + `aria-live` on the status region
- Button label is the action (“Quero o diagnóstico”, “Pedir orçamento”)
- Success copy says what happens next and when
- Submit handler: stub / `mailto:` / local JSON until the owner names a webhook

### 2. Pre-diagnosis / quiz modal

Use when the brief asks for a short qualifier before contact.

- 3–6 questions max
- Progress indicator
- Can auto-open **only if requested**
- Focus trap, Escape, return focus to the opener
- Final step is the form or WhatsApp with the answers summarized

### 3. WhatsApp CTA

- `https://wa.me/<digits>?text=<urlencoded>`
- Number must come from the owner
- Prefill text specific to the offer, not “Hello I saw your website”
- Secondary to the form unless the owner wants WhatsApp-first

### 4. Sticky mobile CTA

After the hero, a fixed bar with the same primary label. Safe-area padding. Does not cover form fields.

## Permission wall

| Piece | Default |
|-------|---------|
| Form UI | Build |
| Modal UI | Build if asked |
| WhatsApp link | Build if number provided |
| Pixel / tag manager | Ask |
| CRM / sheet webhook | Ask |
| WhatsApp Business API | Ask |

## Quality

- Keyboard through the modal
- Errors are readable, not only red borders
- No double scroll lock bugs
- Tested at 320px
- Never claim “leads are arriving” without a real endpoint

## Output

Document the capture path in `.web-studio/architecture.md` (where submits go) and add a DECISION if auto-open was chosen.
