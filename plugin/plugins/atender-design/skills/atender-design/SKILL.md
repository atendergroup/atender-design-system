---
name: atender-design
description: Apply Atender's visual brand — colors, Manrope typography, logo usage, layout rhythm — to any deliverable the user asks Claude to make or redesign. Use this skill whenever the user asks to design, style, brand, or polish a PDF, Word doc, slide deck / presentation, HTML page, landing page, email, report, one-pager, template, or any other visual artifact that should "look like Atender," "match our brand," or be made "on-brand." Also trigger when the user says "design a PDF/deck/doc," "make this on-brand," "apply Atender branding," "style this in Atender's look," or simply asks for an Atender-branded version of something. Trigger even when the user only names the format (e.g. "make a pitch deck about X" or "write a PDF proposal") — if the deliverable is for Atender, use this skill. Prefer using it liberally; it is cheap to apply and makes every deliverable instantly recognizable as Atender.
---

# Atender Design

This skill teaches you how to make things look like Atender. Atender is an AI-powered customer operations company — warm, precise, confident — and the brand has a clear visual fingerprint: lime and ink, Manrope type, a wordmark with a smile hidden in the `D`, and generous whitespace.

Your job when this skill triggers is to apply that fingerprint to whatever the user is making — a PDF, a deck, a Word doc, a webpage — without turning the deliverable into a brand showcase. Good branding here is quiet competence: the reader should feel Atender before they notice any logo.

## Default workflow: use the bundled templates

For the three formats people ask for most, this skill ships tested production-ready builders. Reach for these first — they bake every brand rule below into a single function call and you fill in only the content. Going off-template for these formats is how the deliverable ends up with overlapping elements, mis-sized type, or the wrong palette.

- **PDFs** → `scripts/build_pdf.build_one_pager(...)` — one-page intro/proposal with eyebrow, title, subtitle, three value props, CTA. See `references/pdf.md`.
- **Decks (.pptx)** → `scripts/build_pptx.{cover_slide, content_slide, section_divider_slide, big_stat_slide, closing_slide}` — composable slide functions. See `references/pptx.md`.
- **HTML landing pages** → `scripts/build_html.build_landing(...)` — hero + nav + value props + CTA, single-file output. See `references/html.md`.

If the deliverable doesn't fit any of these (a multi-page report, a Word memo, a unique slide layout), drop down to custom code — the format references explain the rules to follow so the result still reads as Atender.

## Before you do anything: load the tokens

Whether you're calling a builder or writing custom code, start by reading:

- `assets/brand-tokens.json` — colors, type scale, weights, logo paths, spacing, rules

Don't paraphrase color names from memory — read the hex values.

## The core fingerprint (memorize this)

If a user glanced at a deliverable for one second, these are the six things that would make them say "that's Atender":

1. **White is the surface, ink carries the words.** Content-heavy pages, slides, documents — they're white (or off-white `#FAFAF7`) with ink (`#171921`) text. This mirrors the brand guide itself.
2. **Ink is the "loud" alternative.** For covers, section dividers, and closing slides you can flip to a full ink surface with off-white/lime text. Use ink sparingly and deliberately — one ink moment per deliverable is usually right.
3. **Lime is the eye-catcher, never the wallpaper.** Lime (`#DEE57C`) has a job: pulling the reader's eye to the next action. It belongs on CTA buttons, the wordmark/emblem when placed on an ink field, and small callouts — but only when there's no CTA on that page for it to compete with. Soaking a page in lime destroys its ability to do its job. Never use lime as a full-page/full-slide background.
4. **Manrope everywhere.** No other typeface. Headings are usually Bold or ExtraBold; body is Regular or Medium. Tight display tracking, airy body line-height.
5. **Generous whitespace and the wordmark placed calmly.** Atender pages feel uncluttered — strong left margins, breathing room around the logo, clearspace = 1/4 of logo height. Accents (coral / pink / peach) appear once per deliverable at most, as seasoning.
6. **Logo color and accent color must differ — with real distance.** Never let the eyebrow, subtitle accent, or a highlighted headline word share the logo's color. On ink the wordmark is lime, so the accent is coral/peach/pink. On white the logo is ink and lime lives only on the CTA. One lime element per surface; the logo and the "pop" color are never the same.

If your output has all six, it will read as Atender. If lime is covering the whole page, it's wrong no matter what else is right.

