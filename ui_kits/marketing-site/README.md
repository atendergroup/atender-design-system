# Marketing site — UI kit

A faithful recreation of the **Atender landing page**, the one real product surface in the source materials (the brand skill's `html-landing.html` template + builder). It composes the design-system primitives rather than re-implementing them.

## Files
- `index.html` — the interactive landing page (mount point + app).
- `Sections.jsx` — `Nav`, `Hero`, `ValueProps`, `CTABand`, `Footer`.

## Surface & rules followed
- **White palette, coral accent.** Ink appears once, as the loud CTA band before the footer — the brand's "one ink moment."
- **Lime** is reserved for the primary CTA pill only.
- **One accent** (coral) — the eyebrow + the highlighted headline word.
- Left-aligned, generous whitespace, hairline rules between sections.
- Logo via the `Logo` component (`basePath="../../"`); nav is quiet, content is the hero.

## Notes
- The hero visual is an intentionally quiet, on-brand placeholder (emblem + a "queue: all caught up" status) — **no product app screen was provided**, so it is a light brand illustration, not a fabricated UI.
- Interactions are cosmetic (nav hover, email field, demo button → "Thanks").
