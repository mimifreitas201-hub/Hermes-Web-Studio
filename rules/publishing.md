# Shared Rules — Publishing and integrations

These rules encode how this studio actually ships sites. They exist because agents otherwise “finish” by publishing.

## Default posture

Build and review **locally**. Do not publish.

## Requires an explicit yes

| Action | Examples |
|--------|----------|
| Git remote | `git push` to a client or production remote, connecting GitHub to a host |
| Hosting publish | Vercel/Netlify production deploy, custom domain |
| Ads / pixels | Meta Pixel, Google Ads tag, TikTok pixel |
| Messaging | WhatsApp Business API, official WhatsApp widget with tracking |
| CRM | HubSpot, RD Station, spreadsheet webhooks that leave the machine |
| Analytics | GA4 / Plausible / Umami — ask first if the brief did not include it |

Local `npm run dev`, local preview, and local screenshots do **not** need extra permission.

## Lead capture

- Forms may be built immediately (UI + validation).
- Submission target stays a stub, mailto, or local handler until the user names the real endpoint.
- Pre-diagnosis / quiz modals may open automatically **only if the brief asks**.
- WhatsApp links (`https://wa.me/...`) are allowed when the user provided the number. Do not invent a number.

## Review before next phase

When the user asked for small phases: stop at the phase boundary, show what changed, wait. Do not start the next milestone unprompted if they asked to review each step.
