"""Lesson 5-1 worksheet 1: number a grid from D the computer's way, with a to-visit list.
Writes static/printables/lesson-5-1-wave-worksheet.pdf (student sheet) and
lesson-5-1-wave-worksheet-key.pdf (answer key). The key is computed by running
the same steps the sheet gives, so the two can't disagree. Needs reportlab."""
import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIR = os.path.join(ROOT, 'static', 'printables')
W, H = letter
M = 50
INK, MUTE, LINE = black, HexColor('#6C757D'), HexColor('#868E96')
ROAD, RED, BLUE, PANEL = HexColor('#343A40'), HexColor('#D1182C'), HexColor('#22527B'), HexColor('#F1F3F5')

COLS, ROWS = 4, 4
S, D = (0, 1), (3, 1)
BLOCKED = {(2, 1), (2, 2)}
BOXES = 16          # more boxes than intersections, so the count gives nothing away


def run_steps():
    """Follow the sheet's steps exactly. Returns numbers, list order, and one row per current intersection."""
    number = {D: 0}
    to_visit = [D]
    log = []
    i = 0
    while i < len(to_visit):                       # stop: every filled box crossed out
        cur = to_visit[i]                          # step 1: first box not crossed out
        i += 1
        x, y = cur
        new = []
        for n in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:   # left, right, down, up
            if 0 <= n[0] < COLS and 0 <= n[1] < ROWS and n not in BLOCKED and n not in number:
                number[n] = number[cur] + 1        # step 3
                to_visit.append(n)                 # step 4
                new.append(n)
        log.append((cur, new))
    return number, to_visit, log


def walk(number):
    path, cur = [], S
    while cur != D:
        x, y = cur
        for n in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
            if number.get(n) == number[cur] - 1:
                cur = n
                break
        path.append(cur)
    return path


NUMBER, ORDER, LOG = run_steps()
PATH = walk(NUMBER)
assert NUMBER[S] == len(PATH)


def pt(p):
    return '(%d, %d)' % p


