# Shared Rules — Tailwind CSS

- Map design tokens to CSS variables, then to Tailwind theme keys. Do not hardcode hex in components after tokens exist.
- Mobile-first utilities. Base = small screen.
- Prefer `clamp()` / token type scale over a forest of `sm:` `md:` `lg:` font sizes.
- Use `gap` and stack utilities instead of magic margin on every child.
- `cn()` (clsx + tailwind-merge) for conditional classes.
- Respect `prefers-reduced-motion`.

## Do not

- Use `@apply` for one-off component skins.
- Invent a new spacing value that is not on the token scale.
- Center every section by default.
