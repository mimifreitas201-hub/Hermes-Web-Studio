---
name: performance-optimizer
description: Use when optimizing a website for Core Web Vitals and performance. Analyzes JavaScript bundles, images, fonts, lazy loading, rendering, caching, CLS, LCP, INP. Makes targeted improvements without sacrificing functionality.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [performance, optimization, core-web-vitals, lcp, cls, inp, bundle, images, fonts, caching]
    related_skills: [website-builder, browser-tester, deploy-preparer, seo-auditor]
---

# Performance Optimizer

The Performance Optimizer analyzes and improves a website's Core Web Vitals and overall performance. It makes targeted, measurable improvements without removing necessary functionality.

## When to Use

- After `browser-tester` passes (working baseline)
- Before `deploy-preparer` (performance is a launch criterion)
- When the user specifies performance targets
- When Lighthouse/PageSpeed scores are below thresholds

## Don't Use For

- Initial implementation (→ `website-builder`)
- Accessibility fixes (→ `accessibility-auditor`)
- SEO metadata (→ `seo-auditor`)
- Visual design (→ `ui-critic`)

## Target Metrics (Core Web Vitals)

| Metric | Good | Needs Improvement | Poor |
|--------|------|-------------------|------|
| **LCP** (Largest Contentful Paint) | ≤ 2.5s | 2.5s - 4.0s | > 4.0s |
| **INP** (Interaction to Next Paint) | ≤ 200ms | 200ms - 500ms | > 500ms |
| **CLS** (Cumulative Layout Shift) | ≤ 0.1 | 0.1 - 0.25 | > 0.25 |

Additional:
- **TTFB** (Time to First Byte) ≤ 800ms
- **FCP** (First Contentful Paint) ≤ 1.8s
- **TBT** (Total Blocking Time) ≤ 200ms

## Analysis Process

### 1. Baseline Measurement

Run Lighthouse CI on production build:
```bash
npx lhci autorun --collect.settings.url=http://localhost:3000
```

Or PageSpeed Insights API for production URL.

Capture:
- LCP element (what is it? image? text? video?)
- INP interactions (which are slow?)
- CLS shifts (when? what moves?)
- Bundle sizes (JS, CSS)
- Request waterfall

### 2. JavaScript Optimization

#### Bundle Analysis
```bash
# Next.js
ANALYZE=true npm run build
# Opens bundle analyzer at http://localhost:8888
```

**Common Issues & Fixes:**

| Issue | Detection | Fix |
|-------|-----------|-----|
| Large vendor chunks | Bundle analyzer shows > 200KB vendor | Enable `optimizePackageImports` in next.config.js |
| Duplicate dependencies | Multiple versions of same lib | `npm dedupe`, check `package.json` |
| Unused code | Coverage tab in DevTools | Tree-shake, remove dead imports |
| Heavy libraries | Moment.js, Lodash, date-fns full | Use lighter alternatives (date-fns modular, dayjs) |
| Client components too large | 'use client' on big pages | Move logic to Server Components, pass data as props |

**Next.js Specific:**
```javascript
// next.config.js
module.exports = {
  experimental: {
    optimizePackageImports: ['lucide-react', 'framer-motion', '@radix-ui/react-icons'],
  },
  // Reduce client bundle
  webpack: (config, { isServer }) => {
    if (!isServer) {
      config.optimization.splitChunks = {
        chunks: 'all',
        cacheGroups: {
          default: false,
          vendors: false,
          commons: {
            name: 'commons',
            chunks: 'all',
            minChunks: 2,
          },
        },
      }
    }
    return config
  },
}
```

#### Code Splitting
- [ ] Dynamic imports for heavy components (modals, charts, editors)
- [ ] `next/dynamic` with `ssr: false` for client-only libs
- [ ] Route-level splitting automatic in App Router

#### Third-Party Scripts
- [ ] Load async/defer
- [ ] Self-host when possible (Google Fonts, analytics)
- [ ] Use `next/script` with `strategy: 'lazyOnload'` or `'afterInteractive'`

### 3. Image Optimization

**Checklist:**
- [ ] All images use `next/image` (or framework equivalent)
- [ ] Hero/LCP image: `priority` + `fetchPriority="high"` + preload
- [ ] Proper `sizes` attribute (not default 100vw)
- [ ] Modern formats: WebP/AVIF automatic
- [ ] Width/height set (prevents CLS)
- [ ] Lazy loading below fold (default)
- [ ] Appropriate quality (75-85 for photos, 90 for UI)
- [ ] No images > 2x display size
- [ ] Responsive images for different densities

