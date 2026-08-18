---
name: seo-auditor
description: Use when auditing a website for technical SEO. Checks titles, descriptions, headings, canonical, robots, sitemap, Open Graph, Twitter Cards, structured data, URLs, indexable content, performance basics, and internal linking. No keyword stuffing.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [seo, technical-seo, audit, metadata, structured-data, search-optimization]
    related_skills: [website-builder, accessibility-auditor, browser-tester, deploy-preparer]
---

# SEO Auditor

The SEO Auditor performs a comprehensive technical SEO audit. It checks all on-page and technical factors that affect search visibility, without engaging in keyword stuffing or manipulative tactics.

## When to Use

- After `accessibility-auditor` passes (clean codebase)
- Before `deploy-preparer` (SEO issues block launch)
- When the user wants "SEO-ready" or "optimized for search"
- As a quality gate in the supervisor pipeline

## Don't Use For

- Keyword research or content strategy
- Link building or off-page SEO
- Content writing (→ `copywriter`)
- Performance optimization (→ `performance-optimizer`)

## Audit Checklist

### 1. Page-Level Metadata (Every Page)

#### Title Tag
- [ ] Present and unique per page
- [ ] Length: 30-60 characters (ideal), max 60
- [ ] Primary keyword near start
- [ ] Brand at end: `| Brand Name`
- [ ] Accurate to page content

#### Meta Description
- [ ] Present and unique per page
- [ ] Length: 120-155 characters
- [ ] Compelling, includes primary keyword
- [ ] Accurate summary, not clickbait
- [ ] Call-to-action where appropriate

#### Canonical URL
- [ ] Present on every page
- [ ] Self-referencing (points to clean URL)
- [ ] Absolute URL with protocol
- [ ] Consistent trailing slash policy

#### Robots Meta
- [ ] `index, follow` for public pages
- [ ] `noindex, follow` for: thank you, login, admin, search results, paginated (page 2+)
- [ ] `noindex, nofollow` for: private, staging, duplicate content

### 2. Heading Structure

- [ ] One H1 per page (matches title topic)
- [ ] H1 contains primary keyword naturally
- [ ] Hierarchy: H1 → H2 → H3 (no skips)
- [ ] Headings descriptive, not generic ("Our Services" not "Services")
- [ ] No heading tags used for styling only

### 3. Open Graph (Social Sharing)

Required on all pages:
- [ ] `og:title` (unique, ≤ 60 chars)
- [ ] `og:description` (unique, ≤ 160 chars)
- [ ] `og:type` (`website` or `article`)
- [ ] `og:url` (canonical URL)
- [ ] `og:image` (1200×630px, < 5MB, absolute URL)
- [ ] `og:site_name` (brand name)

Article pages additionally:
- [ ] `article:published_time`
- [ ] `article:modified_time`
- [ ] `article:author`
- [ ] `article:section`
- [ ] `article:tag`

### 4. Twitter Cards

- [ ] `twitter:card` (`summary_large_image`)
- [ ] `twitter:title` (≤ 70 chars)
- [ ] `twitter:description` (≤ 200 chars)
- [ ] `twitter:image` (same as og:image)
- [ ] `twitter:site` (@handle)
- [ ] `twitter:creator` (@author handle)

### 5. Structured Data (JSON-LD)

Homepage:
- [ ] `Organization` or `LocalBusiness`
- [ ] `WebSite` with `SearchAction` (if site search exists)

All pages:
- [ ] `BreadcrumbList` (if breadcrumbs exist)

Article/Blog pages:
- [ ] `Article` / `BlogPosting`
- [ ] `headline`, `description`, `image`, `datePublished`, `dateModified`, `author`, `publisher`

Service/Product pages:
- [ ] `Service` / `Product`
- [ ] `name`, `description`, `image`, `offers` (if pricing), `areaServed` (if local)

Organization (global):
- [ ] `Organization`: name, url, logo, sameAs (social), contactPoint

Validation:
- [ ] Tested with Google Rich Results Test
- [ ] Tested with Schema.org Validator
- [ ] No errors, warnings acceptable

