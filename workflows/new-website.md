# Workflow: new-website

## Trigger
`/build-site` or “build a complete website for …”

## Inputs
Business type, goal, audience, optional stack and assets.

## Steps
1. Seed `.web-studio/` from `context/templates/` if missing.
2. `website-planner` → brief, sitemap, components, stack.
3. `template-selector` → structural starting point (customize, do not reskin).
4. `frontend-designer` → tokens + direction.
5. `copywriter` → page copy.
6. `website-builder` → implement.
7. Run `quality/visual-quality-loop.md`.
8. `ui-critic` → `responsive-fixer` → `browser-tester`.
9. Optional: a11y, SEO, performance if the user asked for a production-ready first version.
10. Stop. Do not publish.

## Required skills
website-planner, template-selector, frontend-designer, copywriter, website-builder, ui-critic, browser-tester, responsive-fixer

## Optional skills
lead-capture, accessibility-auditor, seo-auditor, performance-optimizer, deploy-preparer

## Validation
`quality/definition-of-done.md` all three axes.

## Completion
Local site runs, context files filled, CRITICAL visual/runtime = 0, owner can review in the browser.
