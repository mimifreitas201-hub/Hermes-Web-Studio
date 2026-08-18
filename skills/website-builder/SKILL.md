---
name: website-builder
description: Use when implementing a complete multi-page website from design tokens and component specs. Creates production-ready Next.js/React/TypeScript/Tailwind codebases with proper architecture, reusable components, semantic HTML, and working builds.
version: 1.0.0
author: Hermes Web Studio
license: MIT
metadata:
  hermes:
    tags: [implementation, nextjs, react, typescript, tailwind, components, architecture, build]
    related_skills: [website-planner, frontend-designer, template-selector, landing-page-builder, ui-critic, responsive-fixer, browser-tester, deploy-preparer]
---

# Website Builder

The Website Builder transforms design tokens, component specifications, and content into a production-ready codebase. It creates well-architected, maintainable React/Next.js applications with TypeScript and Tailwind CSS.

## When to Use

- After design system and copy are complete
- Building multi-page websites (5+ pages)
- When the user needs a working codebase, not a prototype
- Implementing templates from `template-selector`

## Don't Use For

- Single landing pages (→ `landing-page-builder`)
- Design work (→ `frontend-designer`)
- Quick fixes or patches

## Preferred Stack (Default)

- **Framework**: Next.js 14+ (App Router)
- **Language**: TypeScript (strict: true)
- **Styling**: Tailwind CSS 3.4+
- **Fonts**: `next/font` (self-hosted, variable fonts)
- **Icons**: Lucide React
- **Forms**: React Hook Form + Zod validation
- **Animation**: Framer Motion (minimal, respect `prefers-reduced-motion`)
- **Testing**: Vitest (unit) + Playwright (e2e)
- **Lint/Format**: ESLint (Next.js config) + Prettier
- **Deploy**: Vercel (or Netlify, Cloudflare Pages)

## Architecture Principles

### 1. Component Organization

```
components/
├── ui/                 # Primitives (Button, Input, Card, etc.)
│   ├── Button.tsx
│   ├── Input.tsx
│   ├── Card.tsx
│   ├── Badge.tsx
│   ├── Avatar.tsx
│   ├── Separator.tsx
│   └── index.ts
├── layout/             # Layout components
│   ├── Header.tsx
│   ├── Footer.tsx
│   ├── Container.tsx
│   ├── Section.tsx
│   └── Navigation.tsx
├── sections/           # Page sections (composed from ui + layout)
│   ├── Hero.tsx
│   ├── FeatureGrid.tsx
│   ├── TestimonialCarousel.tsx
│   ├── LogoCloud.tsx
│   ├── ProcessSteps.tsx
│   ├── PricingTable.tsx
│   ├── FAQAccordion.tsx
│   ├── CTASection.tsx
│   └── BlogPreview.tsx
├── forms/              # Form components
│   ├── ContactForm.tsx
│   ├── NewsletterForm.tsx
│   └── SearchForm.tsx
└── providers/          # Context providers
    ├── ThemeProvider.tsx
    └── AnalyticsProvider.tsx
```

### 2. Page Structure (App Router)

```
app/
├── layout.tsx          # Root layout: providers, fonts, global styles
├── page.tsx            # Home page
├── globals.css         # CSS variables + Tailwind directives
├── (pages)/            # Route groups
│   ├── about/
│   │   └── page.tsx
│   ├── services/
│   │   ├── page.tsx
│   │   └── [slug]/
│   │       └── page.tsx
│   ├── case-studies/
│   │   ├── page.tsx
│   │   └── [slug]/
│   │       └── page.tsx
│   ├── blog/
│   │   ├── page.tsx
│   │   └── [slug]/
│   │       └── page.tsx
│   └── contact/
│       └── page.tsx
├── components/         # Page-specific components (co-located)
└── api/                # API routes (forms, webhooks)
    └── contact/
        └── route.ts
```

### 3. Data Layer

```
lib/
├── data/
│   ├── navigation.ts   # Nav structure
│   ├── footer.ts       # Footer links
│   ├── site.ts         # Site metadata (name, description, social)
│   └── content/        # Page content (from copywriter)
│       ├── home.ts
│       ├── about.ts
│       └── ...
├── utils.ts            # cn(), formatters, helpers
├── validations/        # Zod schemas
│   └── contact.ts
└── constants.ts        # Breakpoints, transitions, etc.
```

