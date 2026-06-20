Atender's action button — a lime pill for the single primary action, plus quiet secondary (text link) and ghost (hairline) variants. Use exactly one primary button per surface.

```jsx
<Button variant="primary" size="md">Book a demo</Button>
<Button variant="secondary" iconRight={<ArrowRight size={16} />}>See how it works</Button>
<Button variant="ghost">Sign in</Button>
```

Variants: `primary` (lime fill, ink text), `secondary` (borderless text link, often with a trailing arrow), `ghost` (hairline outline).
Sizes: `sm` / `md` / `lg`. On ink surfaces pass `tone="onInk"` so secondary/ghost text stays legible. Pass `href` to render an anchor. Never put two primary buttons on one surface.
