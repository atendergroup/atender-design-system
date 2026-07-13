"""Guard against the recurring Atender wordmark oversizing bug.

The wordmark is 7.49:1 (4476 x 599). Any *width*-based sizing turns it into a
full-page band — proportionally, un-skewed, and completely wrong. It passes the
"never stretch" rule precisely because it isn't stretched; oversizing is a
separate error, and this is the check for it.

Call `assert_logo_scale(html)` on any hand-written HTML before rendering it to
PDF/HTML. Or lint a file from the shell:

    python scripts/logo_guard.py path/to/cover.html
"""
from __future__ import annotations

import re

# An <img> that is the Atender wordmark/logo — identified by class, alt text, or
# src filename. (The logo is usually embedded as a data: URI, so `class="logo"`
# and `alt="Atender"` are the reliable markers — the bundled templates and the
# pdf.md cover recipe both set them for exactly this reason.)
_LOGO_IMG = re.compile(
    r"<img\b[^>]*"
    r"(?:"
    r'class\s*=\s*["\'][^"\']*(?:logo|wordmark)'
    r'|alt\s*=\s*["\'][^"\']*(?:atender|logo|wordmark)'
    r'|src\s*=\s*["\'][^"\']*(?:logo|wordmark)'
    r")[^>]*>",
    re.I | re.S,
)

# CSS rule whose selector targets the logo/wordmark. The `(?![-\w])` stops
# `.logo-caption` (a text element) from matching `.logo`.
_CSS_LOGO_RULE = re.compile(
    r"([^{}]*(?:\.logo|\.wordmark)(?![-\w])[^{}]*)\{([^}]*)\}",
    re.I | re.S,
)

# A width declaration that actually SIZES the element. Excludes:
#   - `max-width` / `min-width`   (the leading `-` fails the look-behind)
#   - `width: auto`               (the negative look-ahead; whitespace lives
#                                  inside it so `\s*` can't backtrack the
#                                  look-ahead to before the space)
# Matches `width: 100%`, `width:60%`, `width = 600`, `width: 8in`, etc.
_WIDTH_DECL = re.compile(r"(?<![-\w])width\s*[:=](?!\s*auto\b)", re.I)


def find_offenders(html: str) -> list[str]:
    """Return a list of offending declarations (empty if the HTML is clean)."""
    offenders: list[str] = []

    for tag in _LOGO_IMG.findall(html):
        if _WIDTH_DECL.search(tag):
            offenders.append(" ".join(tag.split())[:140])

    for selector, body in _CSS_LOGO_RULE.findall(html):
        if _WIDTH_DECL.search(body):
            rule = " ".join((selector + "{" + body + "}").split())
            offenders.append(rule[:140])

    return offenders


def assert_logo_scale(html: str) -> None:
    """Raise ValueError if the Atender wordmark is sized by width anywhere."""
    offenders = find_offenders(html)
    if offenders:
        raise ValueError(
            "Atender wordmark is sized by WIDTH — this is THE recurring brand bug.\n"
            "The wordmark is 7.49:1; a width-based size renders it as a full-page "
            "band. It is proportional and un-skewed, so it passes 'never stretch' "
            "— and it is still wrong.\n"
            "Fix: size by height only  ->  height: 32px; width: auto; "
            "(40px on a cover, never above 48px; max-width: 300px is a fine safety "
            "belt).\n"
            "For a big cover moment use the emblem, not an enlarged wordmark.\n"
            "Offending declarations:\n  - " + "\n  - ".join(offenders)
        )


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("usage: python logo_guard.py <file.html>", file=sys.stderr)
        raise SystemExit(2)

    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    try:
        assert_logo_scale(text)
    except ValueError as exc:
        print(f"FAIL {sys.argv[1]}\n{exc}", file=sys.stderr)
        raise SystemExit(1)
    print(f"OK   {sys.argv[1]} — wordmark is height-sized")
