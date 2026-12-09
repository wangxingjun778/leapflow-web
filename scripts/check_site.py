#!/usr/bin/env python3
"""Post-build checks for the LeapFlow documentation site (stdlib only).

1. Every internal ``href``/``src`` in the rendered HTML resolves to a file.
2. Every relative ``{{< card url=... >}}`` and Markdown link in ``content/``
   points at a page that was rendered.
3. Every path cited in a ``{{< source ... >}}`` footer exists in the LeapFlow
   checkout and its pinned Git revision, so uncommitted files cannot validate
   a broken source link.

Usage: python3 scripts/check_site.py public --base-path /leapflow-web/
                                  [--source-root ../leapflow]
Exit status is non-zero when any problem is found.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXTERNAL = ("http://", "https://", "mailto:", "tel:")
SRC_HREF = re.compile(r"""^(href|src|poster|data)$""", re.I)
SOURCE = re.compile(r"\{\{<\s*source\s+(.*?)>\}\}", re.S)
QUOTED = re.compile(r'"([^"]+)"')
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
SHORTCODE_URL = re.compile(r"""url=("([^"]*)"|([^\s>]+))""")


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    checked_links: int = 0
    checked_sources: int = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if value and SRC_HREF.match(name):
                self.refs.append(value)


def strip_query(ref: str) -> tuple[str, str]:
    parts = urlsplit(ref)
    return unquote(parts.path), parts.fragment


def resolve(site: Path, path: str, base: str) -> Path | None:
    """Map a URL path to a file under the built site."""
    if not path.startswith("/"):
        return None  # resolved relative to the page; handled by caller with page dir
    rel = path[len(base):] if base != "/" and path.startswith(base) else path.lstrip("/")
    if rel == "":
        return site / "index.html"
    candidate = site / rel
    if candidate.is_dir():
        return candidate / "index.html"
    if candidate.suffix == "":
        return candidate / "index.html"
    return candidate


def check_html(site: Path, base: str, report: Report) -> None:
    for page in sorted(site.rglob("*.html")):
        parser = LinkCollector()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        for raw in parser.refs:
            if raw.startswith(("#", *EXTERNAL)):
                continue
            path, _ = strip_query(raw)
            if path == "":
                continue
            report.checked_links += 1
            if path.startswith("/"):
                target = resolve(site, path, base)
            else:
                target = (page.parent / path).resolve()
                if target.is_dir():
                    target = target / "index.html"
            if target is None or not target.exists():
                report.error(f"{page.relative_to(site)}: broken link {raw!r}")


def check_content(site: Path, base: str, content: Path, report: Report) -> None:
    for md in sorted(content.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        refs: list[str] = []
        for match in SHORTCODE_URL.finditer(text):
            refs.append(match.group(2) or match.group(3) or "")
        for match in MD_LINK.finditer(text):
            refs.append(match.group(1))
        for raw in refs:
            if raw.startswith(("#", "/", *EXTERNAL, "mailto:")) or "{{" in raw:
                continue
            path, _ = strip_query(raw)
            if path == "":
                continue
            report.checked_links += 1
            # Hugo renders `foo.md` at `foo/index.html`; `_index.md` and leaf-bundle
            # `index.md` render at `./index.html`. Relative links resolve from the page URL.
            rel = md.relative_to(content)
            page_dir = site / rel.parent if md.stem in ("_index", "index") else site / rel.parent / md.stem
            target_dir = (page_dir / path).resolve()
            candidates = [target_dir / "index.html", target_dir.with_suffix(".html"), target_dir]
            if path.endswith("/"):
                candidates = [target_dir / "index.html"]
            if not any(c.exists() for c in candidates):
                report.error(f"{md.relative_to(content.parent)}: unresolved link {raw!r}")


def check_sources(content: Path, source_root: Path, report: Report, implementation: Path) -> None:
    """Verify citations against both the checkout and the linked commit."""
    try:
        metadata = implementation.read_text(encoding="utf-8")
    except OSError as exc:
        report.error(f"cannot read implementation baseline: {exc}")
        return
    match = re.search(r"""(?m)^revision:\s*(["']?)([0-9a-f]{40})\1\s*(?:#.*)?$""", metadata)
    if match is None:
        report.error(f"{implementation}: revision must be a full Git commit hash")
        return
    revision = match.group(2)
    try:
        result = subprocess.run(
            ["git", "-C", str(source_root), "ls-tree", "-r", "-t", "--name-only", revision],
            check=True, capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        report.error(f"cannot inspect pinned source revision {revision}: {exc}")
        return
    committed_paths = set(result.stdout.splitlines())
    for md in sorted(content.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        for match in SOURCE.finditer(text):
            for cited in QUOTED.findall(match.group(1)):
                if cited.startswith("temp/"):
                    report.error(f"{md.relative_to(content.parent)}: cites {cited!r} (temporary path)")
                    continue
                report.checked_sources += 1
                if not (source_root / cited).exists():
                    report.error(f"{md.relative_to(content.parent)}: source not found {cited!r}")
                if cited.rstrip("/") not in committed_paths:
                    report.error(f"{md.relative_to(content.parent)}: source absent at {revision}: {cited!r}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", type=Path, help="built site directory (public/)")
    ap.add_argument("--base-path", default="/", help="deployed base path, e.g. /leapflow-web/")
    ap.add_argument("--content", type=Path, default=Path("content"))
    ap.add_argument("--source-root", type=Path, default=Path("../leapflow"),
                    help="LeapFlow checkout for source footers; skipped when absent")
    ap.add_argument("--implementation", type=Path, default=Path("data/implementation.yaml"),
                    help="metadata containing the committed source revision")
    args = ap.parse_args(argv)

    base = args.base_path if args.base_path.endswith("/") else args.base_path + "/"
    report = Report()
    if not (args.site / "index.html").exists():
        print(f"error: {args.site} does not look like a built site", file=sys.stderr)
        return 2
    check_html(args.site, base, report)
    check_content(args.site, base, args.content, report)
    if args.source_root.is_dir():
        check_sources(args.content, args.source_root, report, args.implementation)
    else:
        print(f"note: source root {args.source_root} not found; skipping source footer check")

    for line in report.errors:
        print("error:", line)
    print(f"checked {report.checked_links} links and {report.checked_sources} source citations; "
          f"{len(report.errors)} problem(s)")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
