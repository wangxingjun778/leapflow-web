#!/usr/bin/env python3
"""Import the selected bilingual SVG pairs into the site's static assets."""
from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

FIGURES = (
    "system-architecture", "system-lite", "signal-model", "signal-flow",
    "hardware-stack", "hardware-access", "write-gate", "device-onboarding",
    "ooda-loops", "learn-evolve",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="directory containing the SVG pairs")
    args = parser.parse_args()
    target = Path(__file__).resolve().parents[1] / "static" / "diagrams"
    pending: dict[str, bytes] = {}
    for name in FIGURES:
        for suffix in ("", ".en"):
            filename = f"leapflow-{name}{suffix}.svg"
            payload = (args.source / filename).read_bytes()
            root = ET.fromstring(payload)
            if root.tag != "{http://www.w3.org/2000/svg}svg":
                raise ValueError(f"Not an SVG: {filename}")
            text = payload.decode("utf-8")
            if any(value in text for value in ("/Users/", "temp_leapflow_wiki", "<script", "<foreignObject")):
                raise ValueError(f"Non-public or executable SVG: {filename}")
            pending[filename] = payload
    target.mkdir(parents=True, exist_ok=True)
    for filename, payload in pending.items():
        (target / filename).write_bytes(payload)
    print(f"Imported {len(pending)} SVGs ({len(FIGURES)} language pairs)")


if __name__ == "__main__":
    main()
