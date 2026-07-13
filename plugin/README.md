# Atender design plugin (git-backed distribution)

This folder hosts the **`atender-design` Claude Code plugin** — the tested brand
builders (`build_pdf.py`, `build_pptx.py`, `build_html.py`), format references,
templates, brand tokens, logos, and the offline font fallback. It is the same
plugin previously installed from a hand-maintained *local* marketplace; hosting
it here gives it a real, versioned home so Claude Code and the desktop app can
install and update it from git.

## Install / update

The marketplace manifest lives at the **repo root** (`.claude-plugin/marketplace.json`),
so the whole repo is the marketplace:

```bash
claude plugin marketplace add atendergroup/atender-design-system
claude plugin install atender-design@atender
```

To pull a later fix, refresh the marketplace and update:

```bash
claude plugin marketplace update atender
claude plugin install atender-design@atender   # picks up the new version
```

In the **desktop app**, add the same marketplace and (re)install `atender-design`
from it so cowork loads this versioned copy instead of a stale one.

## Layout

```
.claude-plugin/marketplace.json     # marketplace manifest (repo root)
plugin/plugins/atender-design/      # the plugin itself
  .claude-plugin/plugin.json
  skills/atender-design/            # SKILL.md, scripts/, references/, templates/, assets/
```

## What's fixed in 0.1.1

The recurring **wide-wordmark banner**. The wordmark is ~7.5:1, so any
*width*-based sizing (including an implicit flex/grid stretch) blows it into a
full-page band. 0.1.1 states the height-only rule in `SKILL.md` and
`brand-tokens.json`, adds a bespoke/multi-page cover recipe to `references/pdf.md`,
and ships `scripts/logo_guard.py` (`assert_logo_scale(html)`) wired into the PDF
and HTML builders so a width-sized wordmark fails loudly instead of rendering.
