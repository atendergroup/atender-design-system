# HTML / web — Atender styling

Use this when producing an HTML page, landing page, or hero section. The skill ships a tested template + builder. Use it.

## Start here — the landing-page builder

```python
import sys
sys.path.insert(0, "/path/to/atender-design")  # the skill directory
from scripts.build_html import build_landing
from pathlib import Path

html = build_landing(
    title="Atender — Customer operations, quietly handled.",
    eyebrow="Introducing Atender",
    headline_lead="Customer operations,\n",
    headline_accent="quietly handled.",   # rendered in the accent color inline
    subtitle="Atender is an AI-powered customer operations company. We run the "
             "front line so your team can focus on the work only humans can do.",
    cta_primary_label="Book a 20-minute demo",
    cta_primary_url="https://atender.ai/demo",
    cta_secondary_label="See how it works",
    cta_secondary_url="https://atender.ai/how",
    nav_items=[("Product","#"),("Customers","#"),("Pricing","#"),("Docs","#")],
    signin_label="Sign in",
    signin_url="https://atender.ai/signin",
    value_props=[
        ("Faster resolutions",  "Accurate answers in seconds, not hours."),
        ("Happier customers",   "A warmer tone, steadier follow-through."),
        ("Lower cost to serve", "Automate the repetitive 80%."),
    ],
    palette="white",   # "white" (default) | "ink" (loud)
    accent="coral",    # "coral" (default) | "peach" | "pink" | "lime"
)
Path("landing.html").write_text(html)
```

That call returns a complete, self-contained HTML file:

- Manrope loaded from Google Fonts with a Poppins fallback for offline rendering.
- The Atender wordmark base64-embedded inside the HTML (no external image dependency).
- Hero section laid out with CSS Grid — explicit cells, no absolute positioning, so the headline can never be overlapped by the hero visual or anything else.
- One accent-colored element on the page (the eyebrow + the inline `headline_accent` phrase use the same accent color).
- Lime CTA pill as the single eye-catcher.
- Optional value-props strip with quiet muted numbers and ink titles.
- Responsive: collapses to a single column below 900px.

### Picking palette and accent

Same rules as the deck and PDF:

- `palette="white"` (default) — white surface, ink type, lime CTA pill, accent on eyebrow + headline phrase.
- `palette="ink"` — ink surface, off-white type, lime CTA pill, accent on eyebrow + headline phrase. Use for product launch / "loud" landing moments.
- `accent="coral"` (default) reads well on both white and ink.
- `accent="peach"` softer, works on both, especially good on ink.
- `accent="pink"` warm, friendly tone.
- `accent="lime"` only valid on ink AND only when there's no primary CTA on the page (the CTA button is itself lime, so the accent would compete).

The builder enforces these rules — invalid combinations raise `ValueError`.

## When the template isn't enough

If you need a different page type (a long-read article, a docs page, an email template), you can write custom HTML. Follow these rules so it still reads as Atender.

### Font stack

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
```

```css
body {
  font-family: 'Manrope', 'Poppins', Inter, -apple-system, sans-serif;
}
```

### CSS variables to drop into `:root`

```css
:root {
  --ink:       #171921;
  --off-white: #FAFAF7;
  --white:     #FFFFFF;
  --lime:      #DEE57C;     /* CTA buttons, the wordmark on dark, small accents only */
  --coral:     #E9623D;     /* default accent */
  --peach:     #F2986C;
  --pink:      #E997AF;

  --muted-on-white: #6B6D75;
  --muted-on-ink:   #A8A9AD;
  --rule-on-white:  #E4E5E8;
  --rule-on-ink:    #2E303A;
}
```

### Type scale

- H1 / hero: `clamp(48px, 5.5vw, 80px)`, weight 800, line-height 1.05, letter-spacing -0.025em.
- H2: 36px–48px, weight 700, line-height 1.15.
- H3: 22px, weight 700.
- Subtitle / lede: 20px, weight 400, line-height 1.5.
- Body: 18px, weight 400, line-height 1.55.
- Caption / eyebrow: 13px, weight 700, uppercase, letter-spacing 0.08em.

### Layout rules (this is where things usually go wrong)

- Use **CSS Grid** or **Flexbox** with explicit cells. **Never use `position: absolute`** to place a "decorative" mockup, chat card, or badge over text. Absolute positioning is how the hero breaks at narrow widths.
- Container max-width 1240px, padding 56px on each side. Drop the padding to 24px below 900px.
- Hero: 2-column grid, `column-gap: 64px`, `align-items: center`. Below 900px, single column.
- Section spacing: 64–96px between major sections on marketing pages.

### Buttons and CTAs

```css
.btn-primary {
  background: var(--lime);
  color: var(--ink);
  padding: 14px 28px;
  border-radius: 999px;
  font-size: 15px;
  font-weight: 700;
  border: none;
}
```

The CTA pill is **always lime**, regardless of palette. Lime's job is to be the eye-catcher.

### Logo

Embed the wordmark via a base64 data URI rather than referencing a file path. The builder's `_data_uri` helper does this, or:

```python
import base64
logo_path = "atender-design/assets/logos/wordmark-dark-hires.png"  # or wordmark-white-hires.png on ink
b64 = base64.b64encode(open(logo_path, "rb").read()).decode()
logo_uri = f"data:image/png;base64,{b64}"
```

Then `<img src="{{ logo_uri }}" alt="Atender" style="height: 32px;">`.

Use `wordmark-dark-hires.png` on white pages. Use `wordmark-white-hires.png` on ink pages — **not** the lime variant. Lime logo on ink would be a second color competing with the page's accent.

### One-accent rule

Same as the deck and PDF. Pick one of: the eyebrow color, an inline highlight phrase in the headline, or a small accent rule. The lime CTA pill counts separately because lime is its own role (action, not decoration).

If a section has a CTA button, lime is taken — the accent is coral/peach/pink. If a section has no CTA, lime can be the accent.

## What to avoid

- Building from scratch when the `build_landing` template fits.
- Absolutely-positioned decorative elements over text.
- Drop shadows, gradients, blurred glows.
- Multiple accent colors on one section.
- Lime as a full-bleed background — never a surface.
- Justified body text. Atender is left-aligned.
- The default Manrope-isn't-loaded fallback (system sans). Always pair Manrope with Poppins or Inter as a real fallback so the page still reads as Atender if Google Fonts is blocked.
