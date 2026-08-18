# Shared Rules — Next.js

Apply when the project uses Next.js.

## Defaults

- App Router unless `.web-studio/decisions.md` records Pages Router.
- TypeScript strict.
- `next/font` for all fonts (self-hosted, `display: swap`).
- `next/image` for all raster images. Set `width`, `height`, and `sizes`.
- Metadata via `generateMetadata` or the `metadata` export. No leftover default title.
- Static where possible. Server Components by default.

## Files

```
app/layout.tsx
app/page.tsx
app/globals.css
app/(pages)/...
components/ui/
components/layout/
components/sections/
lib/data/
lib/utils.ts
```

## Do not

- Ship the default `create-next-app` placeholder page.
- Put secrets in `NEXT_PUBLIC_*`.
- Fetch in `useEffect` when a Server Component can do it.
- Ignore `npm run build` failures.

## Verification

`npm run build`, `npx tsc --noEmit`, and `npm run lint` must run before claiming the implementation is complete. They prove **code quality only**.