class Sheet:
    def __init__(self, path, title):
        self.c = canvas.Canvas(path, pagesize=letter)
        self.c.setTitle(title)

    def text(self, x, y, s, font='Helvetica', size=10, col=INK):
        self.c.setFont(font, size); self.c.setFillColor(col); self.c.drawString(x, y, s)

    def ctext(self, x, y, s, font='Helvetica', size=10, col=INK):
        self.c.setFont(font, size); self.c.setFillColor(col); self.c.drawCentredString(x, y, s)

    def grid(self, gx, gy, sp, numbers=None, path=None, labels=True):
        """Grid with (0, 0) at bottom-left. Blocked intersections: lines removed, red X."""
        c = self.c
        pos = lambda p: (gx + p[0] * sp, gy + p[1] * sp)
        c.setStrokeColor(ROAD); c.setLineWidth(5)
        for x in range(COLS):
            for y in range(ROWS):
                for n in [(x + 1, y), (x, y + 1)]:
                    if n[0] < COLS and n[1] < ROWS and (x, y) not in BLOCKED and n not in BLOCKED:
                        c.line(*pos((x, y)), *pos(n))
        if path:
            c.setStrokeColor(RED); c.setLineWidth(3.5)
            prev = S
            for p in path:
                c.line(*pos(prev), *pos(p)); prev = p
        r = sp * 0.27
        for x in range(COLS):
            for y in range(ROWS):
                px, py = pos((x, y))
                if (x, y) in BLOCKED:
                    c.setStrokeColor(RED); c.setLineWidth(3)
                    k = r * 0.75
                    c.line(px - k, py - k, px + k, py + k); c.line(px - k, py + k, px + k, py - k)
                    continue
                c.setFillColor(white); c.setStrokeColor(ROAD); c.setLineWidth(1.6)
                c.circle(px, py, r, stroke=1, fill=1)
                if numbers is not None and (x, y) in numbers:
                    self.ctext(px, py - 6, str(numbers[(x, y)]), 'Helvetica-Bold', 17, BLUE)
                if labels is False and (x, y) in (S, D):
                    pass
        if numbers is not None:
            for p, tag in ((S, 'S'), (D, 'D')):
                px, py = pos(p)
                self.text(px + r * 0.75, py + r * 0.75, tag, 'Helvetica-Bold', 11, RED)
        for i in range(COLS):
            self.ctext(gx + i * sp, gy - sp * 0.27 - 16, str(i), 'Helvetica-Bold', 10)
        for j in range(ROWS):
            self.text(gx - sp * 0.27 - 18, gy + j * sp - 3.5, str(j), 'Helvetica-Bold', 10)
        self.ctext(gx + (COLS - 1) * sp / 2, gy - sp * 0.27 - 31, 'x', 'Helvetica-Oblique', 10, MUTE)
        self.text(gx - sp * 0.27 - 34, gy + (ROWS - 1) * sp / 2 - 3.5, 'y', 'Helvetica-Oblique', 10, MUTE)

    def boxes(self, x, y, entries=None, crossed=0):
        """The to-visit list: two rows of 8 boxes, filled left to right, top row first."""
        c = self.c
        bw, bh, gap = 61, 30, 3
        for k in range(BOXES):
            bx = x + (k % 8) * (bw + gap)
            by = y - (k // 8) * (bh + 10)
            c.setStrokeColor(LINE); c.setLineWidth(1)
            c.setFillColor(white); c.rect(bx, by - bh, bw, bh, stroke=1, fill=1)
            if entries and k < len(entries):
                self.ctext(bx + bw / 2, by - bh / 2 - 4, entries[k], 'Helvetica', 11, BLUE)
                if k < crossed:
                    c.setStrokeColor(BLUE); c.setLineWidth(1.3)
                    c.line(bx + 6, by - bh / 2 - 0.5, bx + bw - 6, by - bh / 2 - 0.5)
        return y - 2 * bh - 10

    def steps_panel(self, x, y, w, ready=None):
        c = self.c
        h = 318
        c.setFillColor(PANEL); c.setStrokeColor(PANEL)
        c.roundRect(x, y - h, w, h, 8, stroke=0, fill=1)
        tx = x + 12
        self.text(tx, y - 20, 'Get ready', 'Helvetica-Bold', 11.5, BLUE)
        ready = ready or ['Write S on %s and D on %s.' % (pt(S), pt(D)),
                          'Write 0 on D.',
                          'Write %s in the first box of the list.' % pt(D)]
        yy = y - 38
        for s in ready:
            self.text(tx, yy, '•  ' + s, size=10); yy -= 15
        yy -= 8
        self.text(tx, yy, 'Repeat', 'Helvetica-Bold', 11.5, BLUE)
        yy -= 18
        lh = 13.5
        # 1: take the front of the list
        self.text(tx, yy, '1.', 'Helvetica-Bold', 10)
        self.text(tx + 15, yy, 'Cross out the first box that isn\'t', size=10); yy -= lh
        self.text(tx + 15, yy, 'crossed out. Its intersection is now', size=10); yy -= lh
        self.text(tx + 15, yy, 'the current intersection.', size=10); yy -= lh + 5
        # 2: the loop over neighbors, with its body nested under it
        self.text(tx, yy, '2.', 'Helvetica-Bold', 10)
        self.text(tx + 15, yy, 'For each neighbor of the current', size=10); yy -= lh
        self.text(tx + 15, yy, 'intersection, skipping blocked or', size=10); yy -= lh
        self.text(tx + 15, yy, 'numbered ones, do the following:', size=10); yy -= lh + 4
        top = yy + 10
        sub = [('a.', ['Write a number on it: one more than', 'the current intersection\'s number.']),
               ('b.', ['Write its coordinates in the next', 'empty box of the to-visit list.'])]
        nx = tx + 26
        for tag, lines in sub:
            self.text(nx, yy, tag, 'Helvetica-Bold', 10)
            for k, l in enumerate(lines):
                self.text(nx + 14, yy, l, size=10); yy -= lh
            yy -= 4
        c.setStrokeColor(BLUE); c.setLineWidth(2.5)
        c.line(tx + 18, top, tx + 18, yy + 10)
        self.text(tx + 15, yy - 2, 'Check neighbors left, right, down, up.', 'Helvetica-Oblique', 8.5, MUTE)
        yy -= 22
        self.text(tx, yy, 'Stop when every filled box', 'Helvetica-Bold', 10)
        self.text(tx, yy - lh, 'is crossed out.', 'Helvetica-Bold', 10)
        return yy - lh - 12

    def footer(self):
        self.ctext(W / 2, 30, 'XRP Intro to Python · learningpython.bradhouse.com', size=8, col=MUTE)
        self.c.showPage(); self.c.save()


def student():
    s = Sheet(os.path.join(OUT_DIR, 'lesson-5-1-wave-worksheet.pdf'), 'Lesson 5-1 · The wave, the computer\'s way')
    s.text(M, H - 58, 'Lesson 5-1 · The wave, the computer\'s way', 'Helvetica-Bold', 17)
    s.text(M, H - 82, 'Name: ________________________________', size=10)
    s.text(W - M - 160, H - 82, 'Date: ______________', size=10)
    s.text(M, H - 106, 'Number every intersection with its steps to D, one intersection at a time.', size=10.5)
    s.grid(M + 48, H - 410, 72)
    s.steps_panel(M + 290, H - 124, W - M - (M + 290))
    y = H - 484
    s.text(M, y, 'To-visit list', 'Helvetica-Bold', 11.5, BLUE)
    s.text(M + 86, y, 'Add to the end. Take from the front.', size=9.5, col=MUTE)
    y = s.boxes(M, y - 10)
    y -= 34
    s.text(M, y, 'Then', 'Helvetica-Bold', 11.5, BLUE)
    s.text(M, y - 18, 'From S, draw the path: keep stepping to a neighbor one less, until you reach 0.', size=10)
    s.text(M, y - 42, 'How many steps is it from S to D?  ______', size=10)
    s.text(M, y - 66, 'Which intersection got a bigger number than S? Why does it still get one?', size=10)
    c = s.c; c.setStrokeColor(LINE); c.setLineWidth(0.7)
    for k in range(2):
        c.line(M, y - 92 - 22 * k, W - M, y - 92 - 22 * k)
    s.footer()


def key():
    s = Sheet(os.path.join(OUT_DIR, 'lesson-5-1-wave-worksheet-key.pdf'), 'Lesson 5-1 · Wave worksheet answer key')
    s.text(M, H - 58, 'Lesson 5-1 · The wave, the computer\'s way', 'Helvetica-Bold', 17)
    s.text(W - M - 96, H - 58, 'ANSWER KEY', 'Helvetica-Bold', 12, RED)
    s.text(M, H - 82, 'Every intersection numbered from D, with the path from S in red.', size=10.5)
    s.grid(M + 48, H - 380, 72, numbers=NUMBER, path=PATH)
    # visit table
    tx, ty = M + 300, H - 106
    s.text(tx, ty, 'One current intersection per row', 'Helvetica-Bold', 11.5, BLUE)
    ty -= 18
    s.text(tx, ty, '#', 'Helvetica-Bold', 9); s.text(tx + 18, ty, 'Current', 'Helvetica-Bold', 9)
    s.text(tx + 70, ty, 'Newly numbered', 'Helvetica-Bold', 9)
    ty -= 4
    c = s.c
    for n, (cur, new) in enumerate(LOG, 1):
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(tx, ty, W - M, ty)
        ty -= 14
        s.text(tx, ty + 3.5, str(n), size=9)
        s.text(tx + 18, ty + 3.5, pt(cur), size=9)
        txt = ', '.join('%s: %d' % (pt(p), NUMBER[p]) for p in new) or 'nothing new'
        s.text(tx + 70, ty + 3.5, txt, size=9, col=INK if new else MUTE)
    y = H - 470
    s.text(M, y, 'To-visit list, finished', 'Helvetica-Bold', 11.5, BLUE)
    s.text(M + 150, y, 'Neighbors in the order left, right, down, up. Other orders give the same numbers.',
           size=9, col=MUTE)
    y = s.boxes(M, y - 10, [pt(p) for p in ORDER], crossed=len(ORDER))
    y -= 34
    s.text(M, y, 'Then', 'Helvetica-Bold', 11.5, BLUE)
    s.text(M, y - 18, 'Path: ' + ', '.join(pt(p) for p in PATH) + '   (%d steps).' % len(PATH), size=10)
    s.text(M, y - 33, 'At S both (1, 1) and (0, 0) are 4; either is right, and both give %d steps.' % len(PATH),
           size=9.5, col=MUTE)
    s.text(M, y - 57, '(0, 2) got a 6, bigger than S. The wave doesn\'t look for S: it numbers everything it can reach.',
           size=10)
    s.footer()


if __name__ == '__main__':
    student()
    key()
    print('S =', NUMBER[S], 'path', PATH)
