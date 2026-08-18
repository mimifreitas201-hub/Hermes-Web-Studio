# Shared Rules — React

Apply when the stack is React (including Next.js).

## Defaults

- Function components only.
- Type props. No `any`.
- Keep components under ~200 lines. Split primitives from sections.
- `'use client'` only when the file needs hooks, events, or browser APIs.
- Lift data fetching to Server Components or route handlers when using App Router.
- Prefer composition over prop-drilling trees of wrappers.

## State

- Local UI state in the component that owns it.
- Shared client state only when two distant trees need it.
- Forms: React Hook Form + Zod when the form has validation. Simple mailto/one-field forms may stay native.

## Accessibility in components

- Use semantic elements before ARIA.
- Every interactive control is a `button` or `a`, not a clickable `div`.
- Forward refs on primitives.
- Visible `:focus-visible` styles on every interactive element.

## Anti-patterns

- Giant `page.tsx` with inline markup for every section.
- Client wrapping the entire app to use a single hook.
- Index barrels that re-export the world and create circular imports.