### 4. Styling System

`globals.css`:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    /* Design tokens from frontend-designer → CSS variables */
    --color-bg: #FAFAFA;
    --color-surface: #FFFFFF;
    --color-text: #0F0F0F;
    --color-text-secondary: #525252;
    --color-text-muted: #A3A3A3;
    --color-border: #E5E5E5;
    --color-border-strong: #D4D4D4;
    --color-accent: #0066CC;
    --color-accent-hover: #0052A3;
    --color-accent-light: #E8F0FE;
    /* ... all tokens ... */
  }

  * {
    @apply border-border;
  }

  body {
    @apply bg-background text-text antialiased;
    font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  }

  :focus-visible {
    @apply outline-none ring-2 ring-accent ring-offset-2 ring-offset-background;
  }
}

@layer components {
  .container {
    @apply mx-auto max-w-[var(--container-max)] px-[var(--container-padding)];
  }

  .section {
    @apply py-16 md:py-24 lg:py-32;
  }

  .section-compact {
    @apply py-10 md:py-16;
  }
}

@layer utilities {
  .text-balance {
    text-wrap: balance;
  }

  .animate-fade-in {
    animation: fadeIn var(--transition-base) ease-out;
  }

  .animate-slide-up {
    animation: slideUp var(--transition-slow) ease-out;
  }
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(1rem); }
  to { opacity: 1; transform: translateY(0); }
}
```

`tailwind.config.ts`:
```typescript
import type { Config } from 'tailwindcss'

const config: Config = {
  darkMode: 'class',
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './lib/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        background: 'var(--color-bg)',
        surface: 'var(--color-surface)',
        text: 'var(--color-text)',
        'text-secondary': 'var(--color-text-secondary)',
        'text-muted': 'var(--color-text-muted)',
        border: 'var(--color-border)',
        'border-strong': 'var(--color-border-strong)',
        accent: 'var(--color-accent)',
        'accent-hover': 'var(--color-accent-hover)',
        'accent-light': 'var(--color-accent-light)',
        success: 'var(--color-success)',
        warning: 'var(--color-warning)',
        error: 'var(--color-error)',
      },
      fontFamily: {
        display: ['var(--font-display)'],
        body: ['var(--font-body)'],
        mono: ['var(--font-mono)'],
      },
      fontSize: {
        'display-xl': ['clamp(3rem, 8vw, 5rem)', { lineHeight: '1.05', letterSpacing: '-0.03em', fontWeight: '700' }],
        'display-lg': ['clamp(2.25rem, 6vw, 3.5rem)', { lineHeight: '1.1', letterSpacing: '-0.02em', fontWeight: '700' }],
        'display-md': ['clamp(1.75rem, 4vw, 2.5rem)', { lineHeight: '1.15', letterSpacing: '-0.01em', fontWeight: '600' }],
        'heading-lg': ['1.5rem', { lineHeight: '1.25', fontWeight: '600' }],
        'heading-md': ['1.25rem', { lineHeight: '1.3', fontWeight: '600' }],
        'heading-sm': ['1.125rem', { lineHeight: '1.35', fontWeight: '600' }],
        'body-lg': ['1.125rem', { lineHeight: '1.65', fontWeight: '400' }],
        'body': ['1rem', { lineHeight: '1.6', fontWeight: '400' }],
        'body-sm': ['0.875rem', { lineHeight: '1.55', fontWeight: '400' }],
        'caption': ['0.75rem', { lineHeight: '1.5', fontWeight: '500', letterSpacing: '0.02em' }],
        'overline': ['0.625rem', { lineHeight: '1.5', fontWeight: '600', letterSpacing: '0.1em', textTransform: 'uppercase' }],
      },
      spacing: {
        '18': '4.5rem',   // 72px
        '22': '5.5rem',   // 88px
        '26': '6.5rem',   // 104px
        '30': '7.5rem',   // 120px
      },
      borderRadius: {
        '4xl': '2rem',
      },
      boxShadow: {
        'sm': 'var(--shadow-sm)',
        'md': 'var(--shadow-md)',
        'lg': 'var(--shadow-lg)',
        'xl': 'var(--shadow-xl)',
      },
      transitionDuration: {
        'fast': '150ms',
        'base': '200ms',
        'slow': '300ms',
      },
      container: {
        center: true,
        padding: 'var(--container-padding)',
        screens: {
          '2xl': 'var(--container-max)',
        },
      },
    },
  },
  plugins: [],
}
export default config
```

## Implementation Process

### 1. Scaffold Project

```bash
npx create-next-app@latest build --typescript --tailwind --eslint --app --src-dir=false --import-alias="@/*" --use-npm
cd build
npm install lucide-react react-hook-form @hookform/resolvers zod framer-motion clsx tailwind-merge
npm install -D @types/node prettier prettier-plugin-tailwindcss vitest @playwright/test @testing-library/react @testing-library/jest-dom jsdom
```

### 2. Create Design Token Files

- `globals.css` (CSS variables from `design/css-variables.css`)
- `tailwind.config.ts` (mapped tokens)
- `lib/constants.ts` (breakpoints, transitions, z-index)

### 3. Build UI Primitives (`components/ui/`)

Each primitive:
- TypeScript interface with strict props
- `cn()` for class merging
- Forward ref for composition
- Variants via CVA or manual class composition
- Accessibility attributes (ARIA, focus management)
- Storybook-ready (optional)

Example `Button.tsx`:
```tsx
'use client'

