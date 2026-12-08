"""Lesson 5-0: the planner slot and the driver.

A list of destinations comes into the Planner; beside it the Driver, with what
passes between them (a list of adjacent intersections). Under the Planner, the planners that can fill it: Manhattan
(Module 4, done), BFS (this module, highlighted) and Dijkstra (Module 6,
optional, in grey). Brad's sketch, 2026-12-08.

Arrowheads are drawn as polygons, not markers, so the figure renders the
same everywhere.

Output: out/planner-and-driver.svg -> static/img/lesson-m5-00/planner-and-driver.svg
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import OUTDIR
from common import svg

BLUE, BLUE_BG = "#22527B", "#F1F6FB"
RED, RED_BG = "#D1182C", "#FDF2F3"
NAVY = "#142D50"
GRAY, GRAY_TXT, GRAY_BG = "#ADB5BD", "#868E96", "#F1F3F5"
LINE = "#6C757D"
GREEN = "#2E7D32"

b = []


def box(x, y, w, h, fill, stroke, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" '
             f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def text(x, y, s, cls, color=None):
    st = f' style="fill:{color}"' if color else ''
    b.append(f'<text class="{cls}" x="{x}" y="{y}" text-anchor="middle"{st}>{s}</text>')


def arrow(x1, y1, x2, y2, color=LINE, dash=None):
    """A line from (x1, y1) to (x2, y2) with a head at the end. Straight across or down only."""
    d = f' stroke-dasharray="{dash}"' if dash else ''
    if x1 == x2:            # down
        tip, base = y2, y2 - 9
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{base}" stroke="{color}" stroke-width="2.2"{d}/>')
        b.append(f'<polygon points="{x2-5},{base} {x2+5},{base} {x2},{tip}" fill="{color}"/>')
    else:                   # right
        tip, base = x2, x2 - 10
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{base}" y2="{y2}" stroke="{color}" stroke-width="2.4"{d}/>')
        b.append(f'<polygon points="{base},{y2-6} {base},{y2+6} {tip},{y2}" fill="{color}"/>')


# ---- top row: Planner -> Driver ----
PX, PW, TOP, H = 160, 190, 24, 80
box(PX, TOP, PW, H, BLUE_BG, BLUE)
text(PX + PW / 2, TOP + 34, 'Planner', 'h')
text(PX + PW / 2, TOP + 56, 'works out the route', 'n')

DX, DW = 480, 185
box(DX, TOP, DW, H, BLUE_BG, BLUE)
text(DX + DW / 2, TOP + 28, 'Driver', 'h')
text(DX + DW / 2, TOP + 50, 'drives the route', 'n')
text(DX + DW / 2, TOP + 68, 'NAVIGATOR, Module 4', 'sm')

AY = TOP + H / 2
arrow(PX + PW, AY, DX, AY, color=NAVY)
text((PX + PW + DX) / 2, AY - 22, 'list of adjacent', 'sm')
text((PX + PW + DX) / 2, AY - 9, 'intersections', 'sm')

# what comes into the Planner
arrow(20, AY, PX, AY, color=NAVY)
text((20 + PX) / 2, AY - 22, 'list of', 'sm')
text((20 + PX) / 2, AY - 9, 'destinations', 'sm')

# ---- the planners that can fill the Planner slot ----
CY, CW, CH = 164, 150, 80
kids = [  # x, title, module line, status, status color, fill, stroke, width, dash, text color
    (15, 'Manhattan', 'Module 4', 'done', GREEN, '#FFFFFF', BLUE, 2, None, None),
    (180, 'BFS', 'Module 5', 'you build it now', RED, RED_BG, RED, 3, None, None),
    (345, 'Dijkstra', 'Module 6', 'optional', GRAY_TXT, GRAY_BG, GRAY, 2, '6 4', GRAY_TXT),
]
stem_x = PX + PW / 2
BAR = 132
b.append(f'<line x1="{stem_x}" y1="{TOP + H}" x2="{stem_x}" y2="{BAR}" stroke="{LINE}" stroke-width="2.2"/>')
centers = [x + CW / 2 for x, *_ in kids]
b.append(f'<line x1="{centers[0]}" y1="{BAR}" x2="{centers[1]}" y2="{BAR}" stroke="{LINE}" stroke-width="2.2"/>')
b.append(f'<line x1="{centers[1]}" y1="{BAR}" x2="{centers[2]}" y2="{BAR}" stroke="{GRAY}" '
         f'stroke-width="2.2" stroke-dasharray="6 4"/>')
b.append(f'<text class="sm" x="{stem_x + 10}" y="{BAR - 10}">swap in any one</text>')

for (x, title, mod, status, scol, fill, stroke, sw, dash, tcol), c in zip(kids, centers):
    arrow(c, BAR, c, CY, color=GRAY if dash else LINE, dash=dash)
    box(x, CY, CW, CH, fill, stroke, sw, dash)
    text(c, CY + 28, title, 'h', tcol)
    text(c, CY + 48, mod, 'n', tcol)
    text(c, CY + 67, status, 'nb', scol)

# Brad's words, under the three planners
text(centers[1], CY + CH + 26, 'Interchangeable planners, all with the same inputs and outputs,', 'n')
text(centers[1], CY + CH + 44, 'so you can choose which one to use', 'n')

open(OUTDIR + 'planner-and-driver.svg', 'w').write(svg(
    'The planner and the driver, and the planners that can fill the planner slot',
    'Top row: an arrow labeled list of destinations comes into a Planner box, which works out the route, and to its right a Driver box, which '
    'drives the route (the NAVIGATOR from Module 4). An arrow from Planner to Driver is labeled '
    'list of adjacent intersections. Under the Planner, labeled swap in any one, lines lead down to three '
    'planners: Manhattan, Module 4, done; BFS, Module 5, you build it now, highlighted in red; '
    'and Dijkstra, Module 6, optional, drawn in grey with a dashed outline. Under them: interchangeable planners, all with the same '
    'inputs and outputs, so you can choose which one to use.',
    b, H=304))
