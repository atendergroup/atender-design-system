# Presentations (.pptx) — Atender styling

Use this when producing a deck. The skill ships a tested python-pptx builder that handles every Atender-specific detail (Manrope font enforced at the XML level, brand colors, logo placement, palette/accent rules, slide rhythm). Use it.

## Start here — the deck builder

```python
import sys
sys.path.insert(0, "/path/to/atender-design")  # the skill directory
from scripts.build_pptx import (new_deck, cover_slide, content_slide,
                                section_divider_slide, big_stat_slide,
                                closing_slide)

prs = new_deck()                          # blank 16:9 Presentation

cover_slide(prs,
    eyebrow="Customer operations, reimagined",
    title="Support that\nfeels human.",
    subtitle="An introduction to Atender.",
    date="April 2026",
    palette="ink",        # ink covers feel like the brand guide's own dividers
    accent="coral",
)

content_slide(prs,
    eyebrow="01 / What we do",
    title="We turn support queues\ninto solved problems.",
    body="Atender is an AI-powered customer operations layer that sits on top "
         "of your existing helpdesk...",
    palette="white", accent="coral",
)

# Or with a 3-up value-prop row instead of a paragraph:
content_slide(prs,
    eyebrow="02 / Who it's for",
    title="Built for operators who care about the reply.",
    value_props=[
        ("Support Leads",        "Drowning in volume, not in strategy."),
        ("Ops & CX Teams",       "Running on spreadsheets and Slack."),
        ("Founders & First Hires","Still answering tickets at midnight."),
    ],
    palette="white", accent="coral",
)

section_divider_slide(prs, number="03", title="The impact",
                      palette="ink", accent="coral")

big_stat_slide(prs,
    eyebrow="03 / The impact",   # rendered muted; the colored letter is the accent
    number="3x",                 # trailing letter is auto-colored in the accent
    label="faster resolutions",
    supporting="Average ticket time down from 14 hours to under 5 across early customers.",
    palette="ink", accent="coral",
)

closing_slide(prs,
    title="Bring Atender to\nyour support team.",
    cta_pill="hello@atender.ai  ·  atender.ai/demo",
    contact="Let's talk.",
    palette="ink", accent="coral",
)

prs.save("atender-intro.pptx")
```

## Slide-builder reference

Each function places its shapes deterministically — no overlap, no clipped text. They handle Manrope/Poppins font enforcement at the XML level so PowerPoint won't fall back to Calibri on systems without Manrope.

- **`cover_slide(eyebrow, title, subtitle, date)`** — full-bleed ink. Logo top-left (off-white wordmark), eyebrow in accent color, big ExtraBold title, subtitle, date footer. The accent eyebrow is the one colored element on the slide.

- **`content_slide(eyebrow, title, body=…, value_props=…)`** — white interior. Small wordmark top-right (so the content is the hero, not the brand), eyebrow in accent color, large title, then either a `body` paragraph or a 3-up `value_props` row. The eyebrow is the only accent.

- **`section_divider_slide(number, title)`** — full-bleed ink. Mirrors the brand guide's own dividers. Section number top-left in accent color, big title vertically centered.

- **`big_stat_slide(eyebrow, number, label, supporting)`** — the loud number slide. The trailing letter of `number` is auto-colored in the accent (so "3x" pops the x in coral). Eyebrow is muted, label is ink/text-color. The colored letter is the only accent moment.

- **`closing_slide(title, cta_pill, contact)`** — mirror of cover. Off-white logo top-left, big closing title, optional lime CTA pill, muted contact line.

## Palette and accent rules (enforced by the builder)

`palette="white" | "ink"` — never `"lime"` (lime is never a surface).

`accent="coral" | "peach" | "pink" | "lime"` — pick one per slide, used for the eyebrow color, the colored character in a stat number, or rule lines.

Hard rules the builder will reject:
- `accent="lime"` with `palette="white"` — too low-contrast on white to read as an accent.
- `accent="lime"` on a slide that has a CTA pill — the CTA is already lime, so the accent would compete.

## The one-accent rule (this is the most important thing)

Every slide has exactly **one** colored element. Either the eyebrow, the colored letter in the stat, or the CTA pill — never two. The wordmark on ink slides is **off-white, not lime**, specifically so it doesn't eat the slide's color budget.

If you find yourself wanting to add a second accent (a colored rule, a colored bullet, a coral bullet on top of an already-coral eyebrow), don't. The slide will read as cleaner with one strong accent than with three weaker ones.

## Deck rhythm

A typical 5–8 slide intro deck:

1. Cover (ink) — loud
2. Content (white) — quiet
3. Content (white) — quiet
4. Section divider (ink) — loud, breath before the next chapter
5. Content (white) — quiet
6. Big stat (ink) — loud, the punchline
7. Closing (ink) — loud, mirrors the cover

Alternating loud (ink) and quiet (white) gives the deck pacing. If every slide is ink, no slide is loud anymore. If every slide is white, the deck feels listless. Two ink-quiet-quiet-ink rhythms tends to land.

## When the builder isn't enough

If you need a slide type that's not in the builder (a chart slide, a quote slide, a mockup-heavy slide), you can drop down to raw `python-pptx` for that slide while still using the builder for the rest. Read on for the rules to follow.

### Slide size

Always 16:9 widescreen (13.333" × 7.5"). `new_deck()` sets this for you.

### Type scale (pt)

| Role             | pt   | Weight    |
| ---------------- | ---- | --------- |
| Cover title      | 88   | ExtraBold |
| Section divider  | 96   | ExtraBold |
| Slide title      | 44   | Bold      |
| Slide subtitle   | 22   | Bold      |
| Body             | 18   | Regular   |
| Caption / eyebrow| 13   | Bold UC   |
| Big stat number  | 220  | ExtraBold |
| Big stat label   | 36   | Bold      |

### Logo placement

- **Cover / closing** — left-aligned, `height_in=0.55`, `top_in=0.55`. This is the brand's hero moment.
- **Content / stat / interior** — right-aligned, `height_in=0.28`, `top_in=0.45`. Use `_add_logo(slide, pal, top_in=0.45, height_in=0.28, align="right")` from the builder. Small and quiet so the content carries the slide.

### Palette colors (RGB tuples)

```python
INK    = RGBColor(0x17, 0x19, 0x21)
LIME   = RGBColor(0xDE, 0xE5, 0x7C)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
OFFWT  = RGBColor(0xFA, 0xFA, 0xF7)   # off-white body text on ink
CORAL  = RGBColor(0xE9, 0x62, 0x3D)
```

### Things to avoid

- PowerPoint's default SmartArt — never looks Atender.
- Gradients, glows, 3D bevels.
- Multiple charts on one slide.
- Body text below 14pt.
- Stock photography of headsets / call centers. Lean editorial; if you need imagery, lean abstract or use big typography as the visual.
- Lime wordmark on ink interior slides — that's a second color competing with the slide's accent. Use `wordmark-white` on ink (which is what the builder does).
