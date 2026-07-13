# PDF — Atender styling

Use this when producing a PDF deliverable: one-pager, proposal, report, case study, data sheet.

## Start here — the one-pager template

For the most common case (a one-page PDF introducing Atender or a product, with a headline, three value props, and a CTA) the skill ships a tested, production-ready template and a Python builder. **Use it by default.** Writing layout CSS from scratch leads to elements stacking on top of each other, content clipping off the page, and a result that looks like the agent assembled it with a shovel — don't do it.

```python
import sys
sys.path.insert(0, "/path/to/atender-design")  # the skill directory
from scripts.build_pdf import build_one_pager

build_one_pager(
    output_path="atender-intro.pdf",
    eyebrow="Introducing Atender",
    title="Customer operations,\nquietly handled.",
    subtitle_lead="Atender is an ",
    subtitle_accent="AI-powered customer operations company",
    subtitle_tail=" — we run the front line so your team can focus on the work only humans can do.",
    value_props=[
        ("Faster resolutions",  "Customers get accurate answers in seconds, not hours — across every channel, around the clock."),
        ("Happier customers",   "A warmer tone, steadier follow-through, and fewer repeat contacts. CSAT climbs where it counts."),
        ("Lower cost to serve", "Automate the repetitive 80%, keep judgment calls human, and watch cost per contact fall."),
    ],
    cta_lead="See Atender on your own traffic.",
    cta_support="Book a 20-minute walkthrough with our team.",
    cta_pill="hello@atender.ai · atender.ai/demo",
    footer_right="2026",
    palette="white",   # "white" (default, editorial) | "ink" (loud, launch-y)
)
```

That call produces a one-page PDF that:

- Lays out via CSS Grid with an explicit cell for every block — headline can't overlap the value props, logo can't crash into the eyebrow, CTA can't overrun the footer.
- Embeds the Atender wordmark as a base64 PNG (no file-URI or SVG issues).
- Loads Manrope from Google Fonts when available and the bundled Poppins fallback when not, so the type stays on-brand regardless of network state.
- Self-checks that it's exactly one page before returning. Raises `RuntimeError` with a clear message if content overflows — in that case, shorten the subtitle or the longest value-prop body and retry.

### Picking a palette

- `palette="white"` — **the default.** White background, ink typography, lime on the CTA pill as the single eye-catcher. Use for nearly every one-pager: intros, overviews, briefs, prospect handouts. This is the brand guide's own content-page look.
- `palette="ink"` — ink background, off-white body text, lime wordmark, lime CTA pill. Use deliberately for launch-y, product-forward, "loud" moments — a product announcement, a hero one-pager, or the cover of a longer report. A whole multi-page report on ink is heavy; reserve ink for the cover and return to white on interior pages.

There is no `"lime"` palette. Lime is the brand's attention-puller — reserved for CTA buttons, the wordmark (when on ink), and small callouts. Soaking a page in lime destroys its power to pull attention toward the next action. If you feel like a page needs "more Atender," the answer is usually a crisper CTA pill or a small lime highlight — not a lime background.

Don't mix palettes within a single deliverable.

### Copy length rules (so it stays on one page)

- `title`: up to ~70 characters total. Use `\n` to force a line break between two lines; the template handles two-line titles at 52px.
- `subtitle` combined (lead + accent + tail): up to ~220 characters.
- Each `value_props` body: up to ~140 characters. Shorter is better — if any body reads long, tighten before adjusting font sizes.
- `cta_lead`: one short sentence.
- `cta_support`: one short sentence.
- `cta_pill`: fits on one line in the pill (~35 characters).

If `build_one_pager` raises `RuntimeError` with "PDF rendered with 2 pages", the copy is too long. Shorten, don't reduce font sizes.

## When the template isn't enough

If the deliverable is genuinely different — a multi-page report, a case study with a data chart, a product data sheet with a spec table — you'll need to build custom HTML. In that case follow these rules:

### Layout

- Use CSS Grid or Flexbox with explicit cells. **Never use `position: absolute`** to place decorative elements (chat mockups, badges, stats) on top of text. Absolute positioning is how two elements end up in the same pixel.
- Give every top-level section a row in a grid. Give every row a defined height (`auto` or a fixed value) so the layout is deterministic.
- Keep `@page { margin: 0 }` and pad from the inside with a wrapper div — lets you put a full-bleed lime or ink band on the first page without fighting WeasyPrint's page margins.
- Test one page first. Add more pages only after the first one is solid.

### Font stack (copy this exactly)

```css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap');

@font-face {
  font-family: 'Atender Sans';
  src: url('file:///ABSOLUTE/PATH/TO/atender-design/assets/fonts/Poppins-Regular.ttf');
  font-weight: 400;
}
@font-face {
  font-family: 'Atender Sans';
  src: url('file:///ABSOLUTE/PATH/TO/atender-design/assets/fonts/Poppins-Medium.ttf');
  font-weight: 500;
}
@font-face {
  font-family: 'Atender Sans';
  src: url('file:///ABSOLUTE/PATH/TO/atender-design/assets/fonts/Poppins-Bold.ttf');
  font-weight: 700;
}

body {
  font-family: 'Manrope', 'Atender Sans', Inter, -apple-system, sans-serif;
  color: #171921;
}
```