### 6. URL Structure

- [ ] Clean, descriptive, lowercase
- [ ] Hyphens not underscores (`/about-us` not `/about_us`)
- [ ] No session IDs, tracking params in canonical
- [ ] Consistent trailing slash (choose one, redirect other)
- [ ] No more than 3-4 directory levels
- [ ] Keywords in URL naturally (not stuffed)

### 7. Sitemap & Robots

#### sitemap.xml
- [ ] Auto-generated (next-sitemap or similar)
- [ ] Includes all indexable pages
- [ ] Excludes: noindex pages, admin, duplicates, paginated (page 2+)
- [ ] `lastmod` dates accurate
- [ ] `<changefreq>` and `<priority>` optional but helpful
- [ ] Submitted to Search Console

#### robots.txt
- [ ] Allows public pages
- [ ] Disallows: `/api/`, `/admin/`, `/private/`, `/search?`, `/cart`, `/checkout`
- [ ] References sitemap: `Sitemap: https://domain.com/sitemap.xml`
- [ ] No `Disallow: /` on production

### 8. Indexable Content

- [ ] No `noindex` on pages that should rank
- [ ] No blocked resources (CSS, JS) in robots.txt
- [ ] Content visible without JavaScript (or SSR/SSG renders it)
- [ ] No cloaking (same content for users and bots)
- [ ] Pagination: `rel="next/prev"` or `rel="canonical"` to view-all

### 9. Images

- [ ] All images have descriptive `alt` text
- [ ] File names descriptive (`hero-dashboard.png` not `img1.png`)
- [ ] Next-gen formats (WebP, AVIF) via `next/image`
- [ ] Width/height set (no CLS)
- [ ] Lazy loading below fold
- [ ] Responsive `sizes` attribute

### 10. Internal Linking

- [ ] Logical hierarchy (home → category → detail)
- [ ] Descriptive anchor text (not "click here")
- [ ] Important pages linked from multiple pages
- [ ] No orphan pages (every page reachable from home)
- [ ] Breadcrumbs on deep pages
- [ ] Related content links on articles/case studies

### 11. Performance Basics (Core Web Vitals)

- [ ] LCP < 2.5s (hero image optimization, font preload)
- [ ] INP < 200ms (minimize main thread work)
- [ ] CLS < 0.1 (reserved space for images/ads/fonts)
- [ ] TTFB < 800ms (edge hosting, caching)

### 12. Mobile & Technical

- [ ] Mobile-friendly (responsive, not separate m-dot)
- [ ] HTTPS everywhere (HSTS header)
- [ ] No mixed content
- [ ] WWW/non-WWW canonicalized (301 redirect)
- [ ] 404 page helpful (search, site map, contact)
- [ ] No redirect chains (>1 hop)
- [ ] No soft 404s (page returns 200 but says "not found")

### 13. International (If Applicable)

- [ ] `hreflang` tags for each language/region
- [ ] `x-default` for fallback
- [ ] Language-specific sitemaps
- [ ] Content actually translated (not auto)

## Testing Tools

```bash
# Automated checks
npm install -g @next-seo/audit  # or custom script

# Lighthouse CI
npx lhci autorun

# Manual verification
# - View source for metadata
# - Rich Results Test (Google)
# - Schema Validator
# - Mobile-Friendly Test
# - PageSpeed Insights
# - Search Console (coverage, indexing)
```

## Output Report

Create `.web-studio/reviews/seo-report.md`:

