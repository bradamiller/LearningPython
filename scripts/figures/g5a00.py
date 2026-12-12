"""Grids for Module 5a's opening discussion, "What problem are we solving?"
(docs/module-05a-bfs/lesson-00-overview.mdx).

Four maps on a 4x4 grid, all starting at S (0, 0): one box, two boxes, a wall,
and no way through. Blocked intersections are drawn the way Module 5 draws
them: a dashed circle with a red X, and no lines to it.

    python3 g5a00.py        # writes out/m5a-*.svg
    cp out/m5a-*.svg ../../static/img/lesson-m5a-00/
"""
from _paths import OUTDIR

SP, R, X0, Y0, N = 110, 24, 110, 50, 4
NAVY, GREEN, RED, ORANGE, GRAY = '#142D50', '#2E7D32', '#D1182C', '#C77C02', '#ADB5BD'

STYLE = '''<style>
    .ax { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 17px; font-weight: 700; fill: #6C757D; }
    .lb { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 22px; font-weight: 800; fill: #142D50; }
  </style>'''
DEFS = f'''<defs>
    <marker id="aR" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker>
    <marker id="aT" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker>
  </defs>'''


def P(a, b):
    return X0 + a * SP, Y0 + (N - 1 - b) * SP


def draw(name, title, desc, start, dest, blocked, paths=()):
    """paths: [(points, 'red' | 'orange')]. Red = Manhattan's plan, orange = a way around."""
    o = []
    for a in range(N):
        for b in range(N):
            for n2 in ((a + 1, b), (a, b + 1)):
                if n2[0] >= N or n2[1] >= N or (a, b) in blocked or n2 in blocked:
                    continue
                (x1, y1), (x2, y2) = P(a, b), P(*n2)
                o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{GRAY}" stroke-width="3"/>')
    for i in range(N):
        o.append(f'<text class="ax" x="{X0 + i * SP}" y="{Y0 + (N - 1) * SP + 58}" text-anchor="middle">x = {i}</text>')
        o.append(f'<text class="ax" x="{X0 - 48}" y="{Y0 + (N - 1 - i) * SP + 6}" text-anchor="end">y = {i}</text>')
    for pts, kind in paths:
        col, dash, mk = ((RED, ' stroke-dasharray="14 10"', 'aR') if kind == 'red' else (ORANGE, '', 'aT'))
        d = 'M ' + ' L '.join(f'{P(*q)[0]} {P(*q)[1]}' for q in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="8"{dash} '
                 f'stroke-linejoin="round" stroke-linecap="round" opacity="0.85"/>')
        for a, c in zip(pts, pts[1:]):
            (x1, y1), (x2, y2) = P(*a), P(*c)
            dx, dy = (x2 - x1) / SP, (y2 - y1) / SP
            o.append(f'<line x1="{x1 + dx * 34}" y1="{y1 + dy * 34}" x2="{x1 + dx * 72}" y2="{y1 + dy * 72}" '
                     f'stroke="{col}" stroke-width="3.5" marker-end="url(#{mk})"/>')
    for a in range(N):
        for b in range(N):
            n = (a, b)
            x, y = P(*n)
            if n in blocked:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#F8F9FA" stroke="{GRAY}" stroke-width="2" '
                         f'stroke-dasharray="4 4"/><path d="M {x - 12} {y - 12} L {x + 12} {y + 12} '
                         f'M {x + 12} {y - 12} L {x - 12} {y + 12}" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>')
                continue
            fill = NAVY if n == start else GREEN if n == dest else None
            if fill:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}" stroke="{fill}" stroke-width="2.5"/>')
            else:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#FFFFFF" stroke="{GRAY}" stroke-width="2.5"/>')
    for n, lab in ((start, 'S'), (dest, 'D')):
        x, y = P(*n)
        o.append(f'<text class="lb" x="{x - 34}" y="{y - 26}" text-anchor="middle">{lab}</text>')
    w, h = X0 + (N - 1) * SP + 90, Y0 + (N - 1) * SP + 74
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="fT fD">
  <title id="fT">{title}</title>
  <desc id="fD">{desc}</desc>
  {STYLE}
  {DEFS}
  <rect width="{w}" height="{h}" fill="#FFFFFF"/>
  {(chr(10) + '  ').join(o)}
</svg>
'''
    with open(OUTDIR + name + '.svg', 'w') as f:
        f.write(svg)


S = (0, 0)
ONE = {(2, 0)}
TWO = {(2, 0), (1, 2)}
WALL = {(1, 0), (1, 1), (1, 2)}
NOWAY = {(2, 0), (3, 1)}

draw('m5a-one-box', 'One blocked intersection',
     'A 4 by 4 grid. S is (0, 0) and D is (3, 2). The intersection (2, 0) is blocked.',
     S, (3, 2), ONE)
draw('m5a-one-box-manhattan', "Manhattan's plan",
     "The same grid. Manhattan's plan, drawn as a dashed red line, goes across the bottom "
     'from S and runs into the blocked intersection at (2, 0).',
     S, (3, 2), ONE, [([(0, 0), (1, 0), (2, 0)], 'red')])
draw('m5a-one-box-around', 'A way around',
     'The same grid. An orange path goes up from S to (0, 2), then across to D at (3, 2): 5 steps.',
     S, (3, 2), ONE, [([(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (3, 2)], 'orange')])
draw('m5a-two-boxes', 'Two blocked intersections',
     'A 4 by 4 grid. S is (0, 0) and D is (3, 2). The intersections (2, 0) and (1, 2) are blocked.',
     S, (3, 2), TWO)
draw('m5a-two-boxes-around', 'Both Ls blocked, and a way around',
     'The same grid. Across-first runs into (2, 0) and up-first runs into (1, 2), both drawn dashed red. '
     'An orange path zigzags from S to (1, 0), (1, 1), (2, 1), (3, 1) and D at (3, 2): 5 steps.',
     S, (3, 2), TWO,
     [([(0, 0), (1, 0), (2, 0)], 'red'), ([(0, 0), (0, 1), (0, 2), (1, 2)], 'red'),
      ([(0, 0), (1, 0), (1, 1), (2, 1), (3, 1), (3, 2)], 'orange')])
draw('m5a-wall', 'A wall',
     'A 4 by 4 grid. S is (0, 0) and D is (3, 0), across the bottom row. '
     'The intersections (1, 0), (1, 1) and (1, 2) are blocked, a wall between S and D.',
     S, (3, 0), WALL)
draw('m5a-wall-around', 'Around the wall',
     'The same grid. An orange path goes up from S to (0, 3), across the top to (2, 3), '
     'then down to (2, 0) and across to D at (3, 0): 9 steps.',
     S, (3, 0), WALL, [([(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (2, 0), (3, 0)], 'orange')])
draw('m5a-no-way', 'No way through',
     'A 4 by 4 grid. S is (0, 0) and D is (3, 0) in the bottom-right corner. '
     'Both of D\'s neighbors, (2, 0) and (3, 1), are blocked.',
     S, (3, 0), NOWAY)