**LCP Image Pattern:**
```tsx
// Hero image - LCP candidate
<Image
  src="/hero.webp"
  alt="Descriptive alt text"
  width={1920}
  height={1080}
  priority
  fetchPriority="high"
  sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 1200px"
  quality={85}
  placeholder="blur"
  blurDataURL="data:image/..."
/>
```

**Preload in Layout:**
```tsx
// app/layout.tsx
export default function RootLayout({ children }) {
  return (
    <html>
      <head>
        <link rel="preload" as="image" href="/hero.webp" />
      </head>
      <body>{children}</body>
    </html>
  )
}
```

### 4. Font Optimization

**Checklist:**
- [ ] Self-hosted via `next/font` (no Google Fonts requests)
- [ ] Variable fonts (single file, multiple weights)
- [ ] `display: swap` (fallback shows immediately)
- [ ] Preload critical fonts
- [ ] Subset fonts (only used characters/glyphs)
- [ ] Fallback fonts match metrics (size-adjust, ascent-override)

**Next.js Font Config:**
```tsx
// app/layout.tsx
import { Inter, Fraunces } from 'next/font/google'

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-body',
  preload: true,
  fallback: ['system-ui', 'sans-serif'],
  adjustFontFallback: 'Inter', // metric override
})

const fraunces = Fraunces({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-display',
  preload: true,
  weight: ['400', '600', '700'],
  fallback: ['Georgia', 'serif'],
  adjustFontFallback: 'Fraunces',
})

export default function RootLayout({ children }) {
  return (
    <html className={`${inter.variable} ${fraunces.variable}`}>
      <body>{children}</body>
    </html>
  )
}
```

**CSS Fallback Metrics:**
```css
/* globals.css */
@font-face {
  font-family: 'Inter-fallback';
  src: local('Arial');
  size-adjust: 100.06%;
  ascent-override: 90%;
  descent-override: 22%;
  line-gap-override: 0%;
}

@font-face {
  font-family: 'Fraunces-fallback';
  src: local('Georgia');
  size-adjust: 115%;
  ascent-override: 100%;
  descent-override: 25%;
  line-gap-override: 0%;
}
```

### 5. CSS Optimization

- [ ] Critical CSS inlined (Next.js does this automatically)
- [ ] Unused CSS removed (PurgeCSS via Tailwind)
- [ ] No `@import` in CSS (blocks parsing)
- [ ] Minimal CSS-in-JS runtime (prefer Tailwind/ CSS Modules)

### 6. Rendering Strategy

**Next.js App Router:**
- [ ] Default: Server Components (no JS sent to client)
- [ ] `'use client'` only where needed (interactivity, hooks, browser APIs)
- [ ] Streaming with `Suspense` for slow data
- [ ] `generateStaticParams` for static pages
- [ ] ISR (`revalidate`) for semi-dynamic

**Avoid:**
- Client components wrapping entire pages
- `useEffect` for data fetching (use Server Components)
- Large libraries in client components

### 7. Caching Strategy

**Next.js:**
```javascript
// next.config.js
module.exports = {
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          { key: 'X-DNS-Prefetch-Control', value: 'on' },
          { key: 'X-Content-Type-Options', value: 'nosniff' },
        ],
      },
      {
        source: '/:all*(svg|jpg|png|webp|avif|woff|woff2)',
        headers: [
          { key: 'Cache-Control', value: 'public, max-age=31536000, immutable' },
        ],
      },
      {
        source: '/:all*(js|css)',
        headers: [
          { key: 'Cache-Control', value: 'public, max-age=31536000, immutable' },
        ],
      },
    ]
  },
}
```

**Vercel/Netlify/Cloudflare:** Automatic edge caching for static assets.

### 8. CLS Prevention

- [ ] All images have explicit width/height
- [ ] Ads/embeds have reserved space (aspect-ratio boxes)
- [ ] Fonts: `font-display: swap` + fallback metrics
- [ ] No dynamic content injected above existing content
- [ ] Transitions/animations don't cause layout shifts
- [ ] Cookie banners, modals use fixed/absolute positioning

### 9. INP Optimization

- [ ] Minimize main thread work
- [ ] Debounce/throttle event handlers
- [ ] Use `requestIdleCallback` for non-urgent work
- [ ] Web Workers for heavy computation
- [ ] Avoid layout thrashing (read/write cycles)
- [ ] Virtualize long lists (react-window, @tanstack/virtual)

## Optimization Workflow

### Phase 1: Measure & Identify
1. Run Lighthouse on production build
2. Identify LCP element, INP interactions, CLS sources
3. Run bundle analyzer
4. Check network waterfall

### Phase 2: Quick Wins (High Impact, Low Effort)
1. Add `priority` + preload to LCP image
2. Self-host fonts with `next/font`
3. Enable `optimizePackageImports`
4. Fix missing width/height on images
5. Add `font-display: swap` + fallback metrics