```markdown
# Technical SEO Audit Report

## Project: [Name]
## Date: [Date]
## Domain: [domain.com]
## Pages Audited: [count]

---

## Summary

| Category | Pass | Fail | Warning | N/A |
|----------|------|------|---------|-----|
| Metadata | 45 | 3 | 2 | 0 |
| Headings | 12 | 1 | 0 | 0 |
| Open Graph | 28 | 0 | 1 | 0 |
| Twitter Cards | 14 | 2 | 0 | 0 |
| Structured Data | 8 | 2 | 0 | 0 |
| URLs | 15 | 0 | 1 | 0 |
| Sitemap/Robots | 6 | 1 | 0 | 0 |
| Images | 20 | 3 | 0 | 0 |
| Internal Links | 10 | 2 | 0 | 0 |
| Performance | 3 | 1 | 0 | 0 |
| Technical | 8 | 0 | 1 | 0 |
| **Total** | **169** | **15** | **5** | **0** |

---

## Critical Failures (Must Fix)

### 1. Missing meta description on 3 pages
**Pages**: `/services/seo`, `/case-studies/project-x`, `/blog/post-3`
**Fix**: Add unique meta descriptions (120-155 chars)

### 2. Structured Data: Article missing on blog posts
**Pages**: All `/blog/[slug]`
**Issue**: No `BlogPosting` schema
**Fix**: Add JSON-LD with headline, datePublished, author, publisher

### 3. LCP > 2.5s on homepage
**Metric**: 3.2s (mobile)
**Cause**: Hero image not preloaded, large PNG
**Fix**: Convert to WebP, add `<link rel="preload" as="image">`, use `priority` on next/image

### 4. robots.txt blocks /blog/ (staging config)
**Issue**: `Disallow: /blog/` in production robots.txt
**Fix**: Remove disallow, ensure only admin/api blocked

---

## Warnings (Should Fix)

### 1. Twitter Card missing on 2 pages
**Pages**: `/privacy`, `/terms`
**Fix**: Add twitter:card meta tags

### 2. Image alt text generic on 3 hero images
**Pages**: Home, About, Services
**Issue**: `alt="Hero image"`
**Fix**: Descriptive alt: "Team collaborating on marketing campaign dashboard"

### 3. Internal links: 2 orphan pages
**Pages**: `/careers`, `/press`
**Fix**: Add to footer navigation or relevant parent pages

---

## Passed (Verified)

- ✅ All pages have unique titles (30-60 chars)
- ✅ H1 hierarchy correct on all pages
- ✅ Open Graph complete on all pages
- ✅ og:image 1200×630px, WebP, <5MB
- ✅ Canonical URLs self-referencing, absolute
- ✅ Sitemap.xml auto-generated, accurate lastmod
- ✅ robots.txt allows all public content
- ✅ HTTPS enforced, HSTS header
- ✅ No redirect chains
- ✅ 404 page helpful with search
- ✅ URLs clean, hyphenated, lowercase
- ✅ Breadcrumbs on all deep pages

---

## Verdict: CONDITIONAL PASS
Fix 4 critical issues before deploy. Estimated effort: 1-2 hours.
```

## Integration

Called by `web-studio-supervisor` after `accessibility-auditor`, before `browser-tester`.

Inputs:
- Build directory (dev server + production build)
- `lib/data/content/` (for metadata generation verification)
- `next-sitemap` output or equivalent

Outputs:
- `.web-studio/reviews/seo-report.md`
- Fixes applied to `build/` (metadata, structured data, sitemap config)

## Common Pitfalls

1. **Auditing dev build only** → Must audit production build (minified, optimized)
2. **Missing structured data on dynamic pages** → Blog posts, case studies need templates
3. **og:image not absolute** → Must be full URL `https://domain.com/og.jpg`
4. **Keyword stuffing in titles/descriptions** → Write for humans, include keyword naturally
5. **No sitemap automation** → Manual sitemaps drift. Use `next-sitemap` or framework equivalent.
6. **Ignoring INP/CLS** → Core Web Vitals are ranking factors.

## Verification Checklist

- [ ] Every page has unique title + meta description
- [ ] H1 hierarchy correct
- [ ] Open Graph + Twitter Cards complete
- [ ] Structured data valid (Rich Results Test passes)
- [ ] Canonical URLs correct
- [ ] Sitemap.xml + robots.txt correct
- [ ] Images optimized + alt text descriptive
- [ ] Internal linking logical, no orphans
- [ ] Core Web Vitals targets met (LCP, INP, CLS)
- [ ] HTTPS, redirects, 404 handled
- [ ] Report written with specific fixes
- [ ] Verdict clear