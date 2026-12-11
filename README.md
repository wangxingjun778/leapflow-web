# leapflow-web

Public documentation for [LeapFlow](https://github.com/modelscope/leapflow), built with [HugoBlox](https://hugoblox.com) and published to GitHub Pages.

## Structure

| Path | Content |
|---|---|
| `content/_index.md` | Landing page |
| `content/docs/` | Quick start, user guide, architecture, hardware, extending, reference, recipes |
| `content/community/` | Where to report issues and what a good contribution looks like |
| `layouts/shortcodes/diagram.html` | Figure wrapper for named SVG diagrams or explicit static image paths |
| `scripts/check_site.py` | Post-build link and disclosure-regression checks (stdlib only) |
| `.github/workflows/` | Build on PR, deploy to GitHub Pages on push to `main` |

## Build locally

Requirements: Hugo extended 0.154.5, Go 1.23, pnpm 10, Python 3.

```bash
pnpm install --frozen-lockfile
pnpm run dev      # local server
pnpm run build    # hugo --minify, pagefind, link check
```

Run the build from the repository root; Tailwind resolves `tailwindcss` from the current directory.

## Keeping the docs honest

- Guides describe prerequisites, supported interfaces, expected outcomes, and limitations. Illustrative examples are distinguished from measured results.
- Public pages omit internal provenance, source-file citations, private local paths, and editorial attribution.
- `scripts/check_site.py` checks links and disclosure patterns in authored pages and published assets, including feeds, metadata, SVGs, JavaScript, source maps, and decoded Pagefind data. It runs without a runtime checkout; it complements editorial review rather than guaranteeing exhaustive redaction.
- Inspect incremental output for stale pages and search fragments before publication. A successful rebuild does not necessarily remove artifacts whose filenames have changed.
- Hardware examples distinguish read-only observation, declaration verification, commissioning, and governed actuation.
