"""Build an Atender-branded HTML landing page from the bundled template.

Usage:

    from scripts.build_html import build_landing

    html = build_landing(
        title="Atender — Customer operations, quietly handled.",
        eyebrow="Introducing Atender",
        headline_lead="Customer operations, ",
        headline_accent="quietly handled.",
        subtitle="We run the front line so your team can focus on the work "
                 "only humans can do.",
        cta_primary_label="Book a 20-minute demo",
        cta_primary_url="https://atender.ai/demo",
        cta_secondary_label="See how it works",
        cta_secondary_url="https://atender.ai/how",
        nav_items=[("Product","#"),("Customers","#"),("Pricing","#"),("Docs","#")],
        signin_label="Sign in",
        signin_url="https://atender.ai/signin",
        value_props=[
            ("Faster resolutions",  "Accurate answers in seconds, not hours, across every channel."),
            ("Happier customers",   "A warmer tone, steadier follow-through, fewer repeat contacts."),
            ("Lower cost to serve", "Automate the repetitive 80%, keep the judgment calls human."),
        ],
        palette="white",
        accent="coral",
    )
    Path("landing.html").write_text(html)

Palette/accent rules mirror the PDF and deck builders:
  palette="white" (default) or "ink" — never a lime surface.
  accent="coral" (default), "peach", "pink", or "lime".
  accent="lime" requires palette="ink" AND no primary CTA on the page
  (the lime CTA button would otherwise compete with the lime accent).
"""
from __future__ import annotations

import base64
from pathlib import Path
from typing import Iterable

SKILL_DIR = Path(__file__).resolve().parent.parent
LOGO_DIR  = SKILL_DIR / "assets" / "logos"
TEMPLATE  = SKILL_DIR / "templates" / "html-landing.html"

# Mirrors build_pdf.PALETTES, plus HTML-only keys (muted text, rule color, hero slot bg).
PALETTES = {
    "white": {
        "background":     "#FFFFFF",
        "logo":           "wordmark-dark",
        "text_color":     "#171921",
        "text_muted":     "#6B6D75",
        "rule_color":     "#E4E5E8",
        "hero_visual_bg": "#FAFAF7",
    },
    "ink": {
        "background":     "#171921",
        "logo":           "wordmark-white",    # off-white, matches the deck rule
        "text_color":     "#FAFAF7",
        "text_muted":     "#A8A9AD",
        "rule_color":     "#2E303A",
        "hero_visual_bg": "#20222B",
    },
}

ACCENTS = {
    "coral": "#E9623D",
    "peach": "#F2986C",
    "pink":  "#E997AF",
    "lime":  "#DEE57C",
}


