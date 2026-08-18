---
name: browser-tester
description: Use when testing a website in a real browser. Navigates pages, tests links, buttons, forms, checks console for errors, analyzes visual rendering, tests multiple viewports. Never assumes code works without browser verification.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [browser-testing, e2e-testing, playwright, visual-testing, quality-assurance]
    related_skills: [website-builder, responsive-fixer, accessibility-auditor, seo-auditor, performance-optimizer, ui-critic]
---

# Browser Tester

The Browser Tester runs real browser tests against a built website. It navigates, clicks, types, submits, and verifies—catching issues that static analysis misses. It is the final reality check before deploy.

## When to Use

- After `seo-auditor` passes (clean, accessible, SEO-ready codebase)
- Before `performance-optimizer` (baseline metrics)
- After any fix iteration (regression testing)
- When the user asks "does it actually work?"
- As a mandatory gate in the supervisor pipeline

## Don't Use For

- Unit testing (→ Vitest in `website-builder`)
- Visual design review (→ `ui-critic`)
- Accessibility audit (→ `accessibility-auditor`)
- Performance optimization (→ `performance-optimizer`)

## Test Strategy

### 1. Setup & Configuration

```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test'

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
    { name: 'Mobile Chrome', use: { ...devices['Pixel 5'] } },
    { name: 'Mobile Safari', use: { ...devices['iPhone 12'] } },
    { name: 'Tablet', use: { ...devices['iPad Pro'] } },
  ],
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
    timeout: 120000,
  },
})
```

### 2. Test Categories

#### A. Navigation & Routing
```typescript
// tests/e2e/navigation.spec.ts
test.describe('Navigation', () => {
  test('Homepage loads without errors', async ({ page }) => {
    const errors: string[] = []
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text())
    })
    page.on('pageerror', err => errors.push(err.message))
    
    await page.goto('/')
    await expect(page).toHaveTitle(/expected title/)
    expect(errors).toHaveLength(0)
  })

  test('All main nav links work', async ({ page }) => {
    await page.goto('/')
    const navLinks = page.locator('nav a[href^="/"]')
    const count = await navLinks.count()
    
    for (let i = 0; i < count; i++) {
      const link = navLinks.nth(i)
      const href = await link.getAttribute('href')
      await link.click()
      await expect(page).toHaveURL(new RegExp(href!))
      // Check no console errors on each page
    }
  })

  test('404 page shows for unknown routes', async ({ page }) => {
    await page.goto('/this-page-does-not-exist-12345')
    await expect(page.locator('h1')).toContainText(/not found|404/i)
  })
})
```

#### B. Interactive Elements
```typescript
// tests/e2e/interactions.spec.ts
test.describe('Interactions', () => {
  test('Mobile menu opens and closes', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 667 })
    await page.goto('/')
    
    const menuBtn = page.locator('[aria-label="Menu"]')
    await expect(menuBtn).toBeVisible()
    await menuBtn.click()
    
    const drawer = page.locator('[role="dialog"]')
    await expect(drawer).toBeVisible()
    
    // Click a link - should close
    await drawer.locator('a[href="/about"]').click()
    await expect(drawer).toBeHidden()
  })

  test('Contact form validates and submits', async ({ page }) => {
    await page.goto('/contact')
    
    // Try submit empty - should show errors
    await page.click('button[type="submit"]')
    await expect(page.locator('[role="alert"]')).toBeVisible()
    
    // Fill valid data
    await page.fill('#name', 'John Doe')
    await page.fill('#email', 'john@example.com')
    await page.fill('#message', 'Test message')
    await page.click('button[type="submit"]')
    
    // Should show success
    await expect(page.locator('[role="status"]')).toContainText(/sent|success|thank you/i)
  })

  test('Newsletter signup works', async ({ page }) => {
    await page.goto('/')
    await page.fill('input[type="email"]', 'test@example.com')
    await page.click('button:has-text("Subscribe")')
    await expect(page.locator('[role="status"]')).toContainText(/subscribed|thanks/i)
  })

  test('CTA buttons navigate correctly', async ({ page }) => {
    await page.goto('/')
    const ctas = page.locator('a[href^="/"], button:has-text("Get Started")')
    // Verify each CTA goes to expected destination
  })
})
```

#### C. Visual & Layout
```typescript
// tests/e2e/visual.spec.ts
test.describe('Visual Regression', () => {
  test('Homepage renders correctly at all breakpoints', async ({ page }) => {
    const viewports = [
      { width: 320, height: 568 },   // Mobile S
      { width: 375, height: 667 },   // Mobile M
      { width: 768, height: 1024 },  // Tablet
      { width: 1024, height: 768 },  // Tablet L
      { width: 1440, height: 900 },  // Desktop
      { width: 1920, height: 1080 }, // Large
    ]
    
    for (const vp of viewports) {
      await page.setViewportSize(vp)
      await page.goto('/')
      await page.waitForLoadState('networkidle')
      
      // No horizontal scroll
      const bodyWidth = await page.evaluate(() => document.body.scrollWidth)
      expect(bodyWidth).toBeLessThanOrEqual(vp.width)
      
      // Screenshot for visual comparison
      await page.screenshot({ 
        path: `test-results/homepage-${vp.width}px.png`,
        fullPage: true 
      })
    }
  })

  test('Hero section visible above fold', async ({ page }) => {
    await page.goto('/')
    const hero = page.locator('section:first-of-type, [data-section="hero"]')
    await expect(hero).toBeInViewport()
  })
})
```

