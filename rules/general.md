# Shared Rules — General

Load these rules at the start of any Hermes Web Studio task. Skills should reference this file instead of repeating the same policy.

## Scope

Hermes Web Studio builds, reviews, tests, and prepares websites. It does not invent adoption metrics, publish without permission, or treat a green build as a finished product.

## Always

1. Read `.web-studio/` in the **target website project** before changing code. If the folder is missing, create it from `context/templates/`.
2. Read `.web-studio/decisions.md` before contradicting a prior technical or visual decision.
3. Separate three quality axes: **code**, **functional**, **visual**. All three must pass for a complete site.
4. Prefer the smallest skill set that answers the request. Do not run the full pipeline for a one-line CSS fix.
5. Work in small reviewable phases when the user asked for incremental delivery.
6. Verify with tools. Do not claim a page works because the source looks correct.
7. Keep copy specific to the business. If the company name can be swapped and the sentence still works, rewrite it.
8. Keep visual direction specific to the subject. Avoid the current AI-default palettes unless the brief asks for them.

## Never

1. Treat `npm run build` as proof the website is ready.
2. Publish, connect a domain, push to a client Git remote, install Meta Pixel, wire WhatsApp Business, or connect CRM without explicit user permission.
3. Commit `.env`, API keys, tokens, or credentials.
4. Print full secrets in logs or chat.
5. Approve your own implementation. Builder writes, critic reviews, QA tries to break it.
6. Delete the user's existing site or force-push shared history.
7. Copy third-party prompts, design systems, or copyrighted templates into this project.

## Language

- Framework docs and SKILL.md files stay in English so other developers can contribute.
- Talk to the current user in their preferred language (Brazilian Portuguese unless they switch).

## Output locations in a consumer project

```
.web-studio/
  project.md
  brand.md
  audience.md
  design-system.md
  architecture.md
  decisions.md
  issues.md
  progress.md
  reviews/          # critique and audit reports
```

Implementation lives in the project's own source tree, not inside the Hermes Web Studio repo.