### Logo

Base64-embed the PNG. Use this helper or inline equivalent:

```python
import base64
from pathlib import Path

def logo_data_uri(skill_dir, variant="wordmark-dark"):
    path = Path(skill_dir) / "assets" / "logos" / f"{variant}-hires.png"
    if not path.exists():
        path = Path(skill_dir) / "assets" / "logos" / f"{variant}.png"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"
```

Then `<img src="{logo_uri}" style="height: 40px;">`.

### Page size and margins

- US audience → `size: Letter`; EU → `size: A4`.
- Outside margins via inner padding of the wrapper (since `@page margin: 0`): 48–56px top, 56–64px left/right, 56–72px bottom.
- Section spacing: 24–40px between blocks.

### Self-check

Always verify the page count before handing off:

```python
from pypdf import PdfReader
n = len(PdfReader(pdf_path).pages)
assert n == 1, f"Expected 1 page, got {n}"   # or whatever count you planned
```

## Type scale for PDFs

- H1 / cover title: 48–56px, weight 700, line-height 1.05, letter-spacing -0.02em.
- H2 / section: 32–36px, weight 700, line-height 1.15.
- Subtitle / lede: 16–18px, weight 400–500, line-height 1.5.
- Body: 13–14px, weight 400, line-height 1.55. (Denser than web because viewers hold the page closer.)
- Caption / eyebrow: 10–11px, weight 600, uppercase, letter-spacing 0.08em.

## Tables (for reports)

- No vertical rules. 1px horizontal rule under the header row, `rgba(23,25,33,0.3)`.
- Header row: 10–11px Semibold, uppercase, +0.04em tracking.
- Body rows: 13–14px Regular, 8–10px vertical padding.
- Zebra stripe: `#FAFAF7` (never a colored fill).

## Charts

- Ink for axes and labels.
- Lime as the primary series.
- Coral as the secondary.
- Navy as the tertiary.
- Four series maximum per chart.

## Multi-page and bespoke PDFs (not the one-pager)

`build_pdf.py` covers the one-pager. For a multi-page report, a section document, or any cover you hand-write, you are **off-template** — which is exactly where the wordmark-scale bug appears. The one-pager template can't produce it, so every recurrence has come from hand-written HTML like this. Two non-negotiables:

1. The logo `<img>` is **always** `height: 32px; width: auto; max-width: 300px;` (40px on a cover). Never a percentage width. Never a `width` at all. See "Logo scale" in `SKILL.md`.
2. Before you hand the HTML to WeasyPrint, run the guard — it catches the width-sizing bug and raises:

   ```python
   from scripts.logo_guard import assert_logo_scale   # or: from logo_guard import ...
   assert_logo_scale(html)                            # raises ValueError on a width-sized wordmark
   ```

   Or lint a saved file from the shell: `python scripts/logo_guard.py cover.html`.

### The cover header, correct

```html
<style>
  /* If the cover is a flex column, the img is a flex item and align-items:stretch
     would blow it to full width and override the height. align-self:flex-start +
     max-width prevent that. Never put a plain `width` here. */
  .cover-logo { height: 40px; width: auto; max-width: 300px; align-self: flex-start; }
</style>
<img class="cover-logo" src="data:image/png;base64,…" alt="Atender">
```

> The most common real-world form of this bug is *not* a hand-typed `width:100%` — it is a wordmark placed as a direct child of a `display:flex; flex-direction:column` cover, where the browser's default `align-items: stretch` widens it to the full column and silently overrides your `height`. `align-self: flex-start` + `max-width: 300px` are the fix; the guard can't see a flex stretch, so keep the `max-width` belt on every cover.

An Atender cover is: small wordmark top-left (40px), a lot of vertical space, an eyebrow, then a large ExtraBold title. The drama comes from the type scale and the whitespace — never from the logo. If a cover feels flat, raise the title size or add whitespace; do not reach for the logo. For a genuine hero brand moment, use the emblem (`assets/logos/emblem-*.png`, ~1:1) at 64–96px, not an enlarged wordmark.

## What to avoid

- Building layouts from scratch when the `build_one_pager` template fits — the template exists so every one-pager looks clean on the first try.
- `position: absolute` with a hard-coded `top`/`left` to place one element over another. Anything you'd place with absolute positioning can be placed with grid/flex.
- Drop shadows, gradients, page borders, watermarks.
- Justified body text. Atender is left-aligned.
- Shrinking margins below 40px to fit content.
- Shrinking body font below 12px to fit content. Tighten the copy instead.
- Default ReportLab / Helvetica / Times output.