### Phase 3: Targeted Fixes (Based on Data)
1. **If LCP high**: Optimize LCP image, reduce server response, preload critical resources
2. **If INP high**: Profile slow interactions, move work off main thread, reduce JS
3. **If CLS high**: Identify shifting elements, reserve space, fix font fallback

### Phase 4: Verify
1. Re-run Lighthouse
2. Run browser-tester (no regressions)
3. Test on real devices (mobile 4G throttle)

## Output Report

Create `.web-studio/reviews/performance-report.md`:

```markdown
# Performance Optimization Report

## Project: [Name]
## Date: [Date]
## Environment: Production build (Vercel/Netlify preview)
## Tool: Lighthouse 11.x / PageSpeed Insights

---

## Baseline (Before)

| Metric | Value | Rating |
|--------|-------|--------|
| LCP | 4.2s | ❌ Poor |
| INP | 380ms | ❌ Poor |
| CLS | 0.18 | ❌ Needs Improvement |
| TTFB | 1.1s | ❌ Needs Improvement |
| FCP | 2.1s | ❌ Needs Improvement |
| TBT | 450ms | ❌ Poor |
| **Performance Score** | **52** | |

**LCP Element**: Hero image (1920×1080 PNG, no priority)
**INP Slow Interactions**: Mobile menu open, contact form submit
**CLS Shifts**: Hero image (no dimensions), font swap (no fallback)

---

## Optimizations Applied

### 1. LCP Image Optimization
- Converted hero to WebP (180KB → 65KB)
- Added `priority`, `fetchPriority="high"`, preload link
- Added explicit width/height
**Result**: LCP 4.2s → 2.1s

### 2. Font Optimization
- Switched to `next/font` (self-hosted Inter + Fraunces)
- Added fallback font metrics (size-adjust, ascent-override)
- Preloaded both fonts
**Result**: CLS 0.18 → 0.03, FCP 2.1s → 1.4s

### 3. Bundle Optimization
- Enabled `optimizePackageImports` for lucide-react, framer-motion
- Dynamic import for Chart.js (admin only)
- Removed unused lodash imports
**Result**: JS bundle 420KB → 280KB, TBT 450ms → 180ms

### 4. Caching Headers
- Added immutable cache for static assets
- Configured Vercel edge caching
**Result**: TTFB 1.1s → 320ms (cached)

### 5. INP Fixes
- Mobile menu: CSS-only animation, no JS layout thrashing
- Form submit: Debounced, optimistic UI
**Result**: INP 380ms → 120ms

---

## After Optimization

| Metric | Value | Rating | Change |
|--------|-------|--------|--------|
| LCP | 2.1s | ✅ Good | -2.1s |
| INP | 120ms | ✅ Good | -260ms |
| CLS | 0.03 | ✅ Good | -0.15 |
| TTFB | 320ms | ✅ Good | -780ms |
| FCP | 1.4s | ✅ Good | -0.7s |
| TBT | 180ms | ✅ Good | -270ms |
| **Performance Score** | **94** | | **+42** |

---

## Remaining Opportunities (Low Priority)

- Service Worker for offline (PWA)
- Speculation Rules API for prefetch
- Further image compression (AVIF)
- Critical CSS inlining (already done by Next.js)

---

## Verdict: PASS
All Core Web Vitals in "Good" range. Ready for deploy.
```

## Integration

Called by `web-studio-supervisor` after `browser-tester`, before `deploy-preparer`.

Inputs:
- Production build (or preview deployment)
- `browser-tester` baseline
- `design/tokens.json` (font choices)

Outputs:
- `.web-studio/reviews/performance-report.md`
- Optimized `build/` directory

## Common Pitfalls

1. **Optimizing dev build** → Must use production build (`npm run build && npm run start`)
2. **Chasing 100 score** → Diminishing returns. Target: all CWV "Good" (score ~90+)
3. **Removing functionality for speed** → Don't. Optimize delivery, not features.
4. **Ignoring mobile** → Test on throttled 4G (Lighthouse does this)
5. **No regression testing** → Run `browser-tester` after every optimization

## Verification Checklist

- [ ] Production build tested (not dev)
- [ ] LCP ≤ 2.5s (Good)
- [ ] INP ≤ 200ms (Good)
- [ ] CLS ≤ 0.1 (Good)
- [ ] TTFB ≤ 800ms
- [ ] Lighthouse Performance Score ≥ 90
- [ ] No regressions in browser-tester
- [ ] Fonts self-hosted with fallback metrics
- [ ] LCP image prioritized + preloaded
- [ ] Bundle optimized (no huge unused deps)
- [ ] Caching headers configured
- [ ] Report written with before/after metrics