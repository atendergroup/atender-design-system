"""Build Atender-branded decks with python-pptx.

Rather than handing the agent a blank Presentation() and hoping, this module
exposes slide-builder functions that each place their shapes in predictable
locations and apply the brand rules automatically. Mixing them is fine — the
typical intro deck is: cover → content → section divider → content → stat →
closing.

Usage:

    from scripts.build_pptx import new_deck, cover_slide, content_slide, \
                                   section_divider_slide, big_stat_slide, \
                                   closing_slide

    prs = new_deck()
    cover_slide(prs,
        eyebrow="Customer operations, reimagined",
        title="Atender",
        subtitle="Support that feels human.",
        date="April 2026",
    )
    content_slide(prs,
        eyebrow="01 / What we do",
        title="We turn support queues into solved problems.",
        body="Atender is an AI-powered customer operations layer that sits on top "
             "of your existing helpdesk. It reads every ticket, drafts the right "
             "response, pulls the data it needs, and either resolves the issue "
             "or hands a clean summary to a human.",
    )
    section_divider_slide(prs, number="02", title="Who it's for")
    content_slide(prs,
        eyebrow="02 / Who it's for",
        title="Built for operators who care about the reply.",
        value_props=[
            ("Support Leads",       "Drowning in volume, not in strategy."),
            ("Ops & CX Teams",      "Running on spreadsheets and Slack."),
            ("Founders & First Hires","Still answering tickets at midnight."),
        ],
    )
    big_stat_slide(prs, number="3x", label="faster resolutions",
                   supporting="Average ticket time down from 14 hours to under 5 across early Atender customers.")
    closing_slide(prs,
        title="Bring Atender to your support team.",
        cta_pill="hello@atender.ai · atender.ai/demo",
    )
    prs.save("atender-intro.pptx")

Palette & accent rules mirror build_pdf.py:
  palette="white" (default) or "ink" — never "lime" (never a surface color).
  accent="coral" (default), "peach", "pink", or "lime".
  accent="lime" requires palette="ink" and no lime CTA on the same slide.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SKILL_DIR = Path(__file__).resolve().parent.parent
LOGO_DIR  = SKILL_DIR / "assets" / "logos"

# ----- palette (same shape as build_pdf.PALETTES) -----
PALETTES = {
    "white": {
        "background":   RGBColor(0xFF, 0xFF, 0xFF),
        "text":         RGBColor(0x17, 0x19, 0x21),   # ink
        "text_muted":   RGBColor(0x6B, 0x6D, 0x75),
        "logo":         "wordmark-dark",               # ink wordmark on white
        "pill_bg":      RGBColor(0xDE, 0xE5, 0x7C),    # lime pill
        "pill_fg":      RGBColor(0x17, 0x19, 0x21),    # ink text on lime
        "rule_muted":   RGBColor(0xD7, 0xD8, 0xDB),
    },
    "ink": {
        "background":   RGBColor(0x17, 0x19, 0x21),
        "text":         RGBColor(0xFA, 0xFA, 0xF7),   # off-white
        "text_muted":   RGBColor(0xA8, 0xA9, 0xAD),
        # White wordmark on ink, NOT lime. Rationale: a slide already has an accent
        # element (eyebrow, number, or CTA pill) carrying the color. A lime logo would
        # be a second accent competing with that one. Keep the logo quiet — off-white
        # on ink — so the single accent element stays the only colored thing.
        "logo":         "wordmark-white",
        "pill_bg":      RGBColor(0xDE, 0xE5, 0x7C),    # lime pill
        "pill_fg":      RGBColor(0x17, 0x19, 0x21),
        "rule_muted":   RGBColor(0x33, 0x35, 0x3D),
    },
}

ACCENTS = {
    "coral": RGBColor(0xE9, 0x62, 0x3D),
    "peach": RGBColor(0xF2, 0x98, 0x6C),
    "pink":  RGBColor(0xE9, 0x97, 0xAF),
    "lime":  RGBColor(0xDE, 0xE5, 0x7C),
}

FONT = "Manrope"  # Poppins is a fine fallback when Manrope isn't installed; both are
                  # geometric humanist sans. python-pptx sets the typeface at the XML
                  # level; the viewer substitutes when Manrope isn't available.


# ------------------------------------------------------------------ helpers ----

def _validate(palette: str, accent: str, has_cta: bool) -> tuple[dict, RGBColor]:
    if palette not in PALETTES:
        raise ValueError(f"palette must be one of {list(PALETTES)}, got {palette!r}")
    if accent not in ACCENTS:
        raise ValueError(f"accent must be one of {list(ACCENTS)}, got {accent!r}")
    if accent == "lime":
        raise ValueError(
            "accent='lime' is not allowed — keep the eyebrow/accent distinct from "
            "the wordmark and the lime CTA pill. Use 'coral', 'peach', or 'pink'."
        )
    return PALETTES[palette], ACCENTS[accent]


def _set_background(slide, rgb: RGBColor) -> None:
    """Force a solid-fill background on one slide (bypasses master)."""
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = rgb


def _set_font(run, name: str = FONT, size_pt: float | None = None,
              bold: bool | None = None, color: RGBColor | None = None,
              tracking_em: float = 0.0) -> None:
    run.font.name = name
    if size_pt is not None:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    # letter-spacing via the raw XML (python-pptx doesn't expose it)
    if tracking_em:
        # spc is in hundredths of a point; convert em → pt assuming size 12pt baseline.
        # python-pptx won't know the size precisely, so use run.font.size.
        base_pt = run.font.size.pt if run.font.size else 12
        rPr = run._r.get_or_add_rPr()
        rPr.set("spc", str(int(tracking_em * base_pt * 100)))
    # Force the typeface at the XML level for all three script ranges — otherwise
    # PowerPoint can pick Calibri for the body range.
    rPr = run._r.get_or_add_rPr()
    for tag in ("latin", "ea", "cs"):
        existing = rPr.find(qn(f"a:{tag}"))
        if existing is not None:
            rPr.remove(existing)
        el = etree.SubElement(rPr, qn(f"a:{tag}"))
        el.set("typeface", name)


def _add_text(slide, text: str, *, left_in: float, top_in: float,
              width_in: float, height_in: float,
              size_pt: float, bold: bool = False,
              color: RGBColor, tracking_em: float = 0.0,
              align: str = "left", anchor: str = "top",
              line_spacing: float | None = None,
              uppercase: bool = False) -> None:
    tx = slide.shapes.add_textbox(Inches(left_in), Inches(top_in),
                                  Inches(width_in), Inches(height_in))
    tf = tx.text_frame
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    tf.word_wrap = True
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE,
                          "bottom": MSO_ANCHOR.BOTTOM}[anchor]

    p = tf.paragraphs[0]
    p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
                   "right": PP_ALIGN.RIGHT}[align]
    if line_spacing is not None:
        p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text.upper() if uppercase else text
    _set_font(r, size_pt=size_pt, bold=bold, color=color, tracking_em=tracking_em)


def _add_rect(slide, *, left_in: float, top_in: float,
              width_in: float, height_in: float, fill: RGBColor) -> None:
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 Inches(left_in), Inches(top_in),
                                 Inches(width_in), Inches(height_in))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    return shp


def _add_pill(slide, text: str, *, left_in: float, top_in: float,
              fill: RGBColor, text_color: RGBColor,
              padding_in: float = 0.24, size_pt: float = 14) -> None:
    # Estimate pill width from character count + font size. Manrope bold at ~14pt
    # is ~7.5px per character, which is ~0.10in. Keep this snug so the pill hugs
    # the text instead of sprawling.
    width_in = (size_pt / 140.0) * len(text) + 2 * padding_in
    height_in = (size_pt / 14.0) * 0.48
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 Inches(left_in), Inches(top_in),
                                 Inches(width_in), Inches(height_in))
    shp.adjustments[0] = 0.5  # full pill radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    tf = shp.text_frame
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    _set_font(r, size_pt=size_pt, bold=True, color=text_color)


def _add_logo(slide, pal: dict, *, left_in: float | None = None,
              top_in: float = 0.45, height_in: float = 0.45,
              align: str = "left", right_margin_in: float = 0.55,
              slide_width_in: float = 13.333) -> None:
    """Place the wordmark. align='right' right-aligns the logo within the slide.

    The wordmark PNG is ~4.2:1 wide, so width = height * 4.2 approximately.
    We let python-pptx preserve aspect ratio by only specifying height.
    """
    variant = pal["logo"]
    hires = LOGO_DIR / f"{variant}-hires.png"
    std   = LOGO_DIR / f"{variant}.png"
    path = hires if hires.exists() else std
    if align == "right":
        # The Atender wordmark PNG is 7.5:1 (measured). Using this constant lets us
        # right-align without querying the image each time.
        approx_w = height_in * 7.5
        left_in = slide_width_in - right_margin_in - approx_w
    elif left_in is None:
        left_in = 0.55
    slide.shapes.add_picture(str(path), Inches(left_in), Inches(top_in),
                             height=Inches(height_in))


# ---------------------------------------------------------------- API -------

def new_deck() -> Presentation:
    """Return a blank 16:9 Presentation."""
    prs = Presentation()
    prs.slide_width  = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def _blank_slide(prs: Presentation):
    # Layout 6 is 'Blank' in the default master.
    return prs.slides.add_slide(prs.slide_layouts[6])


def cover_slide(prs: Presentation, *, title: str, eyebrow: str = "",
                subtitle: str = "", date: str = "",
                palette: str = "ink", accent: str = "coral") -> None:
    """Loud opening slide. Defaults to ink palette because covers are where ink belongs."""
    pal, acc_rgb = _validate(palette, accent, has_cta=False)
    slide = _blank_slide(prs)
    _set_background(slide, pal["background"])

    _add_logo(slide, pal, left_in=0.55, top_in=0.55, height_in=0.55)

    if eyebrow:
        _add_text(slide, eyebrow, left_in=0.55, top_in=2.4,
                  width_in=10, height_in=0.4,
                  size_pt=14, bold=True, color=acc_rgb,
                  tracking_em=0.08, uppercase=True)

    _add_text(slide, title, left_in=0.55, top_in=2.95,
              width_in=12.2, height_in=3.0,
              size_pt=88, bold=True, color=pal["text"],
              line_spacing=1.0, tracking_em=-0.01)

    if subtitle:
        _add_text(slide, subtitle, left_in=0.55, top_in=6.0,
                  width_in=10, height_in=0.5,
                  size_pt=20, color=pal["text"], line_spacing=1.2)

    if date:
        _add_text(slide, date, left_in=0.55, top_in=6.85,
                  width_in=8, height_in=0.3,
                  size_pt=12, bold=True, color=pal["text_muted"],
                  tracking_em=0.08, uppercase=True)


def section_divider_slide(prs: Presentation, *, number: str, title: str,
                          palette: str = "ink", accent: str = "coral") -> None:
    """A loud section divider — mirrors the brand guide's own dividers."""
    pal, acc_rgb = _validate(palette, accent, has_cta=False)
    slide = _blank_slide(prs)
    _set_background(slide, pal["background"])

    # Section number (small, top-left, in the accent color)
    _add_text(slide, number, left_in=0.55, top_in=0.6,
              width_in=4, height_in=0.6,
              size_pt=18, bold=True, color=acc_rgb, tracking_em=0.08)

    # Section title (large, left-aligned, vertically centered)
    _add_text(slide, title, left_in=0.55, top_in=2.4,
              width_in=12.2, height_in=3.0,
              size_pt=96, bold=True, color=pal["text"],
              line_spacing=1.0, tracking_em=-0.01)


def content_slide(prs: Presentation, *, eyebrow: str, title: str,
                  body: str = "",
                  value_props: Iterable[tuple[str, str]] | None = None,
                  palette: str = "white", accent: str = "coral") -> None:
    """Workhorse interior slide.

    Either `body` (a paragraph) or `value_props` (a list of (title, body) tuples,
    rendered as a 3-up row) should be provided — not both.
    """
    if body and value_props:
        raise ValueError("content_slide takes either body= or value_props=, not both.")
    pal, acc_rgb = _validate(palette, accent, has_cta=False)
    slide = _blank_slide(prs)
    _set_background(slide, pal["background"])

    # Small wordmark top-right — interior slides should feel like the content is the
    # hero, not the brand. Putting the logo top-right keeps the brand present without
    # it being the first thing the eye lands on.
    _add_logo(slide, pal, top_in=0.45, height_in=0.28, align="right")

    # Eyebrow
    _add_text(slide, eyebrow, left_in=0.55, top_in=1.35,
              width_in=10, height_in=0.4,
              size_pt=13, bold=True, color=acc_rgb, tracking_em=0.08,
              uppercase=True)

    # Slide title
    _add_text(slide, title, left_in=0.55, top_in=1.85,
              width_in=12.2, height_in=2.0,
              size_pt=44, bold=True, color=pal["text"],
              line_spacing=1.1, tracking_em=-0.01)

    if body:
        _add_text(slide, body, left_in=0.55, top_in=4.1,
                  width_in=11, height_in=2.8,
                  size_pt=18, color=pal["text"], line_spacing=1.45)

    if value_props:
        vps = list(value_props)
        if len(vps) != 3:
            raise ValueError(f"value_props must be exactly 3, got {len(vps)}")
        col_w = 4.0
        gutter = 0.15
        left0 = 0.55
        top = 4.1
        # Quiet editorial columns — no accent rule, no accent number. The eyebrow at
        # the top of the slide is the only accent-colored element. Column numbers in
        # muted text keep the rhythm readable without shouting.
        for i, (vp_title, vp_body) in enumerate(vps):
            x = left0 + i * (col_w + gutter)
            # number (muted)
            _add_text(slide, f"0{i+1}", left_in=x, top_in=top,
                      width_in=col_w, height_in=0.35,
                      size_pt=13, bold=True, color=pal["text_muted"],
                      tracking_em=0.08)
            # title
            _add_text(slide, vp_title, left_in=x, top_in=top + 0.4,
                      width_in=col_w, height_in=0.7,
                      size_pt=22, bold=True, color=pal["text"],
                      line_spacing=1.15, tracking_em=-0.01)
            # body
            _add_text(slide, vp_body, left_in=x, top_in=top + 1.15,
                      width_in=col_w, height_in=1.8,
                      size_pt=15, color=pal["text"], line_spacing=1.45)

    # No text footer on content slides — the top-right wordmark is the brand anchor.


def big_stat_slide(prs: Presentation, *, number: str, label: str,
                   supporting: str = "", eyebrow: str = "",
                   palette: str = "white", accent: str = "coral") -> None:
    """The 'one big number' slide — legible from the back of a room."""
    pal, acc_rgb = _validate(palette, accent, has_cta=False)
    slide = _blank_slide(prs)
    _set_background(slide, pal["background"])

    _add_logo(slide, pal, top_in=0.45, height_in=0.28, align="right")

    # On the stat slide, the big colored character in the number (e.g. the "x" in
    # "3x") is the one accent element. Keep the eyebrow in muted text so the stat
    # is the only moment of color.
    if eyebrow:
        _add_text(slide, eyebrow, left_in=0.55, top_in=1.35,
                  width_in=10, height_in=0.4,
                  size_pt=13, bold=True, color=pal["text_muted"], tracking_em=0.08,
                  uppercase=True)

    # Big number — ink in the text color, with the trailing character (e.g. the "x")
    # in the accent color. Simple heuristic: if the number ends with a letter, color
    # it as the accent; otherwise all one color.
    #
    # Sizing: at 220pt the number renders ~3" tall. Positioned at top=2.0in so the
    # bottom sits at ~5.0in, leaving clean room for the label + supporting line.
    if number and number[-1].isalpha():
        main, suffix = number[:-1], number[-1]
    else:
        main, suffix = number, ""
    tx = slide.shapes.add_textbox(Inches(0.45), Inches(2.0),
                                  Inches(12.5), Inches(3.2))
    tf = tx.text_frame
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    p.line_spacing = 0.9
    r_main = p.add_run(); r_main.text = main
    _set_font(r_main, size_pt=220, bold=True, color=pal["text"])
    if suffix:
        r_suf = p.add_run(); r_suf.text = suffix
        _set_font(r_suf, size_pt=220, bold=True, color=acc_rgb)

    # Label under the number — clear vertical gap so the two never collide.
    _add_text(slide, label, left_in=0.55, top_in=5.3,
              width_in=12, height_in=0.7,
              size_pt=36, bold=True, color=pal["text"],
              line_spacing=1.1, tracking_em=-0.01)

    if supporting:
        _add_text(slide, supporting, left_in=0.55, top_in=6.1,
                  width_in=11, height_in=0.6,
                  size_pt=14, color=pal["text_muted"], line_spacing=1.4)