## Choosing the palette for this deliverable

Default to **white**. Reach for **ink** deliberately, not habitually. **Never** use lime as the dominant surface.

- **White (default)** — white or off-white background, ink text, lime used only for CTA buttons, a highlight pill, or a small callout. Use for every content page: one-pagers, reports, interior slides, docx bodies, article-style HTML.
- **Ink (for loud moments)** — ink background, off-white body text, **off-white wordmark (not lime)**, and if there's a CTA, keep it as a lime pill. The off-white logo is intentional: it leaves the slide's "color budget" available for the single accent element. A lime logo would be a second color competing with the accent. Use ink for: the cover slide of a deck, section dividers, a closing/thank-you slide, a hero band on a landing page. A whole document on ink is heavy — reserve ink for one or two slides/pages, not all of them.

That's it. There is no "lime palette." Lime is always a small lit-up element inside a white or ink surface — a button, a pill, an emblem accent, a highlight word.

### Where lime actually belongs

- CTA buttons (pill, ink text on lime fill on white pages; ink text on lime fill on ink pages too — the pill stays lime regardless).
- The wordmark itself, when the logo sits on an ink or dark photo field (use `wordmark-lime.png`).
- A single small callout box or pull-quote — only when there is no other CTA on that page competing for the reader's eye.
- A highlighted word or underline mark in a headline — a single touch, not a pattern.
- Chart primary series, one at a time.

## Typography rules you should honor

