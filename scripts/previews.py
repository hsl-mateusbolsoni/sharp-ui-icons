"""Generate the preview sheets used in the README.

previews/<set>.svg   every icon of a set in the outline style, with its name
previews/banner.svg  four icons in every style (rows) and corner (column groups);
                     banner-dark.svg is the same for dark themes

Usage: python3 scripts/previews.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons" / "sharp"   # set sheets show the default corner
OUT = ROOT / "previews"
SETS = ["core", "healthcare", "logistics", "finance", "commerce", "education",
        "people-hr", "transportation", "groceries", "tourism", "real-estate", "energy", "legal",
        "construction", "cybersecurity", "restaurants", "automotive", "sports", "smart-home", "insurance", "manufacturing", "agriculture", "media", "gaming", "marketing", "cloud", "ai", "science", "government", "telecom", "aviation", "maritime", "beauty", "pets", "environment", "family", "events", "music", "photo", "nonprofit", "primitives"]
INK = "#1c1c1c"
# Set sheets follow the viewer's colour scheme; the banner ships as two files
# so the README can pick one with <picture> and GitHub's theme.
SCHEME = ("<style>.bg{fill:#fff}.ink{fill:#1c1c1c}.lbl{fill:#666}"
          "@media (prefers-color-scheme: dark){.bg{fill:#0d1117}.ink{fill:#e6edf3}.lbl{fill:#9198a1}}</style>")


def inner(path):
    t = path.read_text()
    return t.split(">", 1)[1].rsplit("</svg>", 1)[0]


def icon(set_, style, name, x, y, size, corner="sharp", fill=None):
    s = size / 24
    paint = f'fill="{fill}"' if fill else 'class="ink"'
    src = ROOT / "icons" / corner / set_ / style / f"{name}.svg"
    return f'<g transform="translate({x} {y}) scale({s})" {paint}>{inner(src)}</g>'


def sheet(set_, names):
    cols, cell, size = 8, 120, 32
    rows = (len(names) + cols - 1) // cols
    w, h = cols * cell, rows * cell
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             SCHEME, f'<rect class="bg" width="{w}" height="{h}"/>']
    for i, n in enumerate(names):
        x, y = (i % cols) * cell, (i // cols) * cell
        parts.append(icon(set_, "outline", n, x + (cell - size) / 2, y + 22, size))
        lines = [n]
        if len(n) > 19:   # wrap long names at a hyphen so the whole name stays readable
            cut = max(i for i, ch in enumerate(n) if ch == "-" and i <= 19)
            lines = [n[:cut + 1], n[cut + 1:]]
        spans = "".join(f'<tspan x="{x + cell / 2}" dy="{0 if k == 0 else 13}">{t}</tspan>'
                        for k, t in enumerate(lines))
        parts.append(f'<text y="{y + 84}" font-family="system-ui, -apple-system, sans-serif" '
                     f'font-size="11" class="lbl" text-anchor="middle">{spans}</text>')
    parts.append("</svg>")
    (OUT / f"{set_}.svg").write_text("".join(parts))


def banner(meta, ink, label, name):
    picks = ["calendar", "chat", "folder", "credit-card"]
    corners = ("sharp", "soft", "round")
    size, gap, group, top = 40, 20, 48, 44
    gw = len(picks) * size + (len(picks) - 1) * gap
    w = 3 * gw + 2 * group + 2 * 24
    h = top + 3 * size + 2 * gap + 24
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for g, corner in enumerate(corners):
        gx = 24 + g * (gw + group)
        parts.append(f'<text x="{gx}" y="26" font-family="system-ui, -apple-system, sans-serif" '
                     f'font-size="14" fill="{label}">{corner.capitalize()}</text>')
        for r, style in enumerate(("outline", "filled", "duotone")):
            for c, n in enumerate(picks):
                parts.append(icon(meta[n]["set"], style, n, gx + c * (size + gap),
                                  top + r * (size + gap), size, corner, ink))
    parts.append("</svg>")
    (OUT / name).write_text("".join(parts))


def main():
    meta = json.loads((ROOT / "metadata.json").read_text())
    OUT.mkdir(exist_ok=True)
    for s in SETS:
        sheet(s, sorted(n for n, v in meta.items() if v["set"] == s))
    banner(meta, INK, "#666", "banner.svg")
    banner(meta, "#e6edf3", "#9198a1", "banner-dark.svg")
    print("previews written:", len(SETS) + 2)


if __name__ == "__main__":
    main()
