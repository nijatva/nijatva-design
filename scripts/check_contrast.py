#!/usr/bin/env python3
"""Fail the build if a token pair drops below the contrast it needs.

    python3 scripts/check_contrast.py            # check tokens/tokens.json
    python3 scripts/check_contrast.py --json     # machine-readable

WCAG AA: 4.5:1 for body text, 3:1 for large text and for icons. Every accent here is used as
text and as a fill, so the bar is 4.5:1 for both.

Exit 0 clean, 1 a pair below the bar, 2 a malformed token file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "tokens" / "tokens.json"

BODY = 4.5
LARGE = 3.0


def _channel(c: int) -> float:
    c = c / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"not a 6-digit hex colour: {hex_colour}")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def ratio(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


def main() -> int:
    if not TOKENS.is_file():
        print(f"check_contrast: no {TOKENS}", file=sys.stderr)
        return 2
    try:
        data = json.loads(TOKENS.read_text())
    except Exception as exc:
        print(f"check_contrast: tokens.json is not valid JSON ({exc})", file=sys.stderr)
        return 2

    failures: list[dict] = []
    checked = 0

    def check(label: str, fg: str, bg: str, minimum: float) -> None:
        nonlocal checked
        checked += 1
        value = ratio(fg, bg)
        if value < minimum:
            failures.append({"pair": label, "fg": fg, "bg": bg, "ratio": value, "needs": minimum})

    themes = ("amoled", "dark", "light")

    # Text on the page and on a surface.
    for theme in themes:
        bg = data["color"]["bg"][theme]
        surface = data["color"]["surface"][theme]
        for key in ("text", "textMuted"):
            check(f"{key} on bg ({theme})", data["color"][key][theme], bg, BODY)
            check(f"{key} on surface ({theme})", data["color"][key][theme], surface, BODY)

    # Every accent: as text on the page, and as a fill with its own text on top.
    for name, accent in data.get("accentSet", {}).items():
        for theme in themes:
            check(f"{name} as text ({theme})", accent["fill"][theme], data["color"]["bg"][theme], BODY)
        for theme in themes:
            check(f"{name} fill, {accent['onFill'][theme]} on top ({theme})",
                  accent["onFill"][theme], accent["fill"][theme], BODY)

    # Deliberately not checked: the 1px divider (`border`). WCAG 1.4.11's 3:1 applies to
    # UI components and meaningful graphics, not to a decorative separator, and a separator
    # that meets 3:1 stops reading as a separator on an AMOLED screen.

    if "--json" in sys.argv:
        print(json.dumps({"checked": checked, "failures": failures}, indent=2))
    else:
        for f in failures:
            print(f"::error::{f['pair']}: {f['ratio']}:1, needs {f['needs']}:1")
        print(f"check_contrast: {checked} pairs checked, {len(failures)} below the bar")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
