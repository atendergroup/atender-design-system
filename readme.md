# Atender Design System

Atender is an **AI-powered customer operations company** — it runs the customer front line (support queues, replies, follow-through across every channel) so human teams can focus on the work only humans can do. The brand voice is **warm, precise, confident**: "the friend who happens to run an operations team."

The brand has a clear visual fingerprint: **lime and ink**, **Manrope** type, a wordmark with a **smile hidden in the `D`** (`:D`), and **generous whitespace**. Good Atender branding is quiet competence — the reader should *feel* Atender before they notice any logo.

This project is the machine-readable design system: tokens, fonts, logos, reusable components, and recreations of the real surfaces (the marketing site and the slide system).

## Sources

Everything here is derived from the materials the user provided. Keep these noted in case a future editor has access:

- **`atender-design.skill`** — a complete, pre-existing Atender brand skill (an Agent Skill zip). It shipped: `brand-tokens.json` (the canonical token source), format references (`pdf.md`, `docx.md`, `pptx.md`, `html.md`), tested builders (`build_pdf.py`, `build_pptx.py`, `build_html.py`), templates (`pdf-one-pager.html`, `html-landing.html`), the **Poppins** offline-fallback fonts, and the **logo set** (wordmark + emblem, in dark/lime/white). All of it was extracted into this project — fonts → `assets/fonts/`, logos → `assets/logos/`. The token values, palette rules, type scale, and voice in this system come straight from that skill.
- **`Atender Colors.txt` / `Atender.txt`** — the core palette (main `#DEE57C`, secondary `#171921`, supporting `#E9623D`, `#E997AF`, `#F2986C`).
- **`Brand Guide.pdf`** — the brand guide (not parsed in full; the skill's `brand-tokens.json` is the authoritative token source and supersedes it).
- **Logo files** (`Logo 1–4.svg`, `Asset 8–11`) — wordmark lockups in ink / lime / black / white. These duplicate the logo set already extracted from the skill, so the cleaner `assets/logos/` set is used.
- **`Smiley blink outro.mp4`** — a brand motion sting (the `:D` emblem blinking). Copied to `assets/motion/smiley-blink-outro.mp4`.

> **No product app or website codebase, and no Figma file, were provided.** The only real product surface in the materials is the **marketing landing page** (the skill's `html-landing.html` template, with a tested builder). The UI kit recreates that surface faithfully — it is not invented. A slide system was also provided (the `.pptx` builder spec); sample slides recreate it.

---

## Content fundamentals

How Atender writes.

- **Voice:** warm, precise, human — never corporate puffery. Plainspoken and confident. "We're the friend who happens to run an operations team."
- **Person:** "**we**" for Atender, "**you / your team**" for the reader. ("*We* run the front line so *your team* can focus…")
- **Casing:** Sentence case for headlines and UI. UPPERCASE only for small eyebrow/caption labels (with `+0.08em` tracking). Never Title Case headlines, never all-caps body.
- **Sentence shape:** short, declarative, often a rhythm of three. ("Faster resolutions. Happier customers. Lower cost to serve.") Headlines frequently break across two lines with a deliberate line break.
- **Punctuation:** the em-dash and the period do the work. Lowercase email/URL in CTAs (`hello@atender.ai · atender.ai/demo`).
- **Emoji:** **not** used in formal deliverables. The only "emoji" is structural — the `:D` smile baked into the logo, used sparingly so it keeps landing.
- **Numbers/stats:** stated plainly, one punchline at a time ("3x faster resolutions", "from 14 hours to under 5"). Never a wall of stats.

Representative copy:
> *"Customer operations, quietly handled."*
> *"Support that feels human."*
> *"We run the front line so your team can focus on the work only humans can do."*
> *"Automate the repetitive 80%, keep the judgment calls human."*

---

## Visual foundations

- **Surfaces.** White (`#FFFFFF`) or off-white (`#FAFAF7`) is the **default** surface for all content. **Ink** (`#171921`) is the **loud** surface — covers, section dividers, closing moments, hero bands. Use ink deliberately: roughly **one ink moment per deliverable**. **Never** use lime (or any accent) as a full-bleed background.
- **Lime is the eye-catcher, never the wallpaper.** Lime (`#DEE57C`) has exactly one job: pull the eye to the next action. It lives on CTA buttons, the **emblem** (the `:D`) on an ink field, and small highlight pills/callouts — and only when nothing else on that surface is competing for attention.
- **The one-accent rule.** Every surface has **one** colored element — the eyebrow, a highlighted word, the CTA pill, or one chart series. Supporting accents (coral `#E9623D`, peach `#F2986C`, pink `#E997AF`) appear at most once per deliverable, as seasoning. Never two accents at equal weight; never rainbow.
- **Type.** Manrope only. Headings Bold (700) / ExtraBold (800) with tight tracking (`-0.02em`); body Regular (400) / Medium (500) with airy line-height (1.5). Scale: 64 / 48 / 32 / 24 / 18 / 16 / 13 px — pick the closest step, don't interpolate.
- **Layout.** Mostly **left-aligned** with strong left margins and generous whitespace. Center only display titles on covers. Whitespace *is* the decoration — don't fill empty space.
- **Backgrounds.** Flat solid color. No gradients, no textures, no repeating patterns, no stock photography (especially not headsets / call-centers). When a visual is needed, lean editorial — big typography as the visual, or an abstract quiet slot (`--surface-soft` fill, `--radius-xl`).
- **Borders & rules.** Hairlines, not boxes. 1px rules in `--border-hairline` (`#E4E5E8`) on white, `#2E303A` on ink. Value props use a 2px top rule in the accent color rather than a card fill.
- **Cards.** Quiet: white fill, `--radius-l` (16px), soft shadow (`--shadow-card`) or a hairline border — never both heavy. No colored left-border accents, no glows.
- **Corner radii.** 4 / 8 / 16 / 20 px, plus full pill (999px) for buttons, tags, and callouts.
- **Shadows.** Soft and rare (`--shadow-card`, `--shadow-raised`). Never on the logo or headings — the brand is flat and confident. No inner shadows, no glows.
- **Motion.** Restrained. Short fades and a 1px lift on hover (`translateY(-1px)`), `--ease-standard`, ~120–200ms. **No bounce, no spring.** The one expressive motion asset is the `:D` blink sting (`assets/motion/`).
- **Hover / press.** Hover = a subtle lift or opacity rise (muted text → full). Press = no shrink gimmicks; keep it calm. Nav links sit at ~0.75 opacity and rise to 1 on hover.
- **Transparency & blur.** Used minimally — muted text is solid tint tokens (`--ink-500` / `--ink-300`), not opacity, so it stays crisp. No frosted-glass / backdrop-blur as a default motif.
- **Imagery vibe.** When photography is unavoidable, warm and editorial with a tint overlay on dark; but the brand strongly prefers typographic and abstract visuals over photos.

---

## Iconography

- **No bundled icon font and no proprietary icon set were provided** in the source materials. Atender's deliverables (PDF / deck / docx / landing builders) are **icon-light by design** — they lean on type, numbers, hairline rules, and whitespace rather than decorative icons. Eyebrow labels, numbered value props (`01 / 02 / 03`), and the em-dash carry structure where another brand would reach for icons.
- **The one true mark is the emblem** — the `:D` smile inside the `D` (`assets/logos/emblem-*.png`). It is the soul of the brand and is used sparingly (favicon, footer, slide corner accent), never as a primary lockup and never recolored outside ink / lime / white. The **wordmark** goes ink on light surfaces and **white on any dark/photo surface** (not lime — lime is too low-contrast on dark).
- **Wordmark scale — size by HEIGHT, never width.** The wordmark is ~7.5:1 (extremely wide). Any width-based sizing (`width:100%`, a percentage, an absolute width, or an implicit flex/grid stretch) blows it into a full-page banner — and because it stays proportional, it passes "never stretch" while still being wrong. Always `height: <n>px; width: auto;` (28–40px on a page/slide; 40px is a cover; never above 48px), plus `max-width: 300px` as a safety belt. **Watch the flex trap:** a wordmark `<img>` that is a direct child of a `display:flex` column gets stretched to full width by the default `align-items: stretch`, overriding your height — pin it with `align-self: flex-start`. For a big brand moment on a cover, use the **emblem** at 64–96px, never an enlarged wordmark.
- **Emoji / Unicode as icons:** avoided in formal work. The `:D` is the only sanctioned "emoji," and only as the logo.
- **When UI genuinely needs icons** (the marketing site nav, form affordances), substitute **[Lucide](https://lucide.dev)** — a thin, rounded, 2px-stroke open-source set whose geometry matches Atender's logo strokes (the wordmark is built from rounded 2px-feel strokes). Loaded from CDN in the components/UI kit. **⚠️ Substitution flag:** Lucide is a stand-in, not Atender's own set — if Atender has a real icon library, drop it into `assets/icons/` and update the components.
- Never hand-draw bespoke SVG icons or use emoji as icons in Atender deliverables.

---

## Index / manifest

Root files:
- **`styles.css`** — global entry point (imports only). Link this one file.
- **`tokens/`** — `fonts.css` (Manrope + bundled Poppins), `colors.css`, `typography.css`, `spacing.css`.
- **`assets/`** — `logos/` (wordmark + emblem, dark/lime/white, SVG + PNG + hi-res), `fonts/` (Poppins .ttf), `motion/` (`:D` blink sting).
- **`SKILL.md`** — Agent-Skill-compatible entry so this system can be used directly in Claude Code.

Foundation cards (Design System tab): color swatches, type specimens, spacing/radius/shadow tokens, logo + emblem usage — under groups **Colors**, **Type**, **Spacing**, **Brand**.

Components (`components/`): see each directory's card. Core primitives — Button, Tag/Badge, Card, Input, Eyebrow, ValueProp, Pill/CTA, Logo.

UI kits (`ui_kits/`):
- **`marketing-site/`** — recreation of the Atender landing page (nav, hero, value-prop strip, footer; white + ink palettes), built from the provided `html-landing.html` template.

Slides (`slides/`): sample deck slides recreating the provided `.pptx` system — Cover, Content, Section Divider, Big Stat, Closing.
