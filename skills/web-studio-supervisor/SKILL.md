---
name: web-studio-supervisor
description: Use when orchestrating a complete website project. This skill coordinates all other web-studio skills to plan, design, build, test, and deploy production-ready websites with AI agents.
version: 2.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [web-development, orchestration, supervisor, ai-agents, website-builder]
    related_skills: [website-planner, frontend-designer, template-selector, landing-page-builder, website-builder, lead-capture, ui-critic, responsive-fixer, accessibility-auditor, seo-auditor, browser-tester, performance-optimizer, copywriter, deploy-preparer]
---

# Web Studio Supervisor

The Web Studio Supervisor is the master orchestrator for building complete websites with AI agents. It understands the user's request, breaks it into phases, and delegates to specialized skills in the correct order.

## Framework (v2)

This skill is the entry to the **Hermes Web Studio** system, not a lone prompt.

1. Load `rules/general.md` and `rules/publishing.md`.
2. Load `quality/definition-of-done.md` and `quality/visual-quality-loop.md`.
3. Seed or read the consumer project's `.web-studio/` (`context/templates/`).
4. Read `.web-studio/decisions.md` before reversing a choice.
5. Pick a **command / workflow** from `framework.yaml`. Do not run every skill.
6. Agents coordinate (`agents/`). Skills execute (`skills/`).
7. After UI edits run `hooks/after-ui-change.md`. Never treat `npm run build` as visual proof.
8. Do not publish, push to a client remote, or wire Pixel / WhatsApp API / CRM unless the user said so.

Suggested start: `/build-site`, `/build-landing`, `/audit`, `/critique`, `/deploy-check`.

## When to Use

- Building a complete website from scratch
- Creating a landing page with full design → build → test pipeline
- Redesigning an existing website with quality gates
- Any multi-phase web project requiring coordination

## Don't Use For

- Single, isolated tasks (e.g., "fix this CSS bug" → use `responsive-fixer` directly)
- Quick copy changes (→ use `copywriter`)
- One-off accessibility checks (→ use `accessibility-auditor`)

## Supervision Process

### Phase 1: Understanding & Planning
1. **Receive user request** - Parse business type, goals, stack preference, scope
2. **Invoke `website-planner`** - Create sitemap, page list, component inventory, IA, CTAs
3. **Output**: `planning/brief.md` + `planning/sitemap.md` + `planning/components.md`

### Phase 2: Visual Direction & Templates
4. **Invoke `template-selector`** - Pick structural template by business category
5. **Invoke `frontend-designer`** - Create design system: colors, type, spacing, components
6. **Output**: `design/tokens.json` + `design/components.md` + `design/direction.md`

### Phase 3: Content & Copy
7. **Invoke `copywriter`** - Write all headlines, body copy, CTAs, microcopy per page
8. **Output**: `content/copy.md` per page

### Phase 4: Implementation
9. **Invoke `landing-page-builder`** (for single-page) OR `website-builder` (for multi-page)
10. **Build**: Create project structure, components, pages, styles
11. **Output**: Working codebase in `build/`

### Phase 5: Quality Gates (Iterate Until Clean)
12. **Invoke `ui-critic`** - Visual design review → prioritized fix list
13. **Invoke `responsive-fixer`** - Test/fix mobile, tablet, desktop, large screens
14. **Invoke `accessibility-auditor`** - WCAG AA compliance check
15. **Invoke `seo-auditor`** - Technical SEO audit
16. **Invoke `browser-tester`** - Real browser test: nav, forms, console, viewports
17. **Invoke `performance-optimizer`** - Bundle, images, fonts, CLS, LCP
18. **Re-run browser-tester** after fixes

### Phase 6: Deploy Preparation
19. **Invoke `deploy-preparer`** - Build check, env vars, secrets, lint, typecheck
20. **Output**: Deploy-ready project + deployment checklist

## Decision Logic: Which Skills to Call

| User Request | Skills Invoked |
|--------------|----------------|
| "Build a website for X" | All phases (1-20) |
| "Create a landing page" | 1-4, 7-11, 13-20 |
| "Redesign my site" | 2-3, 7-18 |
| "Fix mobile issues" | 13 |
| "Audit accessibility" | 14 |
| "Improve SEO" | 15 |
| "Test in browser" | 16 |
| "Optimize performance" | 17 |
| "Prepare for deploy" | 19-20 |

## Quality Gates

Each phase has a **Definition of Done**:

- **Planning**: Sitemap approved, components listed, stack chosen
- **Design**: Tokens file complete, component specs written, direction documented
- **Copy**: All page copy written, no placeholder text
- **Build**: Dev server runs, all pages render, no console errors
- **UI Critique**: No CRITICAL issues, ≤ 2 HIGH issues
- **Responsive**: No horizontal overflow at 320px, 768px, 1440px, 1920px
- **Accessibility**: Zero WCAG AA violations
- **SEO**: All technical checks pass
- **Browser Test**: All user flows work, zero console errors
- **Performance**: LCP < 2.5s, CLS < 0.1, no unused JS
- **Deploy**: Clean build, typecheck pass, lint pass, no secrets

## Integration with Other Skills

The supervisor **does not write code or design**. It:
- Creates the execution plan
- Calls each skill with the right context
- Passes artifacts between skills
- Tracks quality gate status
- Decides when to iterate vs. proceed

Each skill receives:
- The user's original request
- All previous skill outputs
- The current project state

## Output Format

The supervisor maintains a **project state file** at `.web-studio/state.json`:

```json
{
  "phase": "browser-testing",
  "userRequest": "Build a SaaS landing page...",
  "businessType": "saas",
  "stack": "nextjs-tailwind-ts",
  "artifacts": {
    "planning": ["brief.md", "sitemap.md", "components.md"],
    "design": ["tokens.json", "components.md", "direction.md"],
    "content": ["copy.md"],
    "build": "build/"
  },
  "qualityGates": {
    "planning": "pass",
    "design": "pass",
    "copy": "pass",
    "build": "pass",
    "ui-critique": "pass",
    "responsive": "pass",
    "accessibility": "pass",
    "seo": "pass",
    "browser-test": "in-progress",
    "performance": "pending",
    "deploy": "pending"
  },
  "currentSkill": "browser-tester",
  "iterations": 1
}
```

## Common Pitfalls

1. **Skipping planning** → Leads to scope creep and rework. Always run `website-planner` first for multi-page sites.
2. **Running all skills blindly** → Waste of tokens. Use the decision table above.
3. **Not iterating after UI critique** → The critic finds issues; the builder must fix them before proceeding.
4. **Assuming code works without browser test** → Never skip `browser-tester`.
5. **Forgetting deploy prep** → Secrets in git, failed builds, missing env vars.

## Verification Checklist

- [ ] User request parsed and business type identified
- [ ] Planning complete (brief, sitemap, components)
- [ ] Design system created (tokens, components, direction)
- [ ] Copy written for all pages
- [ ] Build runs without errors
- [ ] UI critique: no CRITICAL, ≤ 2 HIGH
- [ ] Responsive: tested at 4 breakpoints
- [ ] Accessibility: WCAG AA clean
- [ ] SEO: all technical checks pass
- [ ] Browser test: all flows work, zero console errors
- [ ] Performance: LCP < 2.5s, CLS < 0.1
- [ ] Deploy: clean build, typecheck, lint, no secrets