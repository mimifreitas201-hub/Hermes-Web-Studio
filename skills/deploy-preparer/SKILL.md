---
name: deploy-preparer
description: Use when preparing a website for production deployment. Verifies build, environment variables, secrets, .gitignore, TypeScript errors, lint, dependencies, and creates deployment checklist. Never commits tokens or credentials.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [deployment, production, build, environment, secrets, ci-cd, vercel, checklist]
    related_skills: [website-builder, performance-optimizer, browser-tester, seo-auditor]
---

# Deploy Preparer

The Deploy Preparer ensures a website is production-ready. It runs all pre-deployment checks, verifies configuration, scrubs secrets, and produces a deployment checklist.

## When to Use

- After `performance-optimizer` passes (final quality gate)
- Before any deployment (Vercel, Netlify, Cloudflare, Docker, static hosting)
- When the user says "prepare for deploy" or "make it production-ready"
- As the final gate in the supervisor pipeline

## Don't Use For

- Building the site (→ `website-builder`)
- Performance optimization (→ `performance-optimizer`)
- Writing deployment scripts (→ platform-specific, not this skill)

## Pre-Deployment Checklist

### 1. Build Verification

```bash
# Must pass with zero errors
npm run build

# TypeScript strict check
npx tsc --noEmit

# Lint
npm run lint

# Tests (if configured)
npm run test        # unit
npm run test:e2e    # e2e (playwright)
```

**Requirements:**
- [ ] `npm run build` exits 0, no errors
- [ ] `tsc --noEmit` exits 0, no errors
- [ ] `npm run lint` exits 0, no errors (warnings acceptable)
- [ ] All tests pass
- [ ] Build output size reasonable (< 500KB JS gzipped for typical site)

### 2. Environment Variables

#### Required Files
- [ ] `.env.example` exists with all required keys (no values)
- [ ] `.env.local` / `.env.production` NOT in git (in .gitignore)
- [ ] Production env vars documented in deployment platform

#### Variable Categories
```bash
# .env.example
# Public (safe to expose in client bundle)
NEXT_PUBLIC_SITE_URL=https://domain.com
NEXT_PUBLIC_GA_ID=G-XXXXXXXXXX
NEXT_PUBLIC_API_URL=https://api.domain.com

# Private (server-only, NEVER in client)
DATABASE_URL=
AUTH_SECRET=
EMAIL_API_KEY=
STRIPE_SECRET_KEY=
WEBHOOK_SECRET=
```

#### Verification
- [ ] No `NEXT_PUBLIC_` secrets (by definition public)
- [ ] No private keys in `.env.example`
- [ ] All private vars used only in server code (API routes, Server Components)
- [ ] Production values set in deployment platform (Vercel: Settings → Environment Variables)

### 3. Secrets & Security Audit

#### Scan for Accidental Commits
```bash
# Check git history for secrets
git log --all --full-history --oneline -- "**/.env*"
git log --all --full-history --oneline -- "**/secrets*"
git log --all --full-history --oneline -- "**/*secret*"

# Use truffleHog or git-secrets if available
npx trufflehog3 filesystem . --fail
```

#### Patterns to Flag
- API keys (sk_, pk_, ghp_, glpat_, etc.)
- Database URLs (postgres://, mongodb://, mysql://)
- JWT secrets
- AWS keys (AKIA...)
- Private keys (-----BEGIN PRIVATE KEY-----)
- Webhook secrets

**Requirements:**
- [ ] No secrets in git history (or rotated if found)
- [ ] `.gitignore` excludes `.env*`, `*.pem`, `*.key`, `secrets/`
- [ ] No hardcoded secrets in source code
- [ ] HTTPS enforced (HSTS header in production)

### 4. .gitignore Verification

Must include:
```gitignore
# Dependencies
node_modules/
.pnp
.pnp.js

# Build
.next/
out/
build/
dist/

# Environment
.env
.env.*
!.env.example

# Logs
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Testing
coverage/
.nyc_output/

# IDE
.idea/
.vscode/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Vercel/Netlify
.vercel
.netlify

# TypeScript
*.tsbuildinfo
```

**Requirements:**
- [ ] `node_modules/` ignored
- [ ] Build output ignored (`.next/`, `out/`, `dist/`)
- [ ] All `.env*` ignored except `.env.example`
- [ ] IDE/OS files ignored
- [ ] No sensitive patterns tracked

### 5. Dependency Audit

```bash
# Check for vulnerabilities
npm audit

# Check for outdated
npm outdated

# Check bundle impact
npx bundlephobia <package>  # for new deps
```

**Requirements:**
- [ ] `npm audit` : 0 critical, 0 high (moderate/low acceptable with justification)
- [ ] No unused dependencies (`depcheck` or manual review)
- [ ] No duplicate dependencies (`npm ls <pkg>` shows single version)
- [ ] Lockfile committed (`package-lock.json` or `yarn.lock` or `pnpm-lock.yaml`)

### 6. Performance & SEO Baseline

- [ ] Lighthouse Performance ≥ 90 (from `performance-optimizer`)
- [ ] All Core Web Vitals "Good"
- [ ] SEO audit passes (from `seo-auditor`)
- [ ] Accessibility audit passes (from `accessibility-auditor`)

### 7. Platform-Specific Configuration

#### Vercel (Recommended for Next.js)
```json
// vercel.json (optional, usually not needed)
{
  "buildCommand": "npm run build",
  "devCommand": "npm run dev",
  "installCommand": "npm install",
  "framework": "nextjs",
  "regions": ["iad1"],
  "functions": {
    "app/api/**/*.ts": {
      "maxDuration": 30
    }
  },
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "X-Content-Type-Options", "value": "nosniff" },
        { "key": "X-Frame-Options", "value": "DENY" },
        { "key": "X-XSS-Protection", "value": "1; mode=block" },
        { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" }
      ]
    }
  ]
}
```

**Requirements:**
- [ ] Project linked to Vercel (or target platform)
- [ ] Custom domain configured (or preview URL works)
- [ ] Environment variables set in platform dashboard
- [ ] Build command correct (`npm run build`)
- [ ] Output directory correct (`.next` for Next.js)
- [ ] Preview deployments enabled for PRs

#### Netlify
```toml
# netlify.toml
[build]
  command = "npm run build"
  publish = ".next"

[functions]
  node_bundler = "esbuild"

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    X-Frame-Options = "DENY"
    X-XSS-Protection = "1; mode=block"
```

#### Docker (If Needed)
```dockerfile
# Dockerfile
FROM node:20-alpine AS base
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

FROM base AS builder
RUN npm ci
COPY . .
RUN npm run build

FROM base AS runner
COPY --from=builder /app/public ./public
COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static
EXPOSE 3000
CMD ["node", "server.js"]
```

**Requirements:**
- [ ] Multi-stage build for small image
- [ ] `output: 'standalone'` in next.config.js
- [ ] Non-root user
- [ ] Health check endpoint

### 8. Analytics & Monitoring

- [ ] Google Analytics / Plausible / Umami configured
- [ ] Error tracking (Sentry, LogRocket, or similar)
- [ ] Uptime monitoring (Pingdom, UptimeRobot, Vercel Analytics)
- [ ] Performance monitoring (Vercel Speed Insights, PageSpeed API)

### 9. Legal & Compliance

- [ ] Privacy Policy page (`/privacy`)
- [ ] Terms of Service page (`/terms`)
- [ ] Cookie consent (if tracking/analytics)
- [ ] GDPR/CCPA compliance notes in privacy policy

### 10. Final Smoke Test

Deploy to preview/staging and verify:
- [ ] Homepage loads
- [ ] All main pages load
- [ ] Forms submit (test mode)
- [ ] Mobile navigation works
- [ ] No console errors
- [ ] Images load (no broken)
- [ ] Analytics firing
- [ ] SSL certificate valid
- [ ] WWW/non-WWW redirect works
- [ ] 404 page shows

## Output Report

Create `.web-studio/reviews/deploy-checklist.md`:

```markdown
# Deployment Checklist

## Project: [Name]
## Date: [Date]
## Target Platform: Vercel
## Preview URL: https://project-git-main-user.vercel.app
## Production Domain: https://domain.com

---

## Build & Code Quality

| Check | Status | Notes |
|-------|--------|-------|
| npm run build | ✅ PASS | 0 errors, 12s |
| tsc --noEmit | ✅ PASS | Strict mode |
| npm run lint | ✅ PASS | 0 errors, 3 warnings |
| Unit tests | ✅ PASS | 47/47 |
| E2E tests | ✅ PASS | 64/64 |
| Bundle size (JS gzipped) | ✅ PASS | 142KB |

---

## Environment & Secrets

| Check | Status | Notes |
|-------|--------|-------|
| .env.example complete | ✅ PASS | 12 vars documented |
| No secrets in git | ✅ PASS | truffleHog clean |
| .gitignore correct | ✅ PASS | All patterns covered |
| Prod env vars set in Vercel | ✅ PASS | 8 private, 4 public |
| No NEXT_PUBLIC_ secrets | ✅ PASS | Verified |

---

## Security

| Check | Status | Notes |
|-------|--------|-------|
| HTTPS enforced | ✅ PASS | HSTS via Vercel |
| Security headers | ✅ PASS | CSP, X-Frame, etc. |
| No mixed content | ✅ PASS | All assets HTTPS |
| Dependencies audit | ✅ PASS | 0 critical/high |

---

## Performance & SEO

| Check | Status | Notes |
|-------|--------|-------|
| Lighthouse Perf | ✅ PASS | 94 |
| LCP | ✅ PASS | 2.1s |
| INP | ✅ PASS | 120ms |
| CLS | ✅ PASS | 0.03 |
| SEO Audit | ✅ PASS | 0 critical |
| Accessibility | ✅ PASS | WCAG AA |

---

## Platform Config

| Check | Status | Notes |
|-------|--------|-------|
| Vercel project linked | ✅ PASS | project-xyz |
| Custom domain | ✅ PASS | domain.com + www |
| Preview deployments | ✅ PASS | Enabled for PRs |
| Build command | ✅ PASS | npm run build |
| Output directory | ✅ PASS | .next |
| Functions config | ✅ PASS | 30s maxDuration |

---

## Monitoring & Legal

| Check | Status | Notes |
|-------|--------|-------|
| Analytics (GA4) | ✅ PASS | G-XXXXXXXXXX |
| Error tracking (Sentry) | ✅ PASS | DSN configured |
| Uptime monitoring | ✅ PASS | Vercel Analytics |
| Privacy Policy | ✅ PASS | /privacy |
| Terms of Service | ✅ PASS | /terms |
| Cookie consent | ✅ PASS | Banner implemented |

---

## Smoke Test (Preview Deployment)

| Check | Status | Notes |
|-------|--------|-------|
| Homepage | ✅ PASS | Loads in 1.2s |
| All pages | ✅ PASS | 8/8 pages |
| Forms | ✅ PASS | Contact, newsletter |
| Mobile nav | ✅ PASS | Drawer works |
| Console errors | ✅ PASS | 0 |
| Images | ✅ PASS | All load |
| Analytics | ✅ PASS | Events firing |
| SSL | ✅ PASS | Valid cert |
| Redirects | ✅ PASS | www → non-www |

---

## Verdict: ✅ READY FOR PRODUCTION DEPLOYMENT

All checks pass. Safe to deploy to production.

---

## Rollback Plan

If issues detected post-deploy:
1. Vercel: Instant rollback to previous deployment (dashboard → deployments → promote)
2. DNS: TTL 300s, changes propagate in ~5 min
3. Database: Migrations are backward-compatible (no breaking changes)
4. Monitoring: Alert on error rate > 1%, LCP > 4s
```

## Integration

Called by `web-studio-supervisor` as final phase (Phase 6).

Inputs:
- `build/` directory (production build)
- All previous review reports
- `package.json`, `next.config.js`, `vercel.json`/`netlify.toml`

Outputs:
- `.web-studio/reviews/deploy-checklist.md`
- Verified production-ready codebase

## Common Pitfalls

1. **Checking dev build only** → Must run `npm run build` (production)
2. **Forgetting env vars in platform** → Local ≠ production
3. **Committing `.env.local`** → Use `.gitignore`, verify with `git status`
4. **No rollback plan** → Always have one-click rollback
5. **Skipping smoke test** → Preview deployment ≠ local dev server

## Verification Checklist

- [ ] Production build passes (build, typecheck, lint, tests)
- [ ] Environment variables documented and set in platform
- [ ] No secrets in git (history + current)
- [ ] .gitignore comprehensive
- [ ] Dependencies clean (audit, outdated, duplicates)
- [ ] Performance, SEO, accessibility baselines met
- [ ] Platform configured (domain, build, env, headers)
- [ ] Monitoring and legal pages in place
- [ ] Smoke test on preview deployment passes
- [ ] Deploy checklist written with verdict