import { ButtonHTMLAttributes, forwardRef } from 'react'
import { cn } from '@/lib/utils'

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'ghost' | 'outline'
  size?: 'sm' | 'md' | 'lg'
  loading?: boolean
}

export const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant = 'primary', size = 'md', loading, disabled, children, ...props }, ref) => {
    const base = 'inline-flex items-center justify-center font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent focus-visible:ring-offset-2 disabled:opacity-50 disabled:pointer-events-none'
    
    const variants = {
      primary: 'bg-accent text-white hover:bg-accent-hover',
      secondary: 'bg-transparent text-text border border-border-strong hover:bg-surface-elevated',
      ghost: 'bg-transparent text-text hover:bg-accent-light',
      outline: 'border border-border hover:bg-accent-light text-accent',
    }
    
    const sizes = {
      sm: 'h-9 px-3 text-sm gap-1.5',
      md: 'h-11 px-4 text-base gap-2',
      lg: 'h-12 px-6 text-lg gap-2',
    }

    return (
      <button
        ref={ref}
        className={cn(base, variants[variant], sizes[size], className)}
        disabled={disabled || loading}
        {...props}
      >
        {loading && <Spinner className="h-4 w-4" />}
        {children}
      </button>
    )
  }
)

Button.displayName = 'Button'
```

### 4. Build Layout Components (`components/layout/`)

- `Header.tsx`: Logo, navigation, mobile menu, CTA button
- `Footer.tsx`: Link columns, newsletter, social, copyright
- `Container.tsx`: Max-width wrapper
- `Section.tsx`: Section wrapper with padding variants
- `Navigation.tsx`: Nav links, mobile drawer, active state

### 5. Build Section Components (`components/sections/`)

Compose from UI primitives + layout. Each section:
- Receives content as typed props (from `lib/data/content/`)
- Uses design tokens via Tailwind classes
- Responsive by default
- Accessible (headings, landmarks, ARIA)

### 6. Create Page Content Data (`lib/data/content/`)

Transform `content/copy.md` into typed TypeScript objects:
```typescript
// lib/data/content/home.ts
export const homeContent = {
  hero: {
    eyebrow: 'For Marketing Teams',
    headline: 'Launch campaigns in minutes, not weeks',
    subheadline: 'The only platform that combines planning, creation, and analytics in one workflow.',
    primaryCTA: { text: 'Start Free Trial', href: '/signup' },
    secondaryCTA: { text: 'Watch Demo', href: '/demo' },
    trustLine: 'Trusted by 2,000+ teams at companies like...',
    logos: ['stripe', 'vercel', 'linear', 'notion', 'figma'],
  },
  problem: {
    headline: 'Why marketing campaigns get stuck',
    painPoints: [
      { title: 'Disconnected tools', description: 'Planning in Notion, creating in Figma, analyzing in GA — nothing talks to each other.' },
      // ...
    ],
  },
  // ...
} as const
```

### 7. Assemble Pages (`app/(pages)/*/page.tsx`)

```tsx
// app/page.tsx
import { Metadata } from 'next'
import { Hero, ProblemSection, BenefitsSection, SocialProof, FeaturesSection, TestimonialsSection, FinalCTA, Footer } from '@/components/sections'
import { Header } from '@/components/layout'
import { homeContent } from '@/lib/data/content/home'

export const metadata: Metadata = {
  title: homeContent.hero.headline,
  description: homeContent.hero.subheadline,
  openGraph: { title: homeContent.hero.headline, description: homeContent.hero.subheadline },
}

export default function HomePage() {
  return (
    <>
      <Header />
      <main>
        <Hero content={homeContent.hero} />
        <ProblemSection content={homeContent.problem} />
        <BenefitsSection content={homeContent.benefits} />
        <SocialProof content={homeContent.socialProof} />
        <FeaturesSection content={homeContent.features} />
        <TestimonialsSection content={homeContent.testimonials} />
        <FinalCTA content={homeContent.finalCTA} />
      </main>
      <Footer />
    </>
  )
}
```

### 8. Configure Metadata & SEO

Each page exports `metadata` object. Root layout includes:
- Viewport, theme-color
- Font preloads
- Global structured data (Organization/WebSite)
- Sitemap generation (`next-sitemap`)

### 9. Add Forms & Interactivity

- Contact form with React Hook Form + Zod
- Server action for form submission
- Toast notifications (sonner or custom)
- Newsletter signup with API route

### 10. Verify Build

```bash
npm run build    # Must pass with zero errors
npm run lint     # Must pass
npm run typecheck # tsc --noEmit must pass
npm run dev      # Start dev server, verify pages render
```

## Quality Standards

1. **No `any` types** — Strict TypeScript everywhere
2. **No hardcoded values** — All colors, spacing, fonts from design tokens
3. **Component size** — Max 200 lines. Split if larger.
4. **Reusability** — Primitives used by sections, not duplicated
5. **Semantic HTML** — Correct elements, heading hierarchy, landmarks
6. **Accessibility** — Focus visible, ARIA labels, alt text, contrast
7. **Performance** — `next/image` for all images, lazy loading, minimal JS
8. **Responsive** — Mobile-first, tested at all breakpoints

## Integration

Called by `web-studio-supervisor` after `frontend-designer` and `copywriter`.

Inputs:
- `design/tokens.json`, `design/components.md`, `design/css-variables.css`
- `content/copy.md` (per page)
- `template/selected.json` (page structure)
- `planning/components.md` (component inventory)

Outputs: Complete `build/` directory

## Common Pitfalls

1. **Hardcoding design values** → Always use CSS variables / Tailwind config
2. **Massive components** → Split into primitives + composition
3. **Missing TypeScript types** → Define interfaces for all content/data
4. **Skipping build verification** → Run `npm run build` before handing off
5. **Inconsistent naming** — Follow: `PascalCase` components, `camelCase` props, `kebab-case` files
6. **Forgetting `use client`** — Only where needed (interactivity, hooks, browser APIs)

## Verification Checklist

- [ ] Project scaffolds without errors
- [ ] `npm run build` passes (zero errors, zero warnings ideally)
- [ ] `npm run lint` passes
- [ ] `tsc --noEmit` passes
- [ ] All pages render in dev server
- [ ] Design tokens applied (no hardcoded colors/spacing)
- [ ] Component structure matches `components.md` inventory
- [ ] Page structure matches `template/selected.json`
- [ ] Content matches `content/copy.md`
- [ ] Semantic HTML + heading hierarchy correct
- [ ] Focus states visible on all interactive elements
- [ ] Images use `next/image` with proper sizing
- [ ] Forms validate and submit
- [ ] Responsive at 320, 768, 1024, 1440, 1920