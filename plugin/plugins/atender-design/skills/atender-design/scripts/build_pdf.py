"""Build an Atender-branded one-page PDF from the bundled template.

Usage (from inside a task script):

    import sys
    sys.path.insert(0, "/path/to/atender-design")
    from scripts.build_pdf import build_one_pager

    build_one_pager(
        output_path="atender-intro.pdf",
        eyebrow="Introducing Atender",
        title="Customer operations,\nquietly handled.",
        subtitle_lead="Atender is an ",
        subtitle_accent="AI-powered customer operations company",
        subtitle_tail=" — we run the front line so your team can focus on the work only humans can do.",
        value_props=[
            ("Faster resolutions", "Customers get accurate answers in seconds, not hours — across every channel, around the clock."),
            ("Happier customers",  "A warmer tone, steadier follow-through, and fewer repeat contacts. CSAT climbs where it counts."),
            ("Lower cost to serve","Automate the repetitive 80%, keep judgment calls human, and watch cost per contact fall."),
        ],
        cta_lead="See Atender on your own traffic.",
        cta_support="Book a 20-minute walkthrough with our team.",
        cta_pill="hello@atender.ai · atender.ai/demo",
        palette="lime",   # "lime" | "white" | "ink"
    )

The function:
- Base64-embeds the Atender wordmark PNG (no file-path issues).
- Wires up @font-face with the bundled Poppins fallback, so Manrope is used when
  network access is available and Poppins when it isn't — either way the PDF is
  on-brand.
- Renders a Letter-size page with CSS Grid — every element has an explicit cell,
  so headings can't overlap with value-prop cards, nav elements can't crash into
  the logo, etc.
- Verifies that the output is exactly one page before returning. Raises
  `RuntimeError` if it overflows so the caller can tighten copy.
"""
from __future__ import annotations

import base64
from pathlib import Path
from typing import Iterable

SKILL_DIR = Path(__file__).resolve().parent.parent
LOGO_DIR  = SKILL_DIR / "assets" / "logos"
FONT_DIR  = SKILL_DIR / "assets" / "fonts"
TEMPLATE  = SKILL_DIR / "templates" / "pdf-one-pager.html"

PALETTES = {
    # Default for content-heavy one-pagers. Lime only appears on the CTA pill.
    "white": {
        "background": "#FFFFFF",
        "logo":       "wordmark-dark",    # ink wordmark on white
        "text_color": "#171921",          # ink body text
        "pill_bg":    "#DEE57C",          # lime CTA pill — the eye-catcher
        "pill_fg":    "#171921",          # ink text on lime pill
        "rule_color": "rgba(23,25,33,0.14)",
    },
    # "Loud" alternative — full-bleed ink. Use deliberately, e.g. for product launch one-pagers
    # or cover pages of longer reports. Lime still does its CTA job, just on ink now.
    "ink": {
        "background": "#171921",
        "logo":       "wordmark-lime",    # lime wordmark on ink
        "text_color": "#FAFAF7",          # off-white body text
        "pill_bg":    "#DEE57C",          # lime CTA pill
        "pill_fg":    "#171921",
        "rule_color": "rgba(250,250,247,0.22)",
    },
    # NOTE: There is deliberately no "lime" palette. Lime is an accent color —
    # it belongs on buttons, a highlight, or the wordmark itself, never as the
    # background of a whole page. Soaking content in lime destroys its job as
    # the brand's eye-catcher. If you feel the urge to reach for a lime surface,
    # use "white" with a lime CTA pill instead.
}

# Supporting-color accents used on the value-prop separator line + numbers and
# the subtitle accent word. Pick ONE per deliverable — the brand rule is one
# accent at a time, never two competing for the reader's eye.
#
# Contrast notes (observed empirically):
#   • coral — reads well on white AND on ink. Safe default.
#   • peach — reads well on ink, a bit washed on white. Prefer on ink.
#   • pink  — works on white, softer than coral, can read light on ink.
#   • lime  — ONLY works on ink (too low-contrast on white). Also only valid
#             when there is no CTA pill, since the pill is itself lime.
ACCENTS = {
    "coral":  "#E9623D",
    "peach":  "#F2986C",
    "pink":   "#E997AF",
    "lime":   "#DEE57C",
}


def _data_uri(path: Path, mime: str) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _font_url(weight_file: str) -> str:
    # WeasyPrint accepts file:// URLs for @font-face — use absolute paths.
    return f"file://{FONT_DIR / weight_file}"


def build_one_pager(
    output_path: str | Path,
    eyebrow: str,
    title: str,
    value_props: Iterable[tuple[str, str]],
    cta_lead: str = "",
    cta_support: str = "",
    cta_pill: str = "",
    subtitle_lead: str = "",
    subtitle_accent: str = "",
    subtitle_tail: str = "",
    footer_left: str = "Atender · AI Customer Operations",
    footer_right: str = "",
    palette: str = "white",
    accent: str = "coral",
) -> Path:
    """Render a one-page Atender PDF. Returns the output path on success.

    Raises `RuntimeError` if the PDF overflows to a second page — in that case,
    shorten copy (especially subtitle or value-prop bodies) and retry.
    """
    if palette not in PALETTES:
        raise ValueError(f"palette must be one of {list(PALETTES)}, got {palette!r}")
    if accent not in ACCENTS:
        raise ValueError(f"accent must be one of {list(ACCENTS)}, got {accent!r}")
    if accent == "lime":
        # The eyebrow/subtitle accent must never match the logo color. On ink the
        # wordmark is lime; on white the only loud color is the lime CTA pill — so a
        # lime accent always collides with another lime element. Keep accents warm.
        raise ValueError(
            "accent='lime' is not allowed — it collides with the lime wordmark (on "
            "ink) or the lime CTA pill (on white). Use 'coral' (default), 'peach', "
            "or 'pink' so the eyebrow stays a different colour from the logo."
        )
    pal = PALETTES[palette]
    background  = pal["background"]
    logo_variant = pal["logo"]
    accent_color = ACCENTS[accent]

    # Logo — prefer hires PNG, fall back to 1x
    logo_hires = LOGO_DIR / f"{logo_variant}-hires.png"
    logo_std   = LOGO_DIR / f"{logo_variant}.png"
    logo_path  = logo_hires if logo_hires.exists() else logo_std
    if not logo_path.exists():
        raise FileNotFoundError(f"Logo not found at {logo_path}")

    # Substitute value props into predictable slots
    vps = list(value_props)
    if len(vps) != 3:
        raise ValueError(f"value_props must have exactly 3 items, got {len(vps)}")

    # Build the subtitle HTML (supports an inline coral accent word)
    if subtitle_accent:
        subtitle_html = (
            f'<p class="subtitle">{subtitle_lead}'
            f'<span class="accent">{subtitle_accent}</span>'
            f'{subtitle_tail}</p>'
        )
    elif subtitle_lead or subtitle_tail:
        subtitle_html = f'<p class="subtitle">{subtitle_lead}{subtitle_tail}</p>'
    else:
        subtitle_html = ""

    # Handle multi-line titles (user may pass "\n" to break the line)
    title_html = title.replace("\n", "<br>")

    # Build the CTA block only if there's actually a CTA to render. Without this,
    # an empty pill still renders and disrupts the layout.
    has_cta_text = bool(cta_lead or cta_support)
    has_cta_pill = bool(cta_pill)
    if has_cta_text or has_cta_pill:
        cta_block_html = '<div class="cta">'
        if has_cta_text:
            cta_block_html += (
                '<div class="cta-text">'
                f'<span class="lead">{cta_lead}</span>'
                f'<span>{cta_support}</span>'
                '</div>'
            )
        else:
            cta_block_html += '<div></div>'
        if has_cta_pill:
            cta_block_html += f'<div class="pill">{cta_pill}</div>'
        cta_block_html += '</div>'
    else:
        cta_block_html = ''

    # Render the template
    html = TEMPLATE.read_text()
    replacements = {
        "{{ title }}":          title_html,
        "{{ eyebrow }}":        eyebrow,
        "{{ subtitle_html }}":  subtitle_html,
        "{{ vp1_title }}":      vps[0][0],
        "{{ vp1_body }}":       vps[0][1],
        "{{ vp2_title }}":      vps[1][0],
        "{{ vp2_body }}":       vps[1][1],
        "{{ vp3_title }}":      vps[2][0],
        "{{ vp3_body }}":       vps[2][1],
        "{{ cta_block_html }}": cta_block_html,
        "{{ footer_left }}":    footer_left,
        "{{ footer_right }}":   footer_right,
        "{{ background }}":     background,
        "{{ text_color }}":     pal["text_color"],
        "{{ accent_color }}":   accent_color,
        "{{ pill_bg }}":        pal["pill_bg"],
        "{{ pill_fg }}":        pal["pill_fg"],
        "{{ rule_color }}":     pal["rule_color"],
        "{{ logo_data_uri }}":  _data_uri(logo_path, "image/png"),
        "{{ font_regular }}":   _font_url("Poppins-Regular.ttf"),
        "{{ font_medium }}":    _font_url("Poppins-Medium.ttf"),
        "{{ font_bold }}":      _font_url("Poppins-Bold.ttf"),
    }
    for k, v in replacements.items():
        html = html.replace(k, str(v))

    # Guard the recurring wordmark-oversizing bug before we render. The template
    # is height-sized and can't trip this, but the check is cheap and protects
    # against a future template edit reaching for a width.
    try:
        from scripts.logo_guard import assert_logo_scale
    except ImportError:
        from logo_guard import assert_logo_scale
    assert_logo_scale(html)

    # Render via WeasyPrint
    try:
        from weasyprint import HTML
    except ImportError as e:
        raise RuntimeError(
            "WeasyPrint is required. Install with `pip install weasyprint --break-system-packages`."
        ) from e

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    HTML(string=html, base_url=str(SKILL_DIR)).write_pdf(str(output_path))

    # Self-check: exactly one page
    try:
        from pypdf import PdfReader
        n_pages = len(PdfReader(str(output_path)).pages)
        if n_pages != 1:
            raise RuntimeError(
                f"PDF rendered with {n_pages} pages; expected 1. "
                "Shorten the subtitle or value-prop bodies and retry."
            )
    except ImportError:
        # pypdf is optional for the self-check; don't fail if missing.
        pass

    return output_path


if __name__ == "__main__":
    # Smoke test — produces a sample PDF next to this script.
    out = build_one_pager(
        output_path=SKILL_DIR.parent / "atender-design-workspace" / "smoke-test.pdf",
        eyebrow="Introducing Atender",
        title="Customer operations,\nquietly handled.",
        subtitle_lead="Atender is an ",
        subtitle_accent="AI-powered customer operations company",
        subtitle_tail=" — we run the front line so your team can focus on the work only humans can do.",
        value_props=[
            ("Faster resolutions", "Customers get accurate answers in seconds, not hours — across every channel, around the clock."),
            ("Happier customers",  "A warmer tone, steadier follow-through, and fewer repeat contacts. CSAT climbs where it counts."),
            ("Lower cost to serve","Automate the repetitive 80%, keep judgment calls human, and watch cost per contact fall."),
        ],
        cta_lead="See Atender on your own traffic.",
        cta_support="Book a 20-minute walkthrough with our team.",
        cta_pill="hello@atender.ai · atender.ai/demo",
        footer_right="2026",
        palette="white",
    )
    print(f"Wrote {out}")
