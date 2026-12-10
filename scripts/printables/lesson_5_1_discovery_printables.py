"""Lesson 5-1, the discovery printables (2026-12-10). Writes into static/printables/:

  lesson-5-1-trap-map.pdf            Part A: find the way past the wall; Part B: number the map
  lesson-5-1-trap-map-key.pdf
  lesson-5-1-compare-grids.pdf       Jamie and Riley, then the sticky-note line (front or back)
  lesson-5-1-compare-grids-key.pdf
  lesson-5-1-challenge-cards.pdf     four cards to cut apart
  lesson-5-1-challenge-cards-key.pdf

Every answer is computed with the same steps the lesson teaches (number from D, neighbors
left, right, down, up; walk downhill from S), so the keys can't disagree with the page or
with scripts/figures/g51discover.py, which draws the same maps. Needs reportlab."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, 'static', 'printables')
W, H = letter
M = 50
INK, MUTE, LINE = black, HexColor('#6C757D'), HexColor('#868E96')
ROAD, RED, BLUE, PANEL, ORANGE = (HexColor('#343A40'), HexColor('#D1182C'), HexColor('#22527B'),
                                  HexColor('#F1F3F5'), HexColor('#C77C02'))


# ---------------------------------------------------------------- the maps
class Map:
    def __init__(self, cols, rows, blocked, start, dest):
        self.cols, self.rows, self.blocked = cols, rows, set(blocked)
        self.start, self.dest = start, dest

    def nbrs(self, p):
        x, y = p
        for n in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= n[0] < self.cols and 0 <= n[1] < self.rows and n not in self.blocked:
                yield n

    def number(self, back=False):
        num, line = {self.dest: 0}, [self.dest]
        while line:
            cur = line.pop() if back else line.pop(0)
            for n in self.nbrs(cur):
                if n not in num:
                    num[n] = num[cur] + 1
                    line.append(n)
        return num

    def walk(self, num):
        if self.start not in num:
            return None
        path, cur = [], self.start
        while num[cur] > 0:
            cur = next(n for n in self.nbrs(cur) if num.get(n) == num[cur] - 1)
            path.append(cur)
        return path


TRAP = Map(6, 5, {(3, 0), (3, 1), (3, 2), (3, 3), (2, 1), (2, 3)}, (0, 2), (5, 2))
TRAP_NUM = TRAP.number()
TRAP_PATH = TRAP.walk(TRAP_NUM)
assert TRAP_NUM[TRAP.start] == 9

RING = Map(4, 4, {(1, 1), (1, 2), (2, 1), (2, 2)}, (0, 0), (3, 0))
JAMIE = RING.number()
RILEY_WALK = [(3, 0), (3, 1), (3, 2), (3, 3), (2, 3), (1, 3), (0, 3), (0, 2), (0, 1), (0, 0), (1, 0), (2, 0)]
RILEY = {p: i for i, p in enumerate(RILEY_WALK)}
BACK = RING.number(back=True)
DIFF = {p for p in JAMIE if JAMIE[p] != RILEY[p]}
assert JAMIE[RING.start] == 3 and RILEY[RING.start] == 9 and BACK[RING.start] == 9

CARDS = [
    ('1 · Two ways', Map(4, 4, {(1, 1), (2, 2)}, (0, 0), (3, 3)),
     ['Number every intersection from D.', 'Walk downhill from S and draw the route.',
      'Can you find a second route with the',
      'same number of steps? Which one is right?']),
    ('2 · Walled in', Map(4, 4, {(1, 0), (1, 1), (0, 2)}, (0, 0), (3, 3)),
     ['Number every intersection from D.', 'What number does S get?',
      'What should the planner tell the robot?']),
    ('3 · Right next door', Map(4, 4, {(2, 0), (2, 1), (2, 2)}, (1, 0), (3, 0)),
     ['S and D are 2 apart in a straight line.', 'Number the grid from D.',
      'How many steps does the robot need?']),
    ('4 · Already there', Map(3, 3, {(2, 0)}, (1, 1), (1, 1)),
     ['The robot is already at D.', 'What number does S get?',
      'What path should the planner give?']),
]
CARD_ANSWERS = [
    ['S is 6. Several routes take 6 steps, for example', 'up the left side and along the top, or along',
     'the bottom and up the right side. All are right:', 'any route that keeps stepping to one less.'],
    ['S never gets a number: the wave stops before', 'it reaches S. No route exists. The planner',
     'should say so (an empty path), not guess.'],
    ['8 steps: up the left of the wall, across the top,', 'and back down. A straight-line count (2) only',
     'says the trip can\'t be shorter than 2.'],
    ['S is D, so its number is 0. The walk stops at', 'once: the path is empty. The robot is there.'],
]


def pt(p):
    return '(%d, %d)' % p


# ---------------------------------------------------------------- drawing
class Sheet:
    def __init__(self, name, title):
        self.c = canvas.Canvas(os.path.join(OUT_DIR, name), pagesize=letter)
        self.c.setTitle(title)

    def text(self, x, y, s, font='Helvetica', size=10, col=INK):
        self.c.setFont(font, size); self.c.setFillColor(col); self.c.drawString(x, y, s)

    def ctext(self, x, y, s, font='Helvetica', size=10, col=INK):
        self.c.setFont(font, size); self.c.setFillColor(col); self.c.drawCentredString(x, y, s)

    def header(self, title, sub, key=False):
        self.text(M, H - M - 4, 'Lesson 5-1 · Finding the Path by Hand', 'Helvetica', 9.5, MUTE)
        self.text(M, H - M - 28, title, 'Helvetica-Bold', 19, BLUE)
        if key:
            self.c.setFillColor(RED); self.c.roundRect(W - M - 92, H - M - 33, 92, 22, 5, stroke=0, fill=1)
            self.ctext(W - M - 46, H - M - 26, 'ANSWER KEY', 'Helvetica-Bold', 10, white)
        else:
            self.text(W - M - 230, H - M - 28, 'Name ______________   Date ________', 'Helvetica', 10)
        y = H - M - 52
        for line in sub:
            self.text(M, y, line, 'Helvetica', 11)
            y -= 16
        return y

    def footer(self):
        self.ctext(W / 2, 28, 'XRP Intro to Python · learningpython.bradhouse.com', 'Helvetica', 8, MUTE)
        self.c.showPage()

    def grid(self, m, gx, gy, sp, numbers=None, paths=(), ring=(), axes=True):
        """(gx, gy) is intersection (0, 0). paths: [(points, color, dashed)], points include the start."""
        c = self.c
        pos = lambda p: (gx + p[0] * sp, gy + p[1] * sp)
        c.setStrokeColor(ROAD); c.setLineWidth(max(2.5, sp * 0.08))
        for x in range(m.cols):
            for y in range(m.rows):
                for n in ((x + 1, y), (x, y + 1)):
                    if n[0] < m.cols and n[1] < m.rows and (x, y) not in m.blocked and n not in m.blocked:
                        c.line(*pos((x, y)), *pos(n))
        for pts, col, dashed in paths:
            c.setStrokeColor(col); c.setLineWidth(max(2.5, sp * 0.06))
            c.setDash(6, 4) if dashed else c.setDash()
            for a, b in zip(pts, pts[1:]):
                c.line(*pos(a), *pos(b))
            c.setDash()
        r = sp * 0.27
        for x in range(m.cols):
            for y in range(m.rows):
                px, py = pos((x, y))
                if (x, y) in m.blocked:
                    c.setStrokeColor(RED); c.setLineWidth(max(2, sp * 0.05))
                    k = r * 0.75
                    c.line(px - k, py - k, px + k, py + k); c.line(px - k, py + k, px + k, py - k)
                    continue
                if (x, y) in ring:
                    c.setStrokeColor(ORANGE); c.setLineWidth(2.5)
                    c.circle(px, py, r + 5, stroke=1, fill=0)
                c.setFillColor(white); c.setStrokeColor(ROAD); c.setLineWidth(1.6)
                c.circle(px, py, r, stroke=1, fill=1)
                if numbers is not None and (x, y) in numbers:
                    fs = max(10, sp * 0.24)
                    self.ctext(px, py - fs * 0.35, str(numbers[(x, y)]), 'Helvetica-Bold', fs, BLUE)
        tags = [(m.start, 'S = D')] if m.start == m.dest else [(m.start, 'S'), (m.dest, 'D')]
        for p, tag in tags:
            px, py = pos(p)
            self.text(px + r * 0.8, py + r * 0.8, tag, 'Helvetica-Bold', max(9, sp * 0.15), RED)
        if axes:
            for i in range(m.cols):
                self.ctext(gx + i * sp, gy - r - 16, str(i), 'Helvetica-Bold', 10)
            for j in range(m.rows):
                self.text(gx - r - 16, gy + j * sp - 3.5, str(j), 'Helvetica-Bold', 10)
            self.ctext(gx + (m.cols - 1) * sp / 2, gy - r - 31, 'x', 'Helvetica-Oblique', 10, MUTE)
            self.text(gx - r - 32, gy + (m.rows - 1) * sp / 2 - 3.5, 'y', 'Helvetica-Oblique', 10, MUTE)

    def lines(self, y, n, x=M, w=None):
        w = w or (W - 2 * M)
        self.c.setStrokeColor(LINE); self.c.setLineWidth(0.8)
        for _ in range(n):
            y -= 24
            self.c.line(x, y, x + w, y)
        return y

    def answer(self, x, y, s):
        self.text(x, y, s, 'Helvetica-Oblique', 11, BLUE)

    def save(self):
        self.c.save()
        print('wrote', os.path.basename(self.c._filename))


# ---------------------------------------------------------------- the trap map
def trap_sheet(key):
    s = Sheet('lesson-5-1-trap-map%s.pdf' % ('-key' if key else ''), 'Lesson 5-1 trap map')
    sp = 70
    gx = (W - (TRAP.cols - 1) * sp) / 2
    # Part A
    y = s.header('Part A · Get past the wall',
                 ['The robot is at S and has to reach D. Red X: blocked, it can\'t go there.'], key)
    gy = y - 40 - (TRAP.rows - 1) * sp
    paths = [([TRAP.start] + TRAP_PATH, RED, False), ([TRAP.start, (1, 2), (2, 2)], ORANGE, True)] if key else []
    s.grid(TRAP, gx, gy, sp, paths=paths)
    y = gy - 66
    qs = ['1. Draw the shortest route from S to D.',
          '2. How many steps is it?  ______',
          '3. In one sentence: how did you find it?']
    for q in qs:
        s.text(M, y, q, 'Helvetica', 11.5); y -= 22
    if key:
        for a in ['1, 2. The red route, 9 steps. Heading straight for D (dashed) hits a dead end.',
                  '3. Any honest description: "went around the wall", "tried and backed up", ...',
                  '    Collect them: their methods start the next discussion.']:
            s.answer(M, y - 4, a); y -= 18
    else:
        s.lines(y + 10, 2)
    s.footer()
    # Part B
    y = s.header('Part B · Number the map',
                 ['On every open intersection, write the number of steps from there to D.',
                  'Then start at S and walk: always step to a neighbor one less, until you reach 0.'], key)
    gy = y - 40 - (TRAP.rows - 1) * sp
    s.grid(TRAP, gx, gy, sp, numbers=TRAP_NUM if key else {TRAP.dest: 0},
           paths=[([TRAP.start] + TRAP_PATH, RED, False)] if key else [])
    y = gy - 66
    for q in ['1. What number did S get?  ______',
              '2. Compare your map with another group. Circle any number you disagree on.',
              '3. How did your group decide each number?']:
        s.text(M, y, q, 'Helvetica', 11.5); y -= 22
    if key:
        for a in ['1. 9. The walk is the red route from Part A.',
                  '2, 3. Groups that count along one route can get wrong numbers. That is the next',
                  '    discussion: don\'t correct them yet.']:
            s.answer(M, y - 4, a); y -= 18
    else:
        s.lines(y + 10, 2)
    s.footer()
    s.save()


# ---------------------------------------------------------------- Jamie and Riley, and the line
def compare_sheet(key):
    s = Sheet('lesson-5-1-compare-grids%s.pdf' % ('-key' if key else ''), 'Lesson 5-1 compare grids')
    sp = 56
    y = s.header('Who\'s right?',
                 ['Two groups numbered the same grid from D. They don\'t agree.'], key)
    gy = y - 52 - (RING.rows - 1) * sp
    lx, rx = M + 60, W / 2 + 50
    s.ctext(lx + 1.5 * sp, y - 22, 'Jamie', 'Helvetica-Bold', 14, BLUE)
    s.ctext(rx + 1.5 * sp, y - 22, 'Riley', 'Helvetica-Bold', 14, BLUE)
    ring = DIFF if key else ()
    s.grid(RING, lx, gy, sp, numbers=JAMIE, ring=ring)
    s.grid(RING, rx, gy, sp, numbers=RILEY, ring=ring,
           paths=[(RILEY_WALK, ORANGE, True)] if key else [])
    y = gy - 66
    qs = ['1. Circle every intersection where Jamie and Riley disagree.',
          '2. Count S\'s steps to D yourself. Who is right about S?  ______',
          '3. Riley put 11 on (2, 0), right next to D. How do you think Riley numbered?',
          '4. Write a rule for numbering so the first number you write on an intersection',
          '    is always right, and you never have to change it.']
    for i, q in enumerate(qs):
        s.text(M, y, q, 'Helvetica', 11.5); y -= 20
        if key:
            continue
        if i == 2:
            y = s.lines(y + 8, 1) - 22
        if i == 4:
            y = s.lines(y + 8, 2)
    if key:
        y -= 4
        for a in ['1. (2, 0), (1, 0), S, (0, 1) and (0, 2), circled.',
                  '2. Jamie: S is 3 (left along the bottom).',
                  '3. One long walk from D, up first, around the ring, counting every step (dashed).',
                  '4. Number all the 1s before any 2s, all the 2s before any 3s, and so on.',
                  '    Then a number is never changed: nothing found later can be fewer steps.']:
            s.answer(M, y, a); y -= 18
    s.footer()

    # page 2: the line of sticky notes
    y = s.header('Keep a line',
                 ['Number the grid again, using sticky notes. Your teacher tells you which end to take from.'], key)
    steps = ['Write 0 on D. Write (3, 0) on a sticky note: that is the line.',
             'Take one note from the line (from the FRONT, or from the BACK).',
             'For each open neighbor of that intersection with no number yet:',
             '     write a number one more than it, and add a note for it to the BACK of the line.',
             'Keep going until the line is empty.']
    c = s.c
    c.setFillColor(PANEL); c.roundRect(M, y - 102, W - 2 * M, 100, 8, stroke=0, fill=1)
    yy = y - 18
    for i, t in enumerate(steps):
        lead = '' if t.startswith('     ') else '%d. ' % (i + 1 if i < 3 else i)
        s.text(M + 14, yy, lead + t.strip() if lead else '      ' + t.strip(), 'Helvetica', 11)
        yy -= 18
    y -= 120
    gy = y - 52 - (RING.rows - 1) * sp
    s.ctext(lx + 1.5 * sp, y - 22, 'Take from the front', 'Helvetica-Bold', 13, BLUE)
    s.ctext(rx + 1.5 * sp, y - 22, 'Take from the back', 'Helvetica-Bold', 13, BLUE)
    s.grid(RING, lx, gy, sp, numbers=JAMIE if key else {RING.dest: 0})
    s.grid(RING, rx, gy, sp, numbers=BACK if key else {RING.dest: 0})
    y = gy - 66
    for q in ['1. Which grid matches Jamie\'s? Which matches Riley\'s?',
              '2. Why does taking from the back go wrong?']:
        s.text(M, y, q, 'Helvetica', 11.5); y -= 20
        if not key:
            y = s.lines(y + 8, 1) - 22
    if key:
        for a in ['1. Front: Jamie\'s numbers (S is 3). Back: S is 9, like Riley.',
                  '2. The back is always the newest note, so it keeps following one route outward',
                  '    and numbers far intersections before near ones. The front is the oldest note,',
                  '    so every 1 is used before any 2: the rule from question 4.']:
            s.answer(M, y, a); y -= 18
    s.footer()
    s.save()


# ---------------------------------------------------------------- challenge cards
def cards_sheet(key):
    s = Sheet('lesson-5-1-challenge-cards%s.pdf' % ('-key' if key else ''), 'Lesson 5-1 challenge cards')
    y0 = s.header('Challenge cards', ['Cut the cards apart. Number each grid from D, then walk from S.'], key)
    cw, ch = (W - 2 * M) / 2, (y0 - 50) / 2
    c = s.c
    for i, (title, m, qs) in enumerate(CARDS):
        cx, cy = M + (i % 2) * cw, y0 - 8 - (i // 2) * ch
        c.setStrokeColor(LINE); c.setLineWidth(0.8); c.setDash(4, 3)
        c.rect(cx, cy - ch, cw, ch, stroke=1, fill=0); c.setDash()
        s.text(cx + 14, cy - 24, title, 'Helvetica-Bold', 14, BLUE)
        sp = 40
        gx = cx + (cw - (m.cols - 1) * sp) / 2
        gy = cy - 60 - (m.rows - 1) * sp - (4 - m.rows) * sp / 2
        num = m.number()
        if key:
            path = m.walk(num)
            s.grid(m, gx, gy, sp, numbers=num, axes=False,
                   paths=[([m.start] + path, RED, False)] if path else [])
        else:
            s.grid(m, gx, gy, sp, numbers={m.dest: 0}, axes=False)
        ty = cy - 60 - 3 * sp - 34
        for line in (CARD_ANSWERS[i] if key else qs):
            s.text(cx + 14, ty, line, 'Helvetica-Oblique' if key else 'Helvetica', 10.5, BLUE if key else INK)
            ty -= 15
    s.footer()
    s.save()


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    for key in (False, True):
        trap_sheet(key)
        compare_sheet(key)
        cards_sheet(key)
