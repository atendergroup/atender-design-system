---
name: atender-design
description: Use this skill to generate well-branded interfaces and assets for Atender, either for production or throwaway prototypes/mocks/etc. Contains essential design guidelines, colors, type, fonts, assets, and UI kit components for prototyping.
user-invocable: true
---

Read the `readme.md` file within this skill, and explore the other available files.

If creating visual artifacts (slides, mocks, throwaway prototypes, etc), copy assets out and create static HTML files for the user to view. If working on production code, you can copy assets and read the rules here to become an expert in designing with this brand.

If the user invokes this skill without any other guidance, ask them what they want to build or design, ask some questions, and act as an expert designer who outputs HTML artifacts _or_ production code, depending on the need.

## What's here

- `readme.md` — the full design guide: company context, content/voice fundamentals, visual foundations, iconography, and an index of everything.
- `styles.css` — the global entry point. Link this one file; it `@import`s all tokens and fonts.
- `tokens/` — `colors.css`, `typography.css`, `spacing.css`, `fonts.css` (CSS custom properties + `@font-face`).
- `assets/logos/` — wordmark + `:D` emblem in dark / lime / white (SVG, PNG, hi-res PNG).
- `assets/fonts/` — Poppins .ttf (the bundled offline fallback for Manrope).
- `assets/motion/` — the `:D` blink sting (`smiley-blink-outro.mp4`).
- `components/` — React UI primitives (Button, Tag, Card, Eyebrow, ValueProp, Input, Logo).
- `ui_kits/marketing-site/` — recreation of the Atender landing page.
- `guidelines/` — foundation specimen cards (colors, type, spacing, brand).
- `slides/` — sample deck slide types (cover, content, divider, big-stat, closing).

## The five-point fingerprint (memorize)

1. **White is the surface, ink carries the words.** Default to white/off-white with ink text.
2. **Ink is the loud alternative** — one ink moment per deliverable (cover, divider, closing, hero band).
3. **Lime is the eye-catcher, never the wallpaper** — CTAs, the `:D` emblem on ink, small highlights. Never a full background. (The wordmark goes *white* on ink, not lime — too low-contrast.)
4. **Manrope everywhere** (Poppins/Inter fallback). Headings Bold/ExtraBold, tight tracking; body Regular, airy.
5. **Generous whitespace, calm logo placement.** Left-aligned, one accent at a time.

If lime is covering a whole page, it's wrong no matter what else is right.
