"""Lesson 5-1, the discovery version (2026-12-10): the figures students find the method with.

    python3 g51discover.py      # writes into out/, then copy to static/img/lesson-m5-01/

Three maps, all numbered from D with the course's neighbor order (left, right, down, up):

  * The trap map, 6 by 5: a cup of blocked intersections around D's side opens only at the
    top, so "head toward D" walks into a dead end. S (0, 2), D (5, 2), S is 9 steps.
  * The ring, 4 by 4 with the center blocked, D (3, 0), S (0, 0): Jamie numbers it in
    order (all 1s, then all 2s); Riley walks one long route from D, up first, and counts.
    The "keep a line" activity runs on the same grid: take from the front gives Jamie's
    numbers, take from the back gives S a 9, like Riley's.
  * Four challenge cards: two shortest routes, walled in, right next door, already there.

Files:
  trap-map-xy.svg            the blank map (Activity: get past the wall)
  trap-map-route-xy.svg      answer: the 9-step route, and the dead end toward D
  trap-map-numbered-xy.svg   answer to "Number the map"
  trap-map-walk-xy.svg       the walk downhill, the tie at S dashed
  compare-grids-xy.svg       Jamie and Riley side by side
  compare-grids-diff-xy.svg  where they disagree, and Riley's walk
  sticky-line.svg            the line of sticky notes: front, back, new notes on the back
  front-vs-back-xy.svg       the two sticky-note results
  challenge-cards-xy.svg     the four cards
Same look as the 5-1 discussion grids (scripts/slides/decks/m5/fig/make_discuss_grids.py).
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)

FONT = 'font-family: Montserrat, Helvetica, Arial, sans-serif;'
STYLE = f'''<style>
    .ax {{ {FONT} font-size: 15px; font-weight: 700; fill: #6C757D; }}
    .lb {{ {FONT} font-size: 20px; font-weight: 800; fill: #142D50; }}
    .nm {{ {FONT} font-size: 19px; font-weight: 800; fill: #FFFFFF; }}
    .tt {{ {FONT} font-size: 20px; font-weight: 800; fill: #22527B; }}
    .st {{ {FONT} font-size: 14px; font-weight: 600; fill: #495057; }}
    .wn {{ {FONT} font-size: 16px; font-weight: 800; fill: #C77C02; }}
    .rd {{ {FONT} font-size: 16px; font-weight: 800; fill: #D1182C; }}
    .sn {{ {FONT} font-size: 17px; font-weight: 700; fill: #343A40; }}
  </style>'''
DEFS = '''<defs>
    <marker id="aB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#22527B"/></marker>
    <marker id="aT" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#C77C02"/></marker>
    <marker id="aG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#495057"/></marker>
  </defs>'''


def nbrs(p, cols, rows, blocked):
    x, y = p
    for n in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
        if 0 <= n[0] < cols and 0 <= n[1] < rows and n not in blocked:
            yield n


def number(dest, cols, rows, blocked, back=False):
    """The 5-1 steps with a line of sticky notes: take from the front (back=False) or the back."""
    num, line = {dest: 0}, [dest]
    while line:
        cur = line.pop() if back else line.pop(0)
        for n in nbrs(cur, cols, rows, blocked):
            if n not in num:
                num[n] = num[cur] + 1
                line.append(n)
    return num


def walk(start, num, cols, rows, blocked):
    path, cur = [], start
    while num[cur] > 0:
        cur = next(n for n in nbrs(cur, cols, rows, blocked) if num.get(n) == num[cur] - 1)
        path.append(cur)
    return path


class Grid:
    """One grid drawn at (ox, oy): the bottom-left intersection is at (ox, oy + (rows-1)*sp)."""

    def __init__(self, cols, rows, blocked, start, dest, ox, oy, sp=90, r=22):
        self.cols, self.rows, self.blocked = cols, rows, set(blocked)
        self.start, self.dest = start, dest
        self.ox, self.oy, self.sp, self.r = ox, oy, sp, r

    def P(self, p):
        return self.ox + p[0] * self.sp, self.oy + (self.rows - 1 - p[1]) * self.sp

    @property
    def right(self):
        return self.ox + (self.cols - 1) * self.sp

    @property
    def bottom(self):
        return self.oy + (self.rows - 1) * self.sp

    def draw(self, num=None, ring=(), paths=(), axes=True, deadend=None, label_sd=True):
        """num: {intersection: number} to show. ring: intersections circled orange.
        paths: [(points, 'main' | 'alt' | 'wrong')], points include the start.
        deadend: an intersection marked with a red bar and 'dead end'."""
        o, c, rw = [], self.cols, self.rows
        for a in range(c):
            for b in range(rw):
                for n2 in ((a + 1, b), (a, b + 1)):
                    if n2[0] >= c or n2[1] >= rw or (a, b) in self.blocked or n2 in self.blocked:
                        continue
                    (x1, y1), (x2, y2) = self.P((a, b)), self.P(n2)
                    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ADB5BD" stroke-width="3"/>')
        if axes:
            for i in range(c):
                o.append(f'<text class="ax" x="{self.ox + i * self.sp}" y="{self.bottom + self.r + 26}" '
                         f'text-anchor="middle">{i}</text>')
            for j in range(rw):
                o.append(f'<text class="ax" x="{self.ox - self.r - 14}" y="{self.oy + (rw - 1 - j) * self.sp + 5}" '
                         f'text-anchor="end">{j}</text>')
            o.append(f'<text class="ax" x="{(self.ox + self.right) / 2}" y="{self.bottom + self.r + 46}" '
                     f'text-anchor="middle" font-style="italic">x</text>')
            o.append(f'<text class="ax" x="{self.ox - self.r - 38}" y="{(self.oy + self.bottom) / 2 + 5}" '
                     f'text-anchor="middle" font-style="italic">y</text>')
        for pts, kind in paths:
            col, mk, dash = {'main': ('#D1182C', 'aB', ''),
                             'alt': ('#C77C02', 'aT', ' stroke-dasharray="12 9"'),
                             'wrong': ('#C77C02', 'aT', ' stroke-dasharray="12 9"')}[kind]
            d = 'M ' + ' L '.join('%g %g' % self.P(q) for q in pts)
            o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="7"{dash} '
                     f'stroke-linejoin="round" stroke-linecap="round" opacity="0.85"/>')
            arrow = '#22527B' if kind == 'main' else '#C77C02'
            for a, b in zip(pts, pts[1:]):
                (x1, y1), (x2, y2) = self.P(a), self.P(b)
                dx, dy = (x2 - x1) / self.sp, (y2 - y1) / self.sp
                k1, k2 = self.r + 8, self.sp * 0.62
                o.append(f'<line x1="{x1 + dx * k1:g}" y1="{y1 + dy * k1:g}" x2="{x1 + dx * k2:g}" '
                         f'y2="{y1 + dy * k2:g}" stroke="{arrow}" stroke-width="3" marker-end="url(#{mk})"/>')
        for a in range(c):
            for b in range(rw):
                n = (a, b)
                x, y = self.P(n)
                if n in self.blocked:
                    k = self.r * 0.5
                    o.append(f'<circle cx="{x}" cy="{y}" r="{self.r}" fill="#F8F9FA" stroke="#ADB5BD" stroke-width="2" stroke-dasharray="4 4"/>'
                             f'<path d="M {x - k} {y - k} L {x + k} {y + k} M {x + k} {y - k} L {x - k} {y + k}" stroke="#D1182C" stroke-width="4" stroke-linecap="round"/>')
                    continue
                on = num is not None and n in num
                if n == self.start:
                    fill = stroke = '#142D50'
                elif n == self.dest:
                    fill = stroke = '#2E7D32'
                elif on:
                    fill = stroke = '#4C8BF5'
                else:
                    fill, stroke = '#FFFFFF', '#ADB5BD'
                if n in ring:
                    o.append(f'<circle cx="{x}" cy="{y}" r="{self.r + 7}" fill="none" stroke="#C77C02" stroke-width="4"/>')
                o.append(f'<circle cx="{x}" cy="{y}" r="{self.r}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
                if on:
                    o.append(f'<text class="nm" x="{x}" y="{y + 7}" text-anchor="middle">{num[n]}</text>')
        if deadend:
            x, y = self.P(deadend)
            o.append(f'<text class="rd" x="{x}" y="{y + self.r + 22}" text-anchor="middle">dead end</text>')
        if label_sd:
            if self.start == self.dest:
                x, y = self.P(self.start)
                o.append(f'<text class="lb" x="{x}" y="{y - self.r - 10}" text-anchor="middle">S = D</text>')
            else:
                for n, lab in ((self.start, 'S'), (self.dest, 'D')):
                    x, y = self.P(n)
                    o.append(f'<text class="lb" x="{x + self.r + 6}" y="{y - self.r + 2}" '
                             f'text-anchor="start">{lab}</text>')
        return o


def svg(name, w, h, title, desc, body):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'role="img" aria-labelledby="fT fD">\n  <title id="fT">{title}</title>\n'
         f'  <desc id="fD">{desc}</desc>\n  {STYLE}\n  {DEFS}\n'
         f'  <rect width="{w}" height="{h}" fill="#FFFFFF"/>\n  ' + '\n  '.join(body) + '\n</svg>\n')
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(s)
    print('wrote', name)


# ---------------------------------------------------------------- the trap map
TC, TR = 6, 5
TS, TD = (0, 2), (5, 2)
TB = {(3, 0), (3, 1), (3, 2), (3, 3), (2, 1), (2, 3)}
TNUM = number(TD, TC, TR, TB)
TPATH = walk(TS, TNUM, TC, TR, TB)
assert TNUM[TS] == 9 and len(TPATH) == 9


def trap(**kw):
    return Grid(TC, TR, TB, TS, TD, 80, 40, sp=88)


def trap_files():
    g = trap()
    w, h = g.right + 70, g.bottom + 80
    svg('trap-map-xy.svg', w, h, 'The trap map',
        'A grid of 6 by 5 intersections. S is (0, 2) on the left and D is (5, 2) on the right. '
        'Six intersections are blocked: (3, 0), (3, 1), (3, 2) and (3, 3) make a wall, and (2, 1) '
        'and (2, 3) make the sides of a cup that opens toward S. The only way past the wall is '
        'along the top row, y = 4.',
        g.draw())
    svg('trap-map-route-xy.svg', w, h, 'The way past the wall',
        'The trap map with two routes. Dashed orange: heading straight toward D from S goes to '
        '(1, 2) and then into (2, 2), a dead end inside the cup. Solid red: the shortest route, 9 '
        'steps, goes from S to (1, 2), up to the top row, along it past the wall and down to D.',
        g.draw(paths=[([TS, (1, 2), (2, 2)], 'wrong'), ([TS] + TPATH, 'main')], deadend=(2, 2)))
    svg('trap-map-numbered-xy.svg', w, h, 'The trap map, numbered from D',
        'Every open intersection of the trap map holds its steps to D. D is 0, the numbers grow '
        'around the top of the wall, and S is 9. Inside the cup, (2, 2) is also 9.',
        g.draw(num=TNUM))
    alt = [TS, (0, 3), (0, 4), (1, 4)]
    svg('trap-map-walk-xy.svg', w, h, 'Walking downhill from S',
        'The numbered trap map with the walk from S, always to a neighbor one less: S is 9, then '
        '(1, 2) 8, (1, 3) 7, (1, 4) 6, along the top 5, 4, 3, 2, then down to (5, 3) 1 and D 0. '
        'At S, (0, 3) is also an 8: the dashed orange route goes up that way and joins the red one '
        'at (1, 4). Same number of steps.',
        g.draw(num=TNUM, paths=[(alt, 'alt'), ([TS] + TPATH, 'main')]))


# ---------------------------------------------------------------- Jamie and Riley
RC = RR = 4
RS, RD = (0, 0), (3, 0)
RB = {(1, 1), (1, 2), (2, 1), (2, 2)}
JAMIE = number(RD, RC, RR, RB)
RILEY_WALK = [RD, (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (0, 1), (0, 0), (1, 0), (2, 0)]
RILEY = {p: i for i, p in enumerate(RILEY_WALK)}
BACK = number(RD, RC, RR, RB, back=True)
DIFF = {p for p in JAMIE if JAMIE[p] != RILEY[p]}
assert JAMIE[RS] == 3 and RILEY[RS] == 9 and BACK[RS] == 9 and BACK[(2, 0)] == 1


def pair(left, right, name, title, desc, ring=(), rpaths=(), lpaths=(), notes=None):
    sp, gap = 72, 150
    a = Grid(RC, RR, RB, RS, RD, 70, 70, sp=sp, r=20)
    b = Grid(RC, RR, RB, RS, RD, a.right + gap, 70, sp=sp, r=20)
    body = [f'<text class="tt" x="{(a.ox + a.right) / 2}" y="30" text-anchor="middle">{left[0]}</text>',
            f'<text class="tt" x="{(b.ox + b.right) / 2}" y="30" text-anchor="middle">{right[0]}</text>']
    body += a.draw(num=left[1], ring=ring, paths=lpaths)
    body += b.draw(num=right[1], ring=ring, paths=rpaths)
    h = a.bottom + 74
    if notes:
        for i, (g, t, cls) in enumerate(notes):
            gg = a if g == 0 else b
            body.append(f'<text class="{cls}" x="{(gg.ox + gg.right) / 2}" y="{h + 26}" text-anchor="middle">{t}</text>')
        h += 40
    svg(name, b.right + 70, h, title, desc, body)


def ring_files():
    pair(('Jamie', JAMIE), ('Riley', RILEY), 'compare-grids-xy.svg', 'Two groups number the same grid',
         'Two copies of a 4 by 4 grid with the four center intersections blocked, so the open '
         'intersections form a ring. D is (3, 0) and S is (0, 0). Jamie numbered it: (2, 0) 1, '
         '(3, 1) 1, (1, 0) 2, (3, 2) 2, S 3, (3, 3) 3, (0, 1) 4, (2, 3) 4, (0, 2) 5, (1, 3) 5, '
         '(0, 3) 6. Riley numbered it: (3, 1) 1, (3, 2) 2, (3, 3) 3, (2, 3) 4, (1, 3) 5, (0, 3) 6, '
         '(0, 2) 7, (0, 1) 8, S 9, (1, 0) 10, (2, 0) 11.')
    pair(('Jamie', JAMIE), ('Riley', RILEY), 'compare-grids-diff-xy.svg', 'Where Jamie and Riley disagree',
         'The same two grids with the five intersections where they disagree circled in orange: '
         '(2, 0), (1, 0), S, (0, 1) and (0, 2). On Riley\'s grid a dashed orange line shows how '
         'Riley numbered: one long walk from D, up the right side, along the top, down the left '
         'side, and along the bottom, counting every step, so (2, 0), right next to D, got 11.',
         ring=DIFF, rpaths=[(RILEY_WALK, 'wrong')],
         notes=[(0, 'S is 3', 'st'), (1, 'S is 9; (2, 0) is 11, next to D', 'wn')])
    pair(('Take from the front', JAMIE), ('Take from the back', BACK), 'front-vs-back-xy.svg',
         'Two ways to keep the line',
         'The ring grid numbered twice with a line of sticky notes. Left, taking the next note from '
         'the front: the same numbers as Jamie, S is 3. Right, taking the next note from the back: '
         '(2, 0) still gets 1, but the line keeps following the newest note around the long way, '
         'so (1, 0) gets 10 and S gets 9, like Riley.',
         ring={p for p in JAMIE if JAMIE[p] != BACK[p]},
         notes=[(0, 'S is 3, like Jamie', 'st'), (1, 'S is 9, like Riley', 'wn')])


# ---------------------------------------------------------------- the line of sticky notes
def sticky():
    notes = ['(3, 1)', '(1, 0)', '(3, 2)']
    w, h = 600, 210
    body = []
    x0, y0, nw, nh, gap = 100, 70, 104, 76, 18
    for i, t in enumerate(notes):
        x = x0 + i * (nw + gap)
        body.append(f'<rect x="{x + 3}" y="{y0 + 4}" width="{nw}" height="{nh}" fill="#E9ECEF"/>'
                    f'<rect x="{x}" y="{y0}" width="{nw}" height="{nh}" fill="#FFE98A" stroke="#E0C341" stroke-width="1.5"/>'
                    f'<text class="sn" x="{x + nw / 2}" y="{y0 + nh / 2 + 6}" text-anchor="middle">{t}</text>')
    last = x0 + 3 * (nw + gap)
    body.append(f'<rect x="{last}" y="{y0}" width="{nw}" height="{nh}" fill="none" stroke="#ADB5BD" '
                f'stroke-width="2" stroke-dasharray="6 5"/>'
                f'<text class="st" x="{last + nw / 2}" y="{y0 + nh / 2 + 5}" text-anchor="middle">next</text>')
    body.append(f'<text class="tt" x="{x0 + nw / 2}" y="{y0 - 18}" text-anchor="middle">front</text>')
    body.append(f'<text class="tt" x="{x0 + 2 * (nw + gap) + nw / 2}" y="{y0 - 18}" text-anchor="middle">back</text>')
    body.append(f'<text class="st" x="{x0 + nw / 2}" y="{y0 + nh + 32}" text-anchor="middle">take the next one</text>'
                f'<text class="st" x="{x0 + nw / 2}" y="{y0 + nh + 50}" text-anchor="middle">from the front ...</text>')
    rx = x0 + 2 * (nw + gap) + nw / 2
    body.append(f'<text class="st" x="{rx}" y="{y0 + nh + 32}" text-anchor="middle">... or from</text>'
                f'<text class="st" x="{rx}" y="{y0 + nh + 50}" text-anchor="middle">the back?</text>')
    body.append(f'<text class="wn" x="{last + nw / 2}" y="{y0 - 18}" text-anchor="middle">new notes</text>'
                f'<text class="st" x="{last + nw / 2}" y="{y0 + nh + 32}" text-anchor="middle">always added</text>'
                f'<text class="st" x="{last + nw / 2}" y="{y0 + nh + 50}" text-anchor="middle">at the back</text>')
    svg('sticky-line.svg', w, h, 'A line of sticky notes',
        'Three yellow sticky notes in a row, reading (3, 1), (1, 0) and (3, 2). The left end is '
        'labeled front and the right end back. A dashed empty note after the back, labeled new notes, '
        'is always added at the back. The question is which end the next note is taken from: '
        'the front, or the back.', body)


# ---------------------------------------------------------------- the challenge cards
CARDS = [
    # title, cols, rows, blocked, S, D
    ('1 · Two ways', 4, 4, {(1, 1), (2, 2)}, (0, 0), (3, 3)),
    ('2 · Walled in', 4, 4, {(1, 0), (1, 1), (0, 2)}, (0, 0), (3, 3)),
    ('3 · Right next door', 4, 4, {(2, 0), (2, 1), (2, 2)}, (1, 0), (3, 0)),
    ('4 · Already there', 3, 3, {(2, 0)}, (1, 1), (1, 1)),
]


def card_answers():
    out = []
    for title, c, r, b, s, d in CARDS:
        num = number(d, c, r, b)
        out.append((num, walk(s, num, c, r, b) if s in num else None))
    return out


def cards():
    sp, cw = 62, 330
    body = []
    for i, (title, c, r, b, s, d) in enumerate(CARDS):
        cx, cy = (i % 2) * cw, (i // 2) * 330
        body.append(f'<rect x="{cx + 8}" y="{cy + 8}" width="{cw - 16}" height="314" rx="12" '
                    f'fill="#F8F9FA" stroke="#ADB5BD" stroke-width="1.5"/>'
                    f'<text class="tt" x="{cx + 26}" y="{cy + 40}">{title}</text>')
        g = Grid(c, r, b, s, d, cx + 72 + (4 - c) * sp / 2, cy + 74 + (4 - r) * sp / 2, sp=sp, r=17)
        body += g.draw(axes=False)
    svg('challenge-cards-xy.svg', 2 * cw, 660, 'Four challenge cards',
        'Four small grids. Card 1, Two ways: 4 by 4, (1, 1) and (2, 2) blocked, S (0, 0), D (3, 3). '
        'Card 2, Walled in: 4 by 4, (1, 0), (1, 1) and (0, 2) blocked, S (0, 0), D (3, 3). Card 3, '
        'Right next door: 4 by 4, (2, 0), (2, 1) and (2, 2) blocked, S (1, 0), D (3, 0). Card 4, '
        'Already there: 3 by 3, (2, 0) blocked, S and D both (1, 1).', body)


if __name__ == '__main__':
    trap_files()
    ring_files()
    sticky()
    cards()
    for (title, *_), (num, path) in zip(CARDS, card_answers()):
        print(title, 'S =', num.get(_[3]), 'path', path)
