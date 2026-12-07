import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import OUTDIR
# Lesson 5-1, "Think of dropping a stone in a pond": a PlayFigure. Seen from above, a
# stone falls onto a pond (it shrinks and meets its shadow), splashes, and rings spread
# out from that one point at the same speed in every direction. data-hold pauses on the
# last frame, with several rings showing. Every animate starts at 0 and runs the whole
# timeline (keyTimes carry the timing), so the slide builder's freeze_svg() can sample it.
from common import svg
W, H = 680, 362
CX, CY = 300, 172          # where the stone lands
T = 5.0                    # whole timeline, seconds (= data-hold)
LAND = 0.7                 # the stone hits the water
SPEED = 62                 # ring speed, px per second
RINGS = [LAND + 0.5 * i for i in range(8)]   # the last starts at 4.2 s, so a small ring shows at the end

def k(t): return f'{min(max(t / T, 0), 1):.4f}'

POND = ('M 70 170 C 60 95 150 48 280 44 C 420 40 560 52 612 118 C 650 168 628 250 540 282 '
        'C 440 318 260 316 160 292 C 92 276 76 230 70 170 Z')

def ring(t0, color, width, dr=0.0, op=0.95):
    r1 = (T - t0) * SPEED + dr
    return (f'<circle cx="{CX}" cy="{CY}" r="0" fill="none" stroke="{color}" stroke-width="{width}" opacity="0">'
            f'<animate attributeName="r" values="0;{max(dr,0):.1f};{r1:.1f}" keyTimes="0;{k(t0)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="0;0;{op};{op*0.3:.2f}" keyTimes="0;{k(t0)};{k(t0+0.05)};1" dur="{T}s" fill="freeze"/>'
            f'</circle>')

def lily(x, y, r, rot):
    # a round pad with a notch cut to its center
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<circle r="{r}" fill="#7CB66A" stroke="#4E8A3E" stroke-width="1.5"/>'
            f'<path d="M 0 0 L {r+2} {-r*0.3:.1f} L {r+2} {r*0.3:.1f} Z" fill="#CFE6F7"/></g>')

def reeds(x, y, flip=1):
    o = []
    for i, (dx, h) in enumerate([(0, 30), (7, 40), (14, 26), (-7, 22)]):
        o.append(f'<path d="M {x+dx} {y} q {flip*3} {-h/2} {flip*1} {-h}" fill="none" stroke="#5E8C4A" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{x+8}" cy="{y-36}" rx="3" ry="8" fill="#8A5A3B"/>')
    return o

body = [
    f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="12" fill="#EEF4E6" stroke="#DEE2E6"/>',
    '<clipPath id="pondClip"><path d="' + POND + '"/></clipPath>',
    f'<path d="{POND}" fill="#CFE6F7" stroke="#8FBCE0" stroke-width="3"/>',
    '<g clip-path="url(#pondClip)">',
]
for t0 in RINGS:
    body.append(ring(t0, '#6FA6D6', 4, dr=-4, op=0.85))   # the trough, just inside
    body.append(ring(t0, '#FFFFFF', 3.5))                  # the crest
body.append('</g>')
body += [lily(520, 120, 22, 20), lily(552, 150, 15, 200), lily(150, 250, 18, -30)]
body += reeds(612, 236, -1) + reeds(86, 118, 1)
# where the stone landed, once it has
body.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k(LAND)};{k(LAND+0.3)};1" dur="{T}s" fill="freeze"/>'
            f'<path d="M {CX-6} {CY-6} L {CX+6} {CY+6} M {CX-6} {CY+6} L {CX+6} {CY-6}" stroke="#142D50" stroke-width="2.4" stroke-linecap="round"/></g>')
# splash
body.append(f'<circle cx="{CX}" cy="{CY}" r="2" fill="#FFFFFF" opacity="0">'
            f'<animate attributeName="r" values="2;2;16;16" keyTimes="0;{k(LAND)};{k(LAND+0.35)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="0;0;0.95;0;0" keyTimes="0;{k(LAND)};{k(LAND+0.03)};{k(LAND+0.35)};1" dur="{T}s" fill="freeze"/></circle>')
# the falling stone: its shadow slides in under it, and it shrinks as it falls away from us
body.append(f'<ellipse cx="{CX+26}" cy="{CY+18}" rx="15" ry="11" fill="#142D50" opacity="0.18">'
            f'<animate attributeName="cx" values="{CX+26};{CX};{CX}" keyTimes="0;{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="cy" values="{CY+18};{CY};{CY}" keyTimes="0;{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="rx" values="15;8;8" keyTimes="0;{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="ry" values="11;6;6" keyTimes="0;{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<animate attributeName="opacity" values="0.18;0.35;0;0" keyTimes="0;{k(LAND-0.02)};{k(LAND)};1" dur="{T}s" fill="freeze"/></ellipse>')
body.append(f'<g opacity="1"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{k(LAND-0.02)};{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<g transform="translate({CX} {CY})"><g>'
            f'<animateTransform attributeName="transform" type="scale" values="1;0.5;0.5" keyTimes="0;{k(LAND)};1" dur="{T}s" fill="freeze"/>'
            f'<path d="M -18 -4 C -16 -16 4 -20 14 -12 C 22 -6 20 10 8 15 C -4 20 -20 12 -18 -4 Z" fill="#8D949A" stroke="#495057" stroke-width="2"/>'
            f'<path d="M -8 -9 C -2 -13 6 -12 10 -8" fill="none" stroke="#C9CED2" stroke-width="2.4" stroke-linecap="round"/></g></g></g>')
# labels
body.append(f'<g opacity="1"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{k(0.2)};{k(0.5)};1" dur="{T}s" fill="freeze"/>'
            f'<text class="nb" x="{CX+40}" y="{CY-34}">The stone lands here</text>'
            f'<path d="M {CX+38} {CY-30} L {CX+20} {CY-16}" stroke="#22527B" stroke-width="1.6" marker-end="url(#aB)"/></g>')
body.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{k(2.6)};{k(3.0)};1" dur="{T}s" fill="freeze"/>'
            f'<text class="nb" x="{W/2}" y="{H-22}" text-anchor="middle">Every ring is the same distance from the drop, in every direction</text></g>')

s = svg('A stone dropped in a pond',
        'Seen from above: a stone falls onto a pond and splashes. Rings of ripples spread out '
        'from that one point at the same speed in every direction, one after another, until '
        'they reach the shore. Every ring is the same distance from the drop all the way round.',
        body, W, H)
s = s.replace('<svg xmlns="http://www.w3.org/2000/svg"', f'<svg xmlns="http://www.w3.org/2000/svg" data-hold="{T:.2f}"', 1)
open(OUTDIR + 'pond-ripples.svg', 'w').write(s)
print('wrote', OUTDIR + 'pond-ripples.svg')