def closing_slide(prs: Presentation, *, title: str, cta_pill: str = "",
                  contact: str = "",
                  palette: str = "ink", accent: str = "coral") -> None:
    """Mirror of the cover. Loud goodbye with a CTA."""
    has_cta = bool(cta_pill)
    pal, acc_rgb = _validate(palette, accent, has_cta=has_cta)
    slide = _blank_slide(prs)
    _set_background(slide, pal["background"])

    _add_logo(slide, pal, left_in=0.55, top_in=0.55, height_in=0.55)

    _add_text(slide, title, left_in=0.55, top_in=2.4,
              width_in=12.2, height_in=3.2,
              size_pt=72, bold=True, color=pal["text"],
              line_spacing=1.05, tracking_em=-0.01)

    if cta_pill:
        _add_pill(slide, cta_pill, left_in=0.55, top_in=5.7,
                  fill=pal["pill_bg"], text_color=pal["pill_fg"],
                  size_pt=16)

    if contact:
        _add_text(slide, contact, left_in=0.55, top_in=6.55,
                  width_in=10, height_in=0.4,
                  size_pt=14, color=pal["text_muted"])


if __name__ == "__main__":
    # Smoke test — 5-slide deck.
    prs = new_deck()
    cover_slide(prs,
        eyebrow="Customer operations, reimagined",
        title="Support that\nfeels human.",
        subtitle="An introduction to Atender.",
        date="April 2026",
        palette="ink", accent="coral",
    )
    content_slide(prs,
        eyebrow="01 / What we do",
        title="We turn support queues\ninto solved problems.",
        body="Atender is an AI-powered customer operations layer that sits on top "
             "of your existing helpdesk. It reads every ticket, drafts the right "
             "response, pulls the data it needs, and either resolves the issue or "
             "hands a clean summary to a human — so your team spends its hours on "
             "the problems only people can fix.",
        palette="white", accent="coral",
    )
    content_slide(prs,
        eyebrow="02 / Who it's for",
        title="Built for operators who\ncare about the reply.",
        value_props=[
            ("Support Leads",        "Drowning in volume, not in strategy. Keep CSAT up without doubling headcount."),
            ("Ops & CX Teams",       "Running on spreadsheets and Slack threads. Standardize the boring parts."),
            ("Founders & First Hires","Still answering tickets at midnight. Get your evenings back without losing the tone."),
        ],
        palette="white", accent="coral",
    )
    big_stat_slide(prs,
        eyebrow="03 / The impact",
        number="3x",
        label="faster resolutions",
        supporting="Average ticket time down from 14 hours to under 5, across early Atender customers.",
        palette="ink", accent="coral",
    )
    closing_slide(prs,
        title="Bring Atender to\nyour support team.",
        cta_pill="hello@atender.ai  ·  atender.ai/demo",
        contact="Let's talk.",
        palette="ink", accent="coral",
    )
    out = SKILL_DIR.parent / "atender-design-workspace" / "smoke-deck.pptx"
    prs.save(str(out))
    print(f"Wrote {out}")
