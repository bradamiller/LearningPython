"""Lesson 5-2: breadth-first search from the destination, one step at a time, for <StepFigure>.

Brad (2026-12-08): bigger, and with the worksheet's steps listed beside the grid, the
step being done shown bold and highlighted on each Step press, so it looks like the
worksheet students do next. The step wording is the page's "The steps" section word
for word, and the to-visit list is a row of boxes that are written in and crossed out,
as on the worksheet.

The lesson's 3x3 grid ((0, 0) to (2, 2), center blocked), numbered FROM D. Each current
intersection takes two presses: step 1 (cross out, it becomes current), then step 2
(number its neighbors, write them in the list). Then the stop, the no-path check, the
walk downhill from S one step per press, and why the path is the shortest.

Output: out/bfs-worksheet-steps.svg -> static/img/lesson-m5-03/bfs-worksheet-steps-xy.svg
(replaces bfs-downhill-current-xy.svg). The 5-2 deck shows one slide per step.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import OUTDIR

W, H = 880, 670
x0, y0, sp, R = 82, 128, 140, 24
P = lambda a, b: (x0 + a * sp, y0 + (2 - b) * sp)
BLOCKED = (1, 1)
S, D = (0, 0), (2, 2)
ORDER = [(-1, 0), (1, 0), (0, -1), (0, 1)]          # left, right, down, up
PATH = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]


def pt(n):
    return f'({n[0]},{n[1]})'


# ---- run the search, recording one step per press ----
num = {D: 0}
boxes = [D]                     # the to-visit list, in the order written
STEPS = [dict(hl=['r0', 'r1'], new=[D], head='Get ready.',
              lines=['D gets 0.', f'{pt(D)} goes in the first box of the list.'])]
SKIPNOTE = {(1, 2): ['(2,2) has a number and (1,1) is blocked:', 'skip them.'],
            (2, 1): ['Skip (1,1) and (2,2).'],
            (0, 2): ['Skip (1,2): it has a number.'],
            (2, 0): ['Skip (2,1): it has a number.'],
            (0, 1): ['Skip (1,1) and (0,2).']}
k = 0
while k < len(boxes):
    cur = boxes[k]
    STEPS.append(dict(hl=['s1'], cur=cur, cross=k, head=f'Step 1: cross out {pt(cur)}.',
                      lines=[f'{pt(cur)} is now the current intersection.']))
    new = []
    for dx, dy in ORDER:
        n = (cur[0] + dx, cur[1] + dy)
        if not (0 <= n[0] < 3 and 0 <= n[1] < 3) or n == BLOCKED or n in num:
            continue
        num[n] = num[cur] + 1
        boxes.append(n)
        new.append(n)
    if new:
        who = ' and '.join(pt(n) for n in new)
        if cur == D:
            lines = [f'{who} each get 1, one more', 'than 0, and go in the next empty boxes.']
        elif new == [S]:
            lines = [f'S, {pt(S)}, gets {num[S]} and goes in the next box.']
        else:
            lines = [f'{who} gets {num[new[0]]} and goes in the next box.']
        lines += SKIPNOTE.get(cur, [])
        STEPS.append(dict(hl=['s2', 's2a', 's2b'], cur=cur, new=new,
                          head='Step 2: number its neighbors.', lines=lines))
    else:
        lines = (['Every neighbor is blocked or already', 'has a number.'] if cur != S
                 else ['Both neighbors already have numbers.'])
        STEPS.append(dict(hl=['s2'], cur=cur, head='Step 2: nothing to number.', lines=lines))
    k += 1
STEPS.append(dict(hl=['rep'], head='Every filled box is crossed out.',
                  lines=['Stop: every intersection has its number.']))
STEPS.append(dict(hl=['w1'], head='Then walk downhill.',
                  lines=[f'S has a number, {num[S]}, so there is a path.']))
WALK = [('4 to 3: step to (1,0).', ['(0,1) has a 3 too. Either works;', 'take the first one checked.']),
        ('3 to 2: step to (2,0).', []),
        ('2 to 1: step to (2,1).', []),
        ('1 to 0: that is D. Stop.', ['The intersections you stepped onto:'])]
for j, (head, lines) in enumerate(WALK):
    STEPS.append(dict(hl=['w2'], walk=j, head=head, lines=lines, showpath=(j == 3)))
STEPS.append(dict(hl=[], head='Why is it the shortest path?',
                  lines=['Every 1 was written before any 2, and', "every 2 before any 3. So S's 4 is the",
                         'fewest steps from D.']))
assert [num[n] for n in PATH] == [4, 3, 2, 1, 0]

FD = 1.8                        # seconds per step when playing
N = len(STEPS)
T = N * FD + 2.5                # total, with a hold on the last step before it loops
DUR = f'dur="{T:.2f}s" repeatCount="indefinite"'


def vis_set(on):
    """Opacity animation: 1 on the steps in `on`, 0 on the others."""
    vals = ['1' if i in on else '0' for i in range(N)]
    keys = ['0'] + [f'{i * FD / T:.4f}' for i in range(1, N)]
    vals.append(vals[-1]); keys.append('1')
    return (f'<animate attributeName="opacity" values="{";".join(vals)}" keyTimes="{";".join(keys)}" '
            f'calcMode="discrete" {DUR}/>')


def at(a, b, body):
    return f'<g opacity="0">{vis_set(set(range(a, b + 1)))}{body}</g>'


def during(on, body):
    return f'<g opacity="0">{vis_set(set(on))}{body}</g>'


STY = '''<style>
    .t   { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 19px; font-weight: 700; fill: #22527B; }
    .h   { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 16.5px; font-weight: 700; fill: #22527B; }
    .n   { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 15px; fill: #343A40; }
    .sm  { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 13px; fill: #6C757D; }
    .st  { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 14.5px; fill: #343A40; }
    .stb { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 14.5px; font-weight: 800; fill: #142D50; }
    .sh  { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 15.5px; font-weight: 700; fill: #22527B; }
    .shb { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 15.5px; font-weight: 800; fill: #142D50; }
    .si  { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 12.5px; font-style: italic; fill: #6C757D; }
    .nb  { font-family: Montserrat, Helvetica, Arial, sans-serif; font-size: 14px; font-weight: 800; fill: #FFFFFF; }
    .lab { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; font-weight: 600; fill: #343A40; }
    .m   { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 15px; font-weight: 700; fill: #142D50; }
    .bx  { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13.5px; font-weight: 700; fill: #142D50; }
    .still{display:none}
    @media (prefers-reduced-motion: reduce){.anim{display:none}.still{display:inline}}
  </style>'''

# ---- the steps panel: (item id, indent, [lines], kind) ----
PX, PY, PW = 452, 52, 414
ITEMS = [
    ('hdr1', 0, ['Get ready'], 'head'),
    ('r0', 1, ['Write 0 on the destination.'], 'bul'),
    ('r1', 1, ['Write the destination in the first box', 'of the to-visit list.'], 'bul'),
    ('rep', 0, ['Repeat until every filled box', 'is crossed out'], 'head'),
    ('s1', 1, ["Cross out the first box that isn't", 'crossed out. Its intersection is now',
               'the current intersection.'], '1.'),
    ('s2', 1, ['For each neighbor of the current', 'intersection, skipping blocked or',
               'numbered ones:'], '2.'),
    ('s2a', 2, ['Write a number on it: one more than', "the current intersection's number."], 'a.'),
    ('s2b', 2, ['Write its coordinates in the next', 'empty box of the to-visit list.'], 'b.'),
    ('chk', 2, ['Check neighbors left, right, down, up.'], 'note'),
    ('hdr3', 0, ['Then walk downhill'], 'head'),
    ('w1', 1, ['If the start has no number, there is', 'no path.'], 'bul'),
    ('w2', 1, ['Otherwise, from the start, keep stepping', 'to a neighbor one less until you reach 0.',
               'The intersections you step onto, in', 'order, are the path.'], 'bul'),
]
LH, HLH = 20, 21.5
active = {}
for i, s in enumerate(STEPS):
    for h in s['hl']:
        active.setdefault(h, set()).add(i)


def panel(animated):
    o = [f'<rect x="{PX}" y="{PY}" width="{PW}" height="{H - PY - 14}" rx="10" fill="#F8F9FA" stroke="#DEE2E6"/>']
    y = PY + 30
    for iid, ind, lines, kind in ITEMS:
        if kind == 'head' and iid != 'hdr1':
            y += 12
        lh = HLH if kind == 'head' else LH
        tx = PX + 16 + (0 if ind == 0 else 22 if ind == 1 else 48)
        mx = tx - (18 if kind in ('bul', '1.', '2.') else 20)
        top, bot = y - lh + 5, y + (len(lines) - 1) * lh + 11

        def render(bold):
            cls = ('shb' if bold else 'sh') if kind == 'head' else 'si' if kind == 'note' else ('stb' if bold else 'st')
            t = []
            if kind == 'bul':
                t.append(f'<text class="{cls}" x="{mx}" y="{y}">•</text>')
            elif kind in ('1.', '2.', 'a.', 'b.'):
                t.append(f'<text class="{"stb" if bold else "sh"}" x="{mx}" y="{y}" style="font-size:14.5px">{kind}</text>')
            for j, line in enumerate(lines):
                t.append(f'<text class="{cls}" x="{tx}" y="{y + j * lh}">{line}</text>')
            return ''.join(t)

        on = active.get(iid, set()) if animated else set()
        if on:
            hlbox = (f'<rect x="{PX + 6}" y="{top}" width="{PW - 12}" height="{bot - top}" rx="6" '
                     f'fill="#FFE8A3"/><rect x="{PX + 6}" y="{top}" width="5" height="{bot - top}" rx="2" fill="#C77C02"/>')
            o.append(during(on, hlbox + render(True)))
            o.append(during(set(range(N)) - on, render(False)))
        else:
            o.append(render(False))
        y += len(lines) * lh + (6 if kind != 'head' else 2)
    assert y < H - 14, y
    return ''.join(o)


# ---- the grid ----
def grid():
    o = []
    nodes = [(a, b) for a in range(3) for b in range(3)]
    for a, b in nodes:
        for c, d in ((a + 1, b), (a, b + 1)):
            if c > 2 or d > 2 or BLOCKED in ((a, b), (c, d)):
                continue
            (x1, y1), (x2, y2) = P(a, b), P(c, d)
            o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#495057" stroke-width="4.5"/>')
    return o


def nodes():
    o = []
    for a in range(3):
        for b in range(3):
            x, y = P(a, b)
            if (a, b) == BLOCKED:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#F8F9FA" stroke="#ADB5BD" stroke-width="1.8" stroke-dasharray="4 3"/>'
                         f'<path d="M {x-12} {y-12} L {x+12} {y+12} M {x+12} {y-12} L {x-12} {y+12}" stroke="#D1182C" stroke-width="3.6" stroke-linecap="round"/>')
                continue
            if (a, b) == S:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#142D50" stroke="#142D50" stroke-width="2.6"/>'
                         f'<text class="nb" x="{x}" y="{y + 6}" text-anchor="middle" style="font-size:17px">S</text>')
            elif (a, b) == D:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#2E7D32" stroke="#2E7D32" stroke-width="2.6"/>'
                         f'<text class="nb" x="{x}" y="{y + 6}" text-anchor="middle" style="font-size:17px">D</text>')
            else:
                o.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="#FFFFFF" stroke="#22527B" stroke-width="2.6"/>'
                         f'<text class="lab" x="{x}" y="{y + 4.5}" text-anchor="middle">{a},{b}</text>')
    return o


def badge(n):
    x, y = P(*n)
    return (f'<circle cx="{x + 25}" cy="{y - 25}" r="13.5" fill="#D1182C"/>'
            f'<text class="nb" x="{x + 25}" y="{y - 20}" text-anchor="middle">{num[n]}</text>')


first = {n: i for i, s in enumerate(STEPS) for n in s.get('new', [])}
under, anim, top, still = [], [], [], []
for n, i in first.items():
    x, y = P(*n)
    top.append(at(i, N - 1, badge(n))); still.append(badge(n))
    anim.append(at(i, i, f'<circle cx="{x}" cy="{y}" r="{R + 10}" fill="none" stroke="#2E7D32" stroke-width="4"/>'))
curon = {}
for i, s in enumerate(STEPS):
    if s.get('cur'):
        curon.setdefault(s['cur'], set()).add(i)
for n, on in curon.items():
    x, y = P(*n)
    anim.append(during(on, f'<circle cx="{x}" cy="{y}" r="{R + 10}" fill="none" stroke="#C77C02" '
                           f'stroke-width="4" stroke-dasharray="7 5"/>'))
seg = lambda q, r: (f'<line x1="{P(*q)[0]}" y1="{P(*q)[1]}" x2="{P(*r)[0]}" y2="{P(*r)[1]}" stroke="#D1182C" '
                    f'stroke-width="12" stroke-linecap="round" opacity="0.38"/>')
for i, s in enumerate(STEPS):
    if 'walk' in s:
        j = s['walk']
        under.append(at(i, N - 1, seg(PATH[j], PATH[j + 1])))
still_path = ''.join(seg(q, r) for q, r in zip(PATH, PATH[1:]))

# ---- the to-visit list: boxes written in order and crossed out ----
LX, LY, BW, BH, BG = 22, 498, 48, 40, 3.5
added = {0: 0}
for i, s in enumerate(STEPS):
    for n in s.get('new', []):
        if n != D:
            added[boxes.index(n)] = i
crossed = {s['cross']: i for i, s in enumerate(STEPS) if 'cross' in s}
lst = [f'<text class="h" x="{LX}" y="{LY - 14}">to-visit list</text>',
       f'<text class="sm" x="{LX + 8 * (BW + BG) - BG}" y="{LY - 14}" text-anchor="end">Add to the end. Take from the front.</text>']
for k in range(len(boxes)):
    bx = LX + k * (BW + BG)
    lst.append(f'<rect x="{bx}" y="{LY}" width="{BW}" height="{BH}" rx="5" fill="#FFFFFF" stroke="#ADB5BD" stroke-width="1.5"/>')
lanim, lstill = [], []
for k, n in enumerate(boxes):
    bx = LX + k * (BW + BG)
    txt = f'<text class="bx" x="{bx + BW / 2}" y="{LY + BH / 2 + 5}" text-anchor="middle">{pt(n)}</text>'
    xo = (f'<line x1="{bx + 4}" y1="{LY + BH / 2}" x2="{bx + BW - 4}" y2="{LY + BH / 2}" stroke="#D1182C" '
          f'stroke-width="2.6" stroke-linecap="round"/>')
    lanim.append(at(added[k], N - 1, txt)); lstill.append(txt + xo)
    lanim.append(at(added[k], added[k], f'<rect x="{bx}" y="{LY}" width="{BW}" height="{BH}" rx="5" fill="none" stroke="#2E7D32" stroke-width="3.2"/>'))
    lanim.append(at(crossed[k], N - 1, xo))
    curset = curon[n]
    lanim.append(during(curset, f'<rect x="{bx - 3}" y="{LY - 3}" width="{BW + 6}" height="{BH + 6}" rx="7" fill="none" '
                                f'stroke="#C77C02" stroke-width="3" stroke-dasharray="6 4"/>'))

# ---- the note under the list ----
NY = 576
notes = []
for i, s in enumerate(STEPS):
    t = [f'<text class="h" x="{LX}" y="{NY}">{s["head"]}</text>']
    for j, line in enumerate(s['lines']):
        t.append(f'<text class="n" x="{LX}" y="{NY + 23 + j * 20}">{line}</text>')
    if s.get('showpath'):
        t.append(f'<text class="m" x="{LX}" y="{NY + 25 + len(s["lines"]) * 20}">[(1,0), (2,0), (2,1), (2,2)]</text>')
        assert NY + 25 + len(s['lines']) * 20 < H - 6
    t.append(f'<text class="sm" x="{W - 16}" y="34" text-anchor="end">step {i + 1} of {N}</text>')
    notes.append(at(i, i, ''.join(t)))

legend = [f'<circle cx="{LX + 10}" cy="62" r="10" fill="#D1182C"/><text class="sm" x="{LX + 26}" y="67">steps from D</text>',
          f'<circle cx="{LX + 140}" cy="62" r="10" fill="none" stroke="#C77C02" stroke-width="3" stroke-dasharray="4 3"/>'
          f'<text class="sm" x="{LX + 156}" y="67">current</text>',
          f'<circle cx="{LX + 232}" cy="62" r="10" fill="none" stroke="#2E7D32" stroke-width="3"/>'
          f'<text class="sm" x="{LX + 248}" y="67">just written</text>',
          f'<line x1="{LX + 342}" y1="62" x2="{LX + 366}" y2="62" stroke="#D1182C" stroke-width="10" stroke-linecap="round" opacity="0.4"/>'
          f'<text class="sm" x="{LX + 374}" y="67">walk</text>']

DESC = ('A step-by-step animation of breadth-first search on the 3 by 3 grid, (0, 0) at the bottom-left, '
        'with the center (1, 1) blocked, from S at (0, 0) to D at (2, 2). Beside the grid are the '
        "worksheet's steps, and the step being done is highlighted in bold. Get ready: D gets 0 and "
        '(2, 2) goes in the first box of the to-visit list. Then, for each intersection in turn: step 1 '
        'crosses out the first box that is not crossed out, and its intersection becomes the current '
        'intersection; step 2 numbers each open neighbor without a number, one more than the current '
        "intersection's number, and writes it in the next empty box. (1, 2) and (2, 1) get 1; (0, 2) and "
        '(2, 0) get 2; (0, 1) and (1, 0) get 3; S gets 4. When every filled box is crossed out, the search '
        'stops. S has a number, so there is a path: the walk downhill from S goes to (1, 0), (2, 0), '
        '(2, 1) and D, so the path is [(1, 0), (2, 0), (2, 1), (2, 2)]. The last step explains why it is '
        "the shortest: every 1 was written before any 2 and every 2 before any 3, so S's 4 is the fewest steps.")

steps_attr = ','.join(f'{(i + 1) * FD - 0.05:.2f}' for i in range(N))
body = [f'<text class="t" x="{LX}" y="34">Breadth-first search, one step at a time</text>'] + legend
body += grid()
body += ['<g class="anim">' + ''.join(under) + '</g>', f'<g class="still">{still_path}</g>']
body += nodes() + lst
body += ['<g class="anim">' + ''.join(anim) + ''.join(top) + ''.join(lanim) + ''.join(notes) + panel(True) + '</g>',
         '<g class="still">' + ''.join(still) + ''.join(lstill) +
         f'<text class="h" x="{LX}" y="{NY}">The finished search</text>'
         f'<text class="m" x="{LX}" y="{NY + 26}">[(1,0), (2,0), (2,1), (2,2)]</text>' + panel(False) + '</g>']

out = f'''<svg xmlns="http://www.w3.org/2000/svg" data-steps="{steps_attr}" data-dur="{T:.2f}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="fT fD">
  <title id="fT">Breadth-first search, one step at a time</title>
  <desc id="fD">{DESC}</desc>
  {STY}
  <rect width="{W}" height="{H}" fill="#FFFFFF"/>
  {(chr(10) + '  ').join(body)}
</svg>
'''
open(OUTDIR + 'bfs-worksheet-steps.svg', 'w').write(out)
print(OUTDIR + 'bfs-worksheet-steps.svg', N, 'steps', round(T, 1), 's')
