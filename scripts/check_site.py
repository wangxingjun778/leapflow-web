#!/usr/bin/env python3
"""Post-build checks for the LeapFlow documentation site (stdlib only).

1. Every internal ``href``/``src`` in the rendered HTML resolves to a file.
2. Every relative ``{{< card url=... >}}`` and Markdown link in ``content/``
   points at a page that was rendered.
3. Every English/Chinese content pair renders with the matching language,
   translation link, and diagram assets.
4. Content and published text assets contain no internal provenance or
   source-citation disclosures. No runtime checkout is required.

Usage: python3 scripts/check_site.py public --base-path /leapflow-web/
Exit status is non-zero when any problem is found.
"""
from __future__ import annotations

import argparse
import gzip
import re
import sys
import zlib
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXTERNAL = ("http://", "https://", "mailto:", "tel:")
SRC_HREF = re.compile(r"""^(href|src|poster|data)$""", re.I)
DISCLOSURES = {
    "source metadata shortcode": r"\{\{[<%]\s*(?:source|impl-field)\b",
    "implementation evidence footer": r"implementation (?:evidence|sources)",
    "internal wiki provenance": r"\b(?:repository wiki|architecture wiki|wiki v\d|temp_leapflow_wiki)\b",
    "internal section citation": r"\b(?:refer(?:ence)?\s+(?:from|form|to)\s+section|(?:wiki|internal document)\s+(?:section|chapter))\b|(?:内部文档|内部维基|内部\s*wiki)[^。\n]{0,40}(?:章节|第.{1,8}章)",
    "source baseline": r"\b(?:source snapshot|source baseline|committed.source.baseline)\b",
    "runtime source path": r"\bsrc/(?:leapflow|leapcalib|leapspace|benchmarks)(?:/|\b)",
    "implementation module path": r"\b(?:engine|hardware|learning|cli|robot|perception|storage|gateway)/[\w./-]+\.py\b",
    "internal test path": r"\btests/(?:[^\s<>\"']*/)*test_[\w.-]+\.py\b",
    "temporary provenance path": r"\btemp/(?:temp_leapflow_wiki|diag|dual-deploy|backup)/",
    "private local path": r"(?:/Users/|/home/)[\w.-]+/",
    "editorial attribution": r"(?:DeepMind[- ](?:inspired|style)|(?:editorial|writing|style|methodological) (?:references?|inspiration)|tinker-docs\.thinkingmachines\.ai|thinkingmachines\.ai/(?:blog|tinker)|deepmind\.google/blog/)",
}
DISCLOSURE_PATTERNS = {name: re.compile(pattern, re.I) for name, pattern in DISCLOSURES.items()}
SEARCH_DATA = {".pf_fragment", ".pf_meta", ".pf_index"}
PUBLISHED_TEXT = {".html", ".xml", ".svg", ".json", ".txt", ".css", ".js", ".map", ".webmanifest"} | SEARCH_DATA
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
SHORTCODE_URL = re.compile(r"""url=("([^"]*)"|([^\s>]+))""")


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    checked_links: int = 0
    checked_documents: int = 0
    checked_pairs: int = 0
    checked_figures: int = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []
        self.ids: set[str] = set()
        self.language = ""
        self.switches: list[str] = []
        self.images: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "html":
            self.language = values.get("lang") or ""
        if tag == "a" and "data-language-switch" in values and values.get("href"):
            self.switches.append(values["href"])
        if tag == "img" and values.get("src"):
            self.images.append(values["src"])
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


def collect(page: Path) -> LinkCollector:
    parser = LinkCollector()
    parser.feed(page.read_text(encoding="utf-8", errors="replace"))
    return parser


def check_html(site: Path, base: str, report: Report) -> None:
    pages = {page.resolve(): collect(page) for page in sorted(site.rglob("*.html"))}
    for page, parser in pages.items():
        for raw in parser.refs:
            if raw.startswith((*EXTERNAL, "//", "data:", "javascript:")) or raw == "#":
                continue
            path, fragment = strip_query(raw)
            if not path and not fragment:
                continue
            report.checked_links += 1
            if not path:
                target = page
            elif path.startswith("/"):
                target = resolve(site, path, base)
            else:
                target = (page.parent / path).resolve()
                if target.is_dir():
                    target = target / "index.html"
            if target is None or not target.exists():
                report.error(f"{page.relative_to(site.resolve())}: broken link {raw!r}")
            elif fragment and target.resolve() in pages:
                if unquote(fragment) not in pages[target.resolve()].ids:
                    report.error(f"{page.relative_to(site.resolve())}: missing anchor {raw!r}")
        for raw in parser.images:
            path, _ = strip_query(raw)
            filename = Path(path).name
            if "/diagrams/" not in path or not filename.startswith("leapflow-"):
                continue
            english = parser.language.lower().startswith("en")
            if english != filename.endswith(".en.svg"):
                report.error(f"{page.relative_to(site.resolve())}: wrong-language diagram {raw!r}")


def content_route(md: Path, content: Path) -> Path:
    """Map native Hugo translation names to their language-scoped page directory."""
    rel = md.relative_to(content)
    chinese = md.stem.endswith(".zh")
    stem = md.stem.removesuffix(".zh")
    route = rel.parent if stem in {"index", "_index"} else rel.parent / stem
    return Path("zh") / route if chinese else route


def check_bilingual(site: Path, base: str, content: Path, report: Report) -> None:
    for md in sorted(content.rglob("*.md")):
        chinese = md.stem.endswith(".zh")
        counterpart = md.with_name(md.stem.removesuffix(".zh") + ".md") if chinese else md.with_suffix(".zh.md")
        if not counterpart.exists():
            report.error(f"{md.relative_to(content)}: missing translation {counterpart.name}")
            continue
        page = site / content_route(md, content) / "index.html"
        if not page.exists():
            report.error(f"{md.relative_to(content)}: missing rendered page")
            continue
        parser = collect(page)
        expected_language = "zh-cn" if chinese else "en-us"
        if parser.language.lower() != expected_language:
            report.error(f"{md.relative_to(content)}: wrong HTML language {parser.language!r}")
        route = content_route(counterpart, content).as_posix().strip(".")
        expected_switch = base + (route + "/" if route else "")
        if expected_switch not in parser.switches:
            report.error(f"{md.relative_to(content)}: missing translation switch to {expected_switch}")
        if not chinese:
            report.checked_pairs += 1
    for figure in sorted((site / "diagrams").glob("leapflow-*.svg")):
        english = figure.stem.endswith(".en")
        counterpart = figure.with_name(figure.stem.removesuffix(".en") + ".svg") if english else figure.with_suffix(".en.svg")
        if not counterpart.exists():
            report.error(f"{figure.name}: missing diagram translation")
        try:
            root = ET.fromstring(figure.read_bytes())
        except (OSError, ET.ParseError) as exc:
            report.error(f"{figure.name}: invalid SVG: {exc}")
            continue
        visible = " ".join(root.itertext())
        has_chinese = bool(re.search(r"[\u3400-\u9fff]", visible))
        if english == has_chinese:
            report.error(f"{figure.name}: unexpected diagram text language")
        if root.tag != "{http://www.w3.org/2000/svg}svg" or any(
            node.tag.rsplit("}", 1)[-1] in {"script", "foreignObject"} for node in root.iter()
        ):
            report.error(f"{figure.name}: non-SVG or executable diagram")
        report.checked_figures += 1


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
            page_dir = site / content_route(md, content)
            target_dir = (page_dir / path).resolve()
            candidates = [target_dir / "index.html", target_dir.with_suffix(".html"), target_dir]
            if path.endswith("/"):
                candidates = [target_dir / "index.html"]
            if not any(c.exists() for c in candidates):
                report.error(f"{md.relative_to(content.parent)}: unresolved link {raw!r}")


def disclosure_matches(text: str, *, markup: bool = False) -> tuple[str, ...]:
    """Find disclosure categories in plain, escaped, or rendered text."""
    text = unquote(unescape(text)).replace("\\/", "/")
    visible = re.sub(r"<[^>]+>", " ", text) if markup else text
    normalized = re.sub(r"\s+", " ", visible)
    return tuple(name for name, pattern in DISCLOSURE_PATTERNS.items()
                 if pattern.search(text) or pattern.search(normalized))


def check_disclosures(content: Path, site: Path, report: Report) -> None:
    """Check pages, assets, and decoded search data for disclosure patterns."""
    if not content.is_dir():
        report.error(f"content directory not found: {content}")
        return
    documents = sorted(content.rglob("*.md")) + sorted(
        path for path in site.rglob("*") if path.is_file() and path.suffix in PUBLISHED_TEXT
    )
    for path in documents:
        report.checked_documents += 1
        root = content.parent if path.is_relative_to(content) else site.parent
        try:
            payload = path.read_bytes()
            if path.suffix in SEARCH_DATA and payload.startswith(b"\x1f\x8b"):
                payload = gzip.decompress(payload)
            text = payload.decode("utf-8", errors="replace")
        except (OSError, EOFError, zlib.error) as exc:
            report.error(f"{path.relative_to(root)}: unreadable publication asset: {exc}")
            continue
        for name in disclosure_matches(text, markup=path.suffix in {".html", ".xml"}):
            report.error(f"{path.relative_to(root)}: {name}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", type=Path, help="built site directory (public/)")
    ap.add_argument("--base-path", default="/", help="deployed base path, e.g. /leapflow-web/")
    ap.add_argument("--content", type=Path, default=Path("content"))
    args = ap.parse_args(argv)

    base = args.base_path if args.base_path.endswith("/") else args.base_path + "/"
    report = Report()
    if not (args.site / "index.html").exists():
        print(f"error: {args.site} does not look like a built site", file=sys.stderr)
        return 2
    check_html(args.site, base, report)
    check_content(args.site, base, args.content, report)
    check_bilingual(args.site, base, args.content, report)
    check_disclosures(args.content, args.site, report)

    for line in report.errors:
        print("error:", line)
    print(f"checked {report.checked_links} links, {report.checked_pairs} bilingual page pairs, "
          f"{report.checked_figures} diagrams, and {report.checked_documents} documents/assets for disclosures; "
          f"{len(report.errors)} problem(s)")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