def _data_uri(path: Path, mime: str) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def _escape(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def build_landing(
    title: str,
    headline_lead: str,
    cta_primary_label: str,
    cta_primary_url: str,
    subtitle: str = "",
    eyebrow: str = "",
    headline_accent: str = "",
    headline_tail: str = "",
    cta_secondary_label: str = "",
    cta_secondary_url: str = "",
    nav_items: Iterable[tuple[str, str]] | None = None,
    signin_label: str = "Sign in",
    signin_url: str = "#",
    value_props: Iterable[tuple[str, str]] | None = None,
    hero_visual_label: str = "Product preview",
    footer_left: str = "© 2026 Atender",
    footer_right: str = "hello@atender.ai",
    palette: str = "white",
    accent: str = "coral",
) -> str:
    """Render the Atender landing page HTML and return it as a string.

    The headline can contain an inline accent phrase: pass `headline_lead` +
    `headline_accent` + `headline_tail` to get "Lead {accent-colored phrase} tail."
    If you only need a plain headline, pass it as `headline_lead`.
    """
    if palette not in PALETTES:
        raise ValueError(f"palette must be one of {list(PALETTES)}, got {palette!r}")
    if accent not in ACCENTS:
        raise ValueError(f"accent must be one of {list(ACCENTS)}, got {accent!r}")
    if accent == "lime" and palette == "white":
        raise ValueError(
            "accent='lime' doesn't work on palette='white' — lime has too little "
            "contrast on white to read as a confident accent. Use 'coral' or 'peach'."
        )
    if accent == "lime" and cta_primary_label:
        raise ValueError(
            "accent='lime' cannot be used when a primary CTA is set — the CTA "
            "button is lime, so the accent and CTA would compete. Drop the CTA "
            "or switch to accent='coral' / 'peach'."
        )

    pal = PALETTES[palette]

    # Logo — base64-embed so the output is a single self-contained .html file.
    logo_hires = LOGO_DIR / f"{pal['logo']}-hires.png"
    logo_std   = LOGO_DIR / f"{pal['logo']}.png"
    logo_path  = logo_hires if logo_hires.exists() else logo_std
    logo_uri   = _data_uri(logo_path, "image/png")

    # Headline HTML: lead + optional accent span + tail.
    headline_parts = [_escape(headline_lead)]
    if headline_accent:
        headline_parts.append(
            f'<span style="color: var(--accent);">{_escape(headline_accent)}</span>'
        )
    if headline_tail:
        headline_parts.append(_escape(headline_tail))
    headline_html = "".join(headline_parts)

    # Eyebrow
    eyebrow_html = (
        f'<div class="eyebrow">{_escape(eyebrow)}</div>' if eyebrow else ""
    )

    # Nav items
    if nav_items:
        nav_items_html = "".join(
            f'<li><a href="{_escape(url)}">{_escape(label)}</a></li>'
            for label, url in nav_items
        )
    else:
        nav_items_html = ""

    # Secondary CTA (optional "See how it works" link next to the button)
    if cta_secondary_label:
        cta_secondary_html = (
            f'<a class="btn-secondary" href="{_escape(cta_secondary_url)}">'
            f'{_escape(cta_secondary_label)} →</a>'
        )
    else:
        cta_secondary_html = ""

    # Value props strip (optional)
    if value_props:
        vps = list(value_props)
        if len(vps) != 3:
            raise ValueError(f"value_props must be exactly 3 items, got {len(vps)}")
        parts = ['<section class="value-props">']
        for i, (vp_title, vp_body) in enumerate(vps):
            parts.append(
                f'<div class="vp">'
                f'<div class="num">0{i+1}</div>'
                f'<h3>{_escape(vp_title)}</h3>'
                f'<p>{_escape(vp_body)}</p>'
                f'</div>'
            )
        parts.append('</section>')
        value_props_html = "".join(parts)
    else:
        value_props_html = ""

    # Substitute into the template.
    html = TEMPLATE.read_text()
    replacements = {
        "{{ title }}":               _escape(title),
        "{{ background }}":          pal["background"],
        "{{ text_color }}":          pal["text_color"],
        "{{ text_muted }}":          pal["text_muted"],
        "{{ accent_color }}":        ACCENTS[accent],
        "{{ rule_color }}":          pal["rule_color"],
        "{{ hero_visual_bg }}":      pal["hero_visual_bg"],
        "{{ logo_data_uri }}":       logo_uri,
        "{{ nav_items_html }}":      nav_items_html,
        "{{ signin_url }}":          _escape(signin_url),
        "{{ signin_label }}":        _escape(signin_label),
        "{{ eyebrow_html }}":        eyebrow_html,
        "{{ headline_html }}":       headline_html,
        "{{ subtitle }}":            _escape(subtitle),
        "{{ cta_primary_url }}":     _escape(cta_primary_url),
        "{{ cta_primary_label }}":   _escape(cta_primary_label),
        "{{ cta_secondary_html }}":  cta_secondary_html,
        "{{ hero_visual_label }}":   _escape(hero_visual_label),
        "{{ value_props_html }}":    value_props_html,
        "{{ footer_left }}":         _escape(footer_left),
        "{{ footer_right }}":        _escape(footer_right),
    }
    for k, v in replacements.items():
        html = html.replace(k, v)

    # Guard the recurring wordmark-oversizing bug before returning the HTML.
    try:
        from scripts.logo_guard import assert_logo_scale
    except ImportError:
        from logo_guard import assert_logo_scale
    assert_logo_scale(html)

    return html


if __name__ == "__main__":
    # Smoke test — produce sample landing pages for both palettes.
    import sys
    out_dir = SKILL_DIR.parent / "atender-design-workspace"
    out_dir.mkdir(exist_ok=True)

    common = dict(
        title="Atender — Customer operations, quietly handled.",
        eyebrow="Introducing Atender",
        headline_lead="Customer operations,\n",
        headline_accent="quietly handled.",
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
            ("Faster resolutions",  "Accurate answers in seconds, not hours, across every channel."),
            ("Happier customers",   "A warmer tone, steadier follow-through, fewer repeat contacts."),
            ("Lower cost to serve", "Automate the repetitive 80%, keep the judgment calls human."),
        ],
        hero_visual_label="Product preview",
        footer_left="© 2026 Atender",
        footer_right="hello@atender.ai",
    )

    (out_dir / "smoke-landing-white-coral.html").write_text(
        build_landing(**common, palette="white", accent="coral"))
    (out_dir / "smoke-landing-ink-coral.html").write_text(
        build_landing(**common, palette="ink", accent="coral"))
    print("Wrote:")
    print(f"  {out_dir / 'smoke-landing-white-coral.html'}")
    print(f"  {out_dir / 'smoke-landing-ink-coral.html'}")
