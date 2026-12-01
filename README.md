# leapflow-web

Source-backed documentation for [LeapFlow](https://github.com/modelscope/leapflow), built with [HugoBlox](https://hugoblox.com) and published to GitHub Pages.

## Structure

| Path | Content |
|---|---|
| `content/_index.md` | Landing page |
| `content/docs/` | Quick start, user guide, architecture, hardware, extending, reference, recipes |
| `content/community/` | Where to report issues and what a good contribution looks like |
| `data/implementation.yaml` | The LeapFlow version and revision every `source` footer links to |
| `layouts/shortcodes/source.html` | Implementation-evidence footer; links to the pinned revision |
| `layouts/shortcodes/diagram.html` | Figure wrapper for `static/diagrams/*.svg` |
| `scripts/check_site.py` | Post-build link and source-citation check (stdlib only) |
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

- Every page ends with a `{{</* source */>}}` footer listing the files that own its claims. When the LeapFlow snapshot moves, update `data/implementation.yaml` and rebuild; the footers re-point automatically.
- `scripts/check_site.py --source-root ../leapflow` verifies that every cited path exists in a LeapFlow checkout and refuses `temp/` paths.
- Hardware pages are board-neutral: host, network, and serial details belong in device declarations, not in documentation.