#### D. Console & Error Monitoring
```typescript
// tests/e2e/console.spec.ts
test.describe('Console Errors', () => {
  test('No JavaScript errors on any page', async ({ page }) => {
    const errors: string[] = []
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text())
    })
    page.on('pageerror', err => errors.push(err.message))
    
    const pages = ['/', '/about', '/services', '/contact', '/blog']
    
    for (const path of pages) {
      errors.length = 0
      await page.goto(path)
      await page.waitForLoadState('networkidle')
      expect(errors).toHaveLength(0)
    }
  })

  test('No failed network requests (4xx, 5xx)', async ({ page }) => {
    const failed: string[] = []
    page.on('response', resp => {
      if (resp.status() >= 400) failed.push(`${resp.status()} ${resp.url()}`)
    })
    
    await page.goto('/')
    await page.waitForLoadState('networkidle')
    expect(failed).toHaveLength(0)
  })
})
```

#### E. Accessibility (Automated)
```typescript
// tests/e2e/accessibility.spec.ts
import { injectAxe, checkA11y } from '@axe-core/playwright'

test.describe('Accessibility', () => {
  test('Homepage passes axe-core', async ({ page }) => {
    await page.goto('/')
    await injectAxe(page)
    await checkA11y(page, undefined, {
      detailedReport: true,
      includedImpacts: ['critical', 'serious', 'moderate', 'minor']
    })
  })
})
```

### 3. Test Data & Fixtures

```typescript
// tests/fixtures/test-data.ts
export const testUsers = {
  valid: { name: 'Test User', email: 'test@example.com', message: 'Hello' },
  invalidEmail: { name: 'Test', email: 'not-email', message: 'Hello' },
  empty: { name: '', email: '', message: '' },
}

export const testPages = [
  { path: '/', name: 'Home' },
  { path: '/about', name: 'About' },
  { path: '/services', name: 'Services' },
  { path: '/contact', name: 'Contact' },
  { path: '/blog', name: 'Blog' },
]
```

### 4. Running Tests

```bash
# Development (headed, watch)
npx playwright test --headed

# CI (headless, all browsers)
npx playwright test

# Specific test
npx playwright test tests/e2e/navigation.spec.ts

# Generate report
npx playwright show-report

# Update snapshots (visual regression)
npx playwright test --update-snapshots
```

### 5. Visual Regression (Optional)

For pixel-perfect verification:
```bash
npm install -D @playwright/test pixelmatch
```
Compare screenshots against approved baselines.

## Output Report

Create `.web-studio/reviews/browser-test-report.md`:

```markdown
# Browser Test Report

## Project: [Name]
## Date: [Date]
## Base URL: http://localhost:3000
## Browsers: Chromium, Firefox, WebKit, Mobile Chrome, Mobile Safari, Tablet
## Commit: [SHA]

---

## Summary

| Category | Tests | Passed | Failed | Skipped |
|----------|-------|--------|--------|---------|
| Navigation | 12 | 12 | 0 | 0 |
| Interactions | 18 | 17 | 1 | 0 |
| Visual | 24 | 24 | 0 | 0 |
| Console | 6 | 5 | 1 | 0 |
| Accessibility | 6 | 6 | 0 | 0 |
| **Total** | **66** | **64** | **2** | **0** |

---

## Failures

### 1. Contact form success message not appearing
**Test**: `Interactions > Contact form validates and submits`
**Browser**: All
**Error**: Expected text "sent" not found in `[role="status"]`
**Actual**: Form submits but toast uses `role="alert"` not `role="status"`
**Fix**: Update toast to use `role="status"` for success, or update test selector

### 2. Console error on /blog page
**Test**: `Console > No JavaScript errors on any page`
**Browser**: Chromium
**Error**: `Failed to load resource: the server responded with a status of 404 ()` for `/api/blog/posts`
**Cause**: API route not implemented in dev
**Fix**: Implement `/api/blog/posts` or mock in dev

---

## Visual Verification

Screenshots captured at 6 viewports for 4 pages:
- Homepage: ✅ All breakpoints
- Services: ✅ All breakpoints
- Contact: ✅ All breakpoints
- Blog: ⚠️ Tablet layout shift (see responsive-fixer)

---

## Verdict: CONDITIONAL PASS
Fix 2 failures before performance-optimizer phase.
```

## Integration

Called by `web-studio-supervisor` multiple times:
1. After `seo-auditor` (baseline)
2. After `performance-optimizer` (regression)
3. Final verification before `deploy-preparer`

Inputs:
- Build directory (dev server running)
- `design/tokens.json` (breakpoints for viewport testing)
- `template/selected.json` (page list for navigation tests)

Outputs:
- `.web-studio/reviews/browser-test-report.md`
- Playwright HTML report (`test-results/`)
- Screenshots for visual comparison
- Fixes passed to `website-builder`

## Common Pitfalls

1. **Testing only happy paths** → Test validation, errors, empty states
2. **No console monitoring** → Silent JS errors break UX
3. **Single browser only** → Safari/WebKit renders differently
4. **No mobile testing** → Touch, viewport, virtual keyboard issues
5. **Flaky tests** → Use `waitForLoadState`, avoid fixed waits
6. **Not testing production build** → Dev ≠ prod (minification, env vars)

## Verification Checklist

- [ ] Dev server runs and accessible
- [ ] All navigation links work (no 404s)
- [ ] All forms validate and submit
- [ ] Mobile menu works (open, close, focus trap)
- [ ] No console errors on any page
- [ ] No failed network requests
- [ ] Visual rendering correct at 6+ viewports
- [ ] axe-core automated a11y passes
- [ ] Screenshots captured for all key pages
- [ ] Report written with specific failures
- [ ] Verdict clear: PASS / CONDITIONAL PASS / FAIL