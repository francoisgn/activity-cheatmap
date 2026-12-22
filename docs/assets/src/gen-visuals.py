#!/usr/bin/env python3
"""Writes the sources of the README banner and of the GitHub social preview.

    docs/assets/header.svg           README banner (rendered to header.png, 2560 x 720)
    docs/assets/social-preview.html  social preview (rendered to social-preview.png, 1280 x 640)

One drawing, two layouts: a year of contribution graph on which the tool has
written a word. The lit cells are not drawn by hand: they come from the real
`text` pattern of the package (PATTERN below), on the grid of a real year, so
the picture is what `python3 -m cheatmap -p 2025 -P text -o "text=HELLO ♥"`
previews. The faint cells stand for the activity already on a profile, which
a plan ignores: a fixed pseudo-random scatter, the same at every run, kept one
cell away from the drawing so that the word stays readable.

Standard library only. Run it through render-visuals.sh, which also exports the PNGs.
"""

from __future__ import annotations

import base64
import sys
from html import escape
from pathlib import Path

SRC = Path(__file__).resolve().parent
ASSETS = SRC.parent
sys.path.insert(0, str(ASSETS.parent.parent))

from cheatmap import patterns  # noqa: E402
from cheatmap.periods import parse_period  # noqa: E402

NAME = "activity-cheatmap"
PERIOD = "2025"
PATTERN = ("text", {"text": "HELLO ♥"})

# Palette: a dark card that reads on a light and on a dark page.
BG = "#0d1117"
EDGE = "#30363d"
INK = "#f0f6fc"
SOFT = "#9da7b3"
FAINT = "#6e7681"
GREEN = "#3fb950"
LEVELS = ("#161b22", "#0e4429", "#006d32", "#26a641", "#39d353")

PITCH = 21  # one cell and its gap
CELL = 17
MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def font_face() -> str:
    data = base64.b64encode((SRC / "JetBrainsMono-latin.woff2").read_bytes()).decode("ascii")
    return f'@font-face{{font-family:"JBM";font-weight:100 800;src:url(data:font/woff2;base64,{data}) format("woff2")}}'


def year_levels() -> tuple[dict[tuple[int, int], int], list[tuple[int, str]]]:
    """Level of every day of the year by (col, row), and the column where each month starts."""
    period = parse_period(PERIOD)
    cell = patterns.build(PATTERN[0], dict(PATTERN[1]), period.cols)
    days = [(period.cell(day), day) for day in period.days()]
    drawn = {where for where, _ in days if cell(*where)}
    state = 20250101  # fixed seed: the scatter of existing activity never changes
    levels: dict[tuple[int, int], int] = {}
    months: list[tuple[int, str]] = []
    for (col, row), day in days:
        level = cell(col, row)
        state = (state * 1103515245 + 12345) % 2**31
        draw = state / 2**31
        near = any((col + dc, row + dr) in drawn for dc in (-1, 0, 1) for dr in (-1, 0, 1))
        if not near and row not in (0, 6):  # existing activity: weekdays, sparse, light, clear of the drawing
            level = 2 if draw < 0.03 else 1 if draw < 0.2 else 0
        levels[col, row] = level
        if day.day == 1:
            months.append((col + (1 if row else 0), MONTHS[day.month - 1]))
    return levels, months


def graph(x: int, y: int) -> str:
    """The contribution graph, top-left corner of the first cell at (x, y). Month labels sit above it."""
    levels, months = year_levels()
    out = [f'<g font-family="JBM" font-size="12" fill="{FAINT}">']
    for col, label in months:
        out.append(f'<text x="{x + col * PITCH}" y="{y - 10}">{label}</text>')
    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="{x - 12}" y="{y + row * PITCH + 13}" text-anchor="end">{label}</text>')
    out.append("</g>")
    for (col, row), level in sorted(levels.items()):
        edge = "" if level else ' stroke="#21262d" stroke-width="1"'
        out.append(
            f'<rect x="{x + col * PITCH}" y="{y + row * PITCH}" width="{CELL}" height="{CELL}" rx="3.5" '
            f'fill="{LEVELS[level]}"{edge}/>'
        )
    return "\n".join(out)


def graph_width() -> int:
    return (parse_period(PERIOD).cols - 1) * PITCH + CELL


def legend(right: int, y: int) -> str:
    """Less [five shades] More, right-aligned on `right`, cells starting at height y."""
    size, step = 13, 17
    x = right - 38 - 5 * step
    out = [f'<g font-family="JBM" font-size="12" fill="{FAINT}">']
    out.append(f'<text x="{x - 8}" y="{y + 11}" text-anchor="end">Less</text>')
    for index, colour in enumerate(LEVELS):
        edge = "" if index else ' stroke="#21262d" stroke-width="1"'
        out.append(
            f'<rect x="{x + index * step}" y="{y}" width="{size}" height="{size}" rx="3" fill="{colour}"{edge}/>'
        )
    out.append(f'<text x="{right}" y="{y + 11}" text-anchor="end">More</text></g>')
    return "\n".join(out)


def header() -> str:
    left = 110
    right = left + graph_width()
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 360" width="1280" height="360"
     role="img" aria-labelledby="t d">
<title id="t">{NAME}</title>
<desc id="d">A year of GitHub-style contribution graph, Jan to Dec, on which the lit days spell HELLO and a heart
in pixel letters, among a few faint days of ordinary activity.</desc>
<!-- README banner. Generated by docs/assets/src/gen-visuals.py: do not edit, change the script.
     Rendered to header.png (2x) by docs/assets/src/render-visuals.sh.
     Font: JetBrains Mono (SIL OFL 1.1), latin subset embedded so the render never depends on installed fonts. -->
<defs><style>{font_face()}</style></defs>
<rect x="1" y="1" width="1278" height="358" rx="22" fill="{BG}" stroke="{EDGE}" stroke-width="1.5"/>
<text x="66" y="100" font-family="JBM" font-weight="800" font-size="58" letter-spacing="-1"
      fill="{INK}">activity-<tspan fill="{LEVELS[4]}">cheat</tspan>map</text>
<text x="68" y="138" font-family="JBM" font-weight="400" font-size="20"
      fill="{SOFT}">draw on your GitHub contribution graph, with backdated commits</text>
{legend(right, 86)}
{graph(left, 186)}
</svg>
"""


def social() -> str:
    left = 108
    right = left + graph_width()
    chips = "".join(
        f"<span>{escape(chip)}</span>" for chip in ("pure Python", "previewed before any push", "GitHub only")
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{NAME}: social preview</title>
<!-- GitHub social preview, 1280 x 640. Generated by docs/assets/src/gen-visuals.py: do not edit, change the script.
     Rendered to social-preview.png by docs/assets/src/render-visuals.sh, uploaded by hand
     (Settings, General, Social preview). Same graph as header.svg.
     Font: JetBrains Mono (SIL OFL 1.1), latin subset embedded: no network at render time. -->
<style>
{font_face()}
html,body{{margin:0;padding:0}}
body{{width:1280px;height:640px;overflow:hidden;position:relative;
  background:{BG};color:{INK};font-family:"JBM",monospace}}
h1{{position:absolute;left:62px;top:52px;margin:0;font-size:102px;line-height:1;font-weight:800;letter-spacing:-2px}}
h1 b{{color:{LEVELS[4]};font-weight:800}}
.tag{{position:absolute;left:66px;top:178px;margin:0;font-size:34px;line-height:1;color:#c9d1d9}}
svg{{position:absolute;left:0;top:0}}
.chips{{position:absolute;left:66px;top:474px;display:flex;gap:16px}}
.chips span{{font-size:24px;line-height:1;padding:11px 18px 12px;
  border:1.5px solid {EDGE};border-radius:10px;color:{INK};background:#161b22}}
.try{{position:absolute;left:66px;top:558px;margin:0;font-size:28px;line-height:1;font-weight:600}}
.try i{{font-style:normal;color:{GREEN}}}
.url{{position:absolute;right:63px;top:566px;margin:0;font-size:18px;line-height:1;color:{FAINT}}}
</style>
</head>
<body>
<h1>activity-<b>cheat</b>map</h1>
<p class="tag">Draw on your GitHub contribution graph.</p>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" aria-hidden="true">
{legend(right, 190)}
{graph(left, 282)}
</svg>
<div class="chips">{chips}</div>
<p class="try"><i>$</i> python3 -m cheatmap</p>
<p class="url">github.com/francoisgn/activity-cheatmap</p>
</body>
</html>
"""


def main() -> None:
    (ASSETS / "header.svg").write_text(header(), encoding="utf-8")
    (ASSETS / "social-preview.html").write_text(social(), encoding="utf-8")
    print("ok: header.svg, social-preview.html")


if __name__ == "__main__":
    main()
