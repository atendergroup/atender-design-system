# Word documents (.docx) — Atender styling

Use this when producing a `.docx`. This reference should be read alongside the `docx` skill's own SKILL.md — they're complementary. The `docx` skill tells you *how* to produce a Word file; this reference tells you what Atender styling to apply.

## Font

Set the whole document to **Manrope**. If the machine opening the docx doesn't have Manrope, Word will fall back — that's acceptable, but set the fallback to **Inter**, not Calibri, by specifying it explicitly in the run properties or document defaults.

When building with `python-docx`:

```python
from docx import Document
from docx.shared import Pt, RGBColor

doc = Document()

# Set default font for the document
style = doc.styles["Normal"]
style.font.name = "Manrope"
style.font.size = Pt(11)         # body baseline in docx tends to feel better at 11pt than 13
style.font.color.rgb = RGBColor(0x17, 0x19, 0x21)
```

## Type scale for Word (pt, not px)

Word uses points, so convert down from the pixel scale:

| Atender role    | px | pt in Word |
| --------------- | -- | ---------- |
| H1 / cover      | 64 | 36         |
| H2              | 48 | 28         |
| Subheader 1     | 32 | 20         |
| Subheader 2     | 24 | 16         |
| Body P1         | 18 | 12         |
| Body P2 / table | 16 | 11         |
| Caption         | 13 | 9          |

Weights: H1 ExtraBold, H2 Bold, Subheaders Semibold/Medium, Body Regular. In `python-docx` use `run.bold = True` and set font name explicitly per run if needed.

## Color application

```python
from docx.shared import RGBColor

INK   = RGBColor(0x17, 0x19, 0x21)
LIME  = RGBColor(0xDE, 0xE5, 0x7C)
CORAL = RGBColor(0xE9, 0x62, 0x3D)
```

Use ink for all body text by default. Headings stay ink too — color comes in through accents (section dividers, pull-quote fills, link color).

## Cover / title page

For a Word doc cover, build a title page with:

1. The logo at the top-left — drop the `wordmark-dark.png` (1x or hires) at a rendered height of ~0.45 inches / ~32pt.
2. ~1 inch of vertical space.
3. An eyebrow caption (9pt, Semibold, tracked, uppercase).
4. Document title in 36pt ExtraBold ink, left-aligned.
5. Subtitle in 14pt Regular, ink at 70% opacity (use `RGBColor(0x55, 0x57, 0x5D)` as an approximation — docx doesn't have real opacity).
6. Date at the bottom of the page.

For a bolder cover, fill the first page with a lime rectangle (use a text box shape with lime fill behind the text) and flip text to ink.

## Headers and footers

Running footer on every page: small wordmark left-aligned, page number right-aligned. Keep the page number in 9pt Manrope Medium, ink.

```python
from docx.oxml.ns import qn
# Add a page number via a field code in the footer paragraph
```

## Document margins

- Top: 1.0"
- Bottom: 1.0"
- Left: 1.0"
- Right: 1.0"

For long-form reports where you want a sidebar feel, use 1.5" left / 1" right. Don't go narrower than 0.8" on any side — Atender docs should never feel cramped.

## Tables

- Borders: none, except a single 1pt horizontal rule under the header row in ink.
- Header row: Manrope Semibold 10pt, ink, white background (not filled).
- Body rows: Manrope Regular 11pt, ink.
- Zebra striping (optional): fill alternating rows with `#FAFAF7`. Don't use lime or color fills for zebra — too loud for a document.
- Row padding: 6pt top and bottom, 8pt left/right.

## Links

Hyperlink color: coral (`#E9623D`), underlined. Do not use Word's default blue.

## Logo placement in docx

`python-docx` takes a file path for `add_picture`. Use the PNG (docx doesn't render SVG natively):

```python
from docx.shared import Inches
doc.add_picture("assets/logos/wordmark-dark.png", height=Inches(0.45))
```

For hires print-quality covers, use `wordmark-dark-hires.png`.

## What to avoid

- Calibri, Cambria, Times New Roman. Ever.
- Word's default blue hyperlinks, default heading styles, or the "Title" built-in style. Build your own styling rather than layering on top of Word's defaults.
- Justified body text — keep everything left-aligned (ragged right).
- Clip art, emoji in formal reports, page borders.