From `brand-tokens.json` (paraphrased here so you don't forget):

- Family: **Manrope** (fallback `Inter, -apple-system, sans-serif`).
- Display / H1: 64px, ExtraBold (800), line-height ~1.1, letter-spacing -0.02em.
- H2: 48px, Bold (700), 1.2.
- Subheader 1: 32px, Semibold (600).
- Subheader 2: 24px, Medium (500).
- Body P1: 18px, Regular (400), line-height 1.5.
- Body P2: 16px, Regular.
- Caption: 13px, Medium, often uppercase with +0.04em tracking when used as eyebrow labels.

Don't invent type sizes between these — it makes the vertical rhythm feel soft. Pick the closest scale step.

## Using the logo

Bundled files (paths relative to this skill directory):

- `assets/logos/wordmark-dark.svg` / `.png` — for light backgrounds (white, lime, pastels).
- `assets/logos/wordmark-lime.svg` / `.png` — for ink / dark-navy backgrounds.
- `assets/logos/wordmark-white.svg` / `.png` — when color printing isn't available or the logo sits on photography.
- `assets/logos/emblem-*.png` — the standalone smile mark. Use as a small accent (favicon, footer, slide corner) — not as a primary lockup.

Each wordmark has a `-hires.png` variant for print/PDF. Prefer the SVG when the output format supports it (HTML), and the hi-res PNG for print (PDF, PPTX, DOCX headers). Never re-color the logo outside the three provided fills. Always give it clearspace = 1/4 its height on every side.

### Logo scale — the one rule that is broken most often

**The wordmark is sized by HEIGHT. Never by width. Ever.**

The wordmark is 7.49:1 — freakishly wide. Sizing it by width, in any form, blows it into a full-page band across the top of the document. This is the single most common branding failure in Atender deliverables, and it does *not* look like a bug while you're writing it: a full-width wordmark is perfectly proportional and un-skewed, so it passes "never stretch." **Oversizing is a separate sin from stretching. This is the rule against it.**

- **Never** put `width` on the wordmark. Not `width: 100%`, not `width: 60%`, not `width: 8in`, not an HTML `width=` attribute. If you are typing `width:` next to the wordmark, that is the bug, right there.
- **Always** `height: <n>px; width: auto;`.
- Height budget: **28–40px** on a document page (0.28–0.55in in PPTX/DOCX). 32px is the safe default; 40px is a cover; there is no case above 48px.
- Belt-and-braces: also set `max-width: 300px` on the wordmark `<img>`. It should never engage — if it does, the height was wrong. (`max-width` is allowed; a plain `width` is not.)
- The wordmark never exceeds **1/3 of the content width**, no matter how good it looks in isolation.

**The flex/grid stretch trap.** A logo `<img>` that is a direct child of a `display:flex` column (or a grid cell) gets stretched to the container's full cross-axis width by the default `align-items: stretch` — and that stretch *overrides your height*, blowing the wordmark into a full-width banner even though you never wrote a `width`. This is a common way the bug sneaks in. Two defenses, use both: pin the item with `align-self: flex-start` (so it isn't stretched), and always keep the `max-width: 300px` belt (so even a stretch can't exceed it). The logo-scale guard catches explicit widths; it can't see a flex stretch, so `max-width` is what mechanically stops this one.

**Want a big brand moment on a cover?** Do not scale up the wordmark. Use `assets/logos/emblem-*.png` (the smile mark, ~1:1) at 64–96px, or keep the wordmark at 40px with a lot of whitespace under it. A hero cover is made by whitespace and type scale, not by a giant logo — a wordmark spanning the page reads as a banner ad, not as Atender.

When you hand-write any HTML (covers, multi-page reports — anything off-template), run it through `scripts/logo_guard.py` before rendering. It fails loudly on a width-sized wordmark: `assert_logo_scale(html)`, or from the shell `python scripts/logo_guard.py file.html`.

## Format-specific guidance

Each output format has its own quirks. Read the matching reference before producing output:

- PDFs → `references/pdf.md` (starts with a tested one-pager template at `templates/pdf-one-pager.html` + builder at `scripts/build_pdf.py` — use it by default)
- Word documents (.docx) → `references/docx.md`
- Presentations (.pptx) → `references/pptx.md`
- HTML / web → `references/html.md`

These references are short and format-specific. Read the one that applies; don't read all four every time.

## Reach for tested templates first

For PDFs specifically, the skill ships a fully tested template and Python builder under `templates/` and `scripts/`. Using them gives a clean layout on the first try — no overlapping elements, no clipped headlines, no content running off the page. Skip the template only if the deliverable is genuinely outside what the template expresses (multi-page reports, spec sheets with charts, etc.). When you do go custom, the format reference explains the rules to follow so the output still looks deliberate.

## Producing output

A good default workflow:

1. Read `assets/brand-tokens.json`.
2. Read the single matching format reference from `references/`.
3. Pick the hero palette (Lime on Ink / Ink on Lime / Ink on White).
4. Produce the deliverable with the correct fonts, colors, spacing, and logo placement.
5. Before handing it off, self-check against the six-point fingerprint above. If two or more points are missing, revise.

If the user gave you content but no brief about the surface choice, pick the one that best fits the content's temperature — a product launch is Lime on Ink, a friendly internal memo is Ink on Lime, a formal report is Ink on White.

## When the renderer might be offline

Manrope normally loads from Google Fonts. But some runtimes — sandboxed environments, air-gapped CI, WeasyPrint without network egress — can't reach `fonts.googleapis.com`. If Manrope isn't reachable, the deliverable will silently fall back to a system default (often DejaVu or Helvetica) and instantly stop looking like Atender.

This skill ships a bundled offline fallback to keep that from happening:

- `assets/fonts/Poppins-Light.ttf`
- `assets/fonts/Poppins-Regular.ttf`
- `assets/fonts/Poppins-Medium.ttf`
- `assets/fonts/Poppins-Bold.ttf`

Poppins is visually close to Manrope (both geometric humanist sans-serifs) and is the best near-match that we can legally redistribute bundled with the skill. When producing PDFs or any other format that renders fonts at build time, register both font families in the document so the renderer uses Manrope when it has it and Poppins when it doesn't. The format references explain exactly how.

Also embed raster assets (the logo PNG) rather than referencing SVGs by URL — rendering engines vary in their SVG support and a base64-embedded or absolute-path PNG is the most reliable path.

## Things to avoid

- Don't default to Times New Roman, Calibri, or Arial. If Manrope isn't available in the renderer (rare — it's on Google Fonts), use Inter as the fallback, not the software default.
- Don't treat every page like the cover. Covers are loud; interior pages are quiet.
- Don't rainbow the accent colors. Pick one accent per deliverable and stick with it.
- Don't center everything — Atender layouts are mostly left-aligned with strong left margins. Center only display titles on covers.
- Don't add drop shadows, glows, gradients, or 3D effects to the logo or headings. The brand is flat and confident.
- Don't decorate empty space. Whitespace is the design.

## When in doubt

Lean editorial. Think "a well-designed magazine spread," not "a tech startup landing page circa 2014." Large type, tight crops, lots of air, one clear focal point per page. That instinct will get you 80% of the way there.
