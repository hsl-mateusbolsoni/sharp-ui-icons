"""Generate the preview sheets used in the README.

previews/<set>.svg   every icon of a set in the outline style, with its name
previews/banner.svg  a strip of icons in all three styles

Usage: python3 scripts/previews.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons" / "sharp"   # previews show the default corner
OUT = ROOT / "previews"
SETS = ["core", "healthcare", "logistics", "finance", "commerce", "education",
        "people-hr", "transportation", "groceries", "tourism", "real-estate", "energy", "legal",
        "construction", "cybersecurity", "restaurants", "automotive", "sports", "smart-home", "insurance", "manufacturing", "agriculture", "media", "gaming", "marketing", "cloud", "ai", "science", "government", "telecom", "aviation", "maritime", "beauty", "pets", "environment", "family", "events", "music", "photo", "nonprofit", "primitives"]
INK = "#1c1c1c"


def inner(path):
    t = path.read_text()
    return t.split(">", 1)[1].rsplit("</svg>", 1)[0]


def icon(set_, style, name, x, y, size):
    s = size / 24
    return f'<g transform="translate({x} {y}) scale({s})" fill="{INK}">{inner(ICONS / set_ / style / f"{name}.svg")}</g>'


def sheet(set_, names):
    cols, cell, size = 10, 96, 32
    rows = (len(names) + cols - 1) // cols
    w, h = cols * cell, rows * cell
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             f'<rect width="{w}" height="{h}" fill="#fff"/>']
    for i, n in enumerate(names):
        x, y = (i % cols) * cell, (i // cols) * cell
        parts.append(icon(set_, "outline", n, x + (cell - size) / 2, y + 18, size))
        label = n if len(n) <= 16 else n[:15] + "…"
        parts.append(f'<text x="{x + cell / 2}" y="{y + 76}" font-family="system-ui, -apple-system, sans-serif" '
                     f'font-size="10" fill="#666" text-anchor="middle">{label}</text>')
    parts.append("</svg>")
    (OUT / f"{set_}.svg").write_text("".join(parts))


def banner(meta):
    picks = ["dashboard", "search", "calendar", "lock", "stethoscope", "delivery-truck", "wallet",
             "shopping-cart", "graduation-cap", "briefcase", "train", "grocery-basket", "passport"]
    size, gap = 40, 24
    w = len(picks) * (size + gap) + gap
    h = 3 * (size + gap) + gap
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             f'<rect width="{w}" height="{h}" fill="#fff"/>']
    for r, style in enumerate(("outline", "filled", "duotone")):
        for c, n in enumerate(picks):
            parts.append(icon(meta[n]["set"], style, n, gap + c * (size + gap), gap + r * (size + gap), size))
    parts.append("</svg>")
    (OUT / "banner.svg").write_text("".join(parts))


def main():
    meta = json.loads((ROOT / "metadata.json").read_text())
    OUT.mkdir(exist_ok=True)
    for s in SETS:
        sheet(s, sorted(n for n, v in meta.items() if v["set"] == s))
    banner(meta)
    print("previews written:", len(SETS) + 1)


if __name__ == "__main__":
    main()
