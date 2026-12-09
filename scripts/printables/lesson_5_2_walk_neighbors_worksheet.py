"""Lesson 5-2 worksheet 2: the walk downhill and the neighbors, on paper.
Writes static/printables/lesson-5-2-walk-and-neighbors-worksheet.pdf (student sheet) and
lesson-5-2-walk-and-neighbors-worksheet-key.pdf (answer key). Part A walks downhill on grids
that are already numbered (the code for it is in Lesson 5-3); Part B works out the neighbors
and the four bounds checks that get_neighbors() uses. The key's numbers, path and neighbors are
computed here, so the two can't disagree. Needs reportlab."""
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

# Part A grid 1: a tie at S.  Part A grid 2: S walled in, so no path.
A1 = dict(cols=4, rows=4, S=(0, 0), D=(3, 3), blocked={(1, 1), (2, 2)})
A2 = dict(cols=3, rows=3, S=(0, 0), D=(2, 2), blocked={(1, 0), (0, 1)})
# Part B: neighbors on a 4 by 4 grid
B_ROWS = [((1, 2), 'middle'), ((0, 0), 'corner'), ((3, 1), 'side')]
B_BLOCKED = (1, 1)


def order(p):
    x, y = p
    return [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]      # left, right, down, up


def numbers(g):
    n = {g['D']: 0}
    q = [g['D']]
    while q:
        cur = q.pop(0)
        for nb in order(cur):
            if (0 <= nb[0] < g['cols'] and 0 <= nb[1] < g['rows'] and nb not in g['blocked']
                    and nb not in n):
                n[nb] = n[cur] + 1
                q.append(nb)
    return n


def walk(g, n):
    if g['S'] not in n:
        return None
    path, cur = [], g['S']
    while cur != g['D']:
        for nb in order(cur):
            if n.get(nb) == n[cur] - 1:
                cur = nb
                break
        path.append(cur)
    return path


N1, N2 = numbers(A1), numbers(A2)
P1, P2 = walk(A1, N1), walk(A2, N2)
assert N1[A1['S']] == len(P1) and P2 is None
TIE = [nb for nb in order(A1['S']) if N1.get(nb) == N1[A1['S']] - 1]
assert len(TIE) == 2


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

    def lines(self, x, y, w, n, gap=22):
        c = self.c; c.setStrokeColor(LINE); c.setLineWidth(0.7)
        for k in range(n):
            c.line(x, y - k * gap, x + w, y - k * gap)

    def grid(self, g, n, gx, gy, sp, path=None):
        """Grid with (0, 0) at bottom-left. Blocked intersections: lines removed, red X."""
        c = self.c
        cols, rows, blocked = g['cols'], g['rows'], g['blocked']
        pos = lambda p: (gx + p[0] * sp, gy + p[1] * sp)
        c.setStrokeColor(ROAD); c.setLineWidth(4)
        for x in range(cols):
            for y in range(rows):
                for nb in [(x + 1, y), (x, y + 1)]:
                    if nb[0] < cols and nb[1] < rows and (x, y) not in blocked and nb not in blocked:
                        c.line(*pos((x, y)), *pos(nb))
        if path:
            c.setStrokeColor(RED); c.setLineWidth(3.5)
            prev = g['S']
            for p in path:
                c.line(*pos(prev), *pos(p)); prev = p
        r = 13
        for x in range(cols):
            for y in range(rows):
                px, py = pos((x, y))
                if (x, y) in blocked:
                    c.setStrokeColor(RED); c.setLineWidth(3)
                    k = r * 0.75
                    c.line(px - k, py - k, px + k, py + k); c.line(px - k, py + k, px + k, py - k)
                    continue
                c.setFillColor(white); c.setStrokeColor(ROAD); c.setLineWidth(1.5)
                c.circle(px, py, r, stroke=1, fill=1)
                if (x, y) in n:
                    self.ctext(px, py - 5, str(n[(x, y)]), 'Helvetica-Bold', 14, BLUE)
        for p, tag in ((g['S'], 'S'), (g['D'], 'D')):
            px, py = pos(p)
            self.text(px + 11, py + 11, tag, 'Helvetica-Bold', 11, RED)
        for i in range(cols):
            self.ctext(gx + i * sp, gy - r - 14, str(i), 'Helvetica-Bold', 9)
        for j in range(rows):
            self.text(gx - r - 14, gy + j * sp - 3, str(j), 'Helvetica-Bold', 9)
        self.ctext(gx + (cols - 1) * sp / 2, gy - r - 27, 'x', 'Helvetica-Oblique', 9, MUTE)
        self.text(gx - r - 28, gy + (rows - 1) * sp / 2 - 3, 'y', 'Helvetica-Oblique', 9, MUTE)

    def header(self, key):
        self.text(M, H - 58, 'Lesson 5-2 · The walk and the neighbors', 'Helvetica-Bold', 17)
        if key:
            self.text(W - M - 96, H - 58, 'ANSWER KEY', 'Helvetica-Bold', 12, RED)
        else:
            self.text(M, H - 82, 'Name: ________________________________', size=10)
            self.text(W - M - 160, H - 82, 'Date: ______________', size=10)

    def part_a(self, key):
        y = H - 112
        self.text(M, y, 'Part A · Walk downhill', 'Helvetica-Bold', 13, BLUE)
        self.text(M, y - 17, 'The numbers are done. From S, step to a neighbor one less, until you reach 0. '
                  'Check neighbors left, right, down, up.', size=10)
        self.grid(A1, N1, M + 40, y - 172, 40, path=P1 if key else None)
        bx = M + 235
        self.text(bx, y - 44, '1.  Write the path, leaving S out:', size=10.5)
        if key:
            self.text(bx + 14, y - 64, '[' + ', '.join(pt(p) for p in P1[:3]) + ',', 'Courier', 9.5, BLUE)
            self.text(bx + 14, y - 78, ' ' + ', '.join(pt(p) for p in P1[3:]) + ']', 'Courier', 9.5, BLUE)
        else:
            self.lines(bx + 14, y - 70, W - M - bx - 14, 2)
        self.text(bx, y - 104, '2.  S has two neighbors that are one less. Does it matter', size=10.5)
        self.text(bx + 14, y - 118, 'which one you step to? Why?', size=10.5)
        if key:
            self.text(bx + 14, y - 138, 'No. %s and %s are both %d: either way is %d steps.'
                      % (pt(TIE[0]), pt(TIE[1]), N1[A1['S']] - 1, len(P1)), size=9.5, col=BLUE)
            self.text(bx + 14, y - 152, 'There can be more than one shortest path.', size=9.5, col=BLUE)
        else:
            self.lines(bx + 14, y - 140, W - M - bx - 14, 2)
        self.text(bx, y - 182, '3.  How many steps?  %s     Which number told you?  %s'
                  % (('%d' % len(P1)) if key else '____', 'S\'s, %d' % N1[A1['S']] if key else '____'),
                  size=10.5)

        y -= 232
        self.grid(A2, N2, M + 40, y - 72, 36)
        self.text(bx, y - 4, '4.  On this grid, S has no number.', size=10.5)
        self.text(bx + 14, y - 18, 'What does that tell the planner?', size=10.5)
        self.text(bx + 14, y - 32, 'What should the planner return?', size=10.5)
        if key:
            self.text(bx + 14, y - 54, 'The wave never reached S: it is walled in, so there', size=9.5, col=BLUE)
            self.text(bx + 14, y - 68, 'is no path. The planner returns an empty list, [ ].', size=9.5, col=BLUE)
        else:
            self.lines(bx + 14, y - 56, W - M - bx - 14, 2)
        return y - 130

    def part_b(self, y, key):
        self.text(M, y, 'Part B · Find the neighbors', 'Helvetica-Bold', 13, BLUE)
        self.text(M, y - 17, 'A 4 by 4 grid: x and y both run from 0 to 3. Write the four intersections around each one,',
                  size=10)
        self.text(M, y - 31, 'then cross out any that are off the grid.', size=10)
        heads = ['Intersection', 'Left (x - 1, y)', 'Right (x + 1, y)', 'Down (x, y - 1)', 'Up (x, y + 1)']
        cw = (W - 2 * M) / 5
        ty, rh = y - 50, 22
        c = self.c
        c.setFillColor(PANEL); c.rect(M, ty - rh + 7, W - 2 * M, rh, fill=1, stroke=0)
        for i, h in enumerate(heads):
            self.text(M + 6 + i * cw, ty - 9, h, 'Helvetica-Bold', 9.5)
        for r, (p, kind) in enumerate(B_ROWS):
            yy = ty - (r + 1) * rh
            self.text(M + 6, yy - 9, '%s  %s' % (pt(p), kind), size=10.5)
            if key:
                for i, nb in enumerate(order(p)):
                    off = not (0 <= nb[0] < 4 and 0 <= nb[1] < 4)
                    tx = M + 6 + (i + 1) * cw
                    self.text(tx, yy - 9, pt(nb), size=10.5, col=MUTE if off else BLUE)
                    if off:
                        c.setStrokeColor(RED); c.setLineWidth(1.2)
                        c.line(tx - 2, yy - 5.5, tx + 38, yy - 5.5)
            c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, yy - rh + 7, W - M, yy - rh + 7)
        q = ty - 4 * rh - 14
        self.text(M, q, '5.  Each direction can fall off one edge of the grid. Finish each check so it is true only',
                  size=10.5)
        self.text(M + 14, q - 14, 'when that neighbor is on the grid:', size=10.5)
        answers = ['x > 0', 'x < 3', 'y > 0', 'y < 3']
        names = ['left:', 'right:', 'down:', 'up:']
        for i in range(4):
            tx = M + 30 + (i % 2) * 240
            ty2 = q - 36 - (i // 2) * 22
            self.text(tx, ty2, names[i], 'Courier', 11)
            self.text(tx + 56, ty2, answers[i] if key else answers[i][0] + ' ____ ____', 'Courier-Bold' if key else 'Courier',
                      11, BLUE if key else INK)
        q -= 80
        self.text(M, q, '6.  If %s is blocked, which neighbor of (1, 2) is skipped?  %s'
                  % (pt(B_BLOCKED), '(1, 1), the down one' if key else '______________'), size=10.5)
        self.text(M, q - 18, '     What does each direction\'s check need now?', size=10.5)
        if key:
            self.text(M + 14, q - 36, 'One more test: the neighbor must not be blocked. For example, left becomes',
                      size=9.5, col=BLUE)
            self.text(M + 14, q - 50, 'x > 0 and (x - 1, y) not in BLOCKED.', 'Courier', 9.5, BLUE)
        else:
            self.lines(M + 14, q - 40, W - 2 * M - 14, 1)

    def footer(self):
        self.ctext(W / 2, 16, 'XRP Intro to Python · learningpython.bradhouse.com', size=8, col=MUTE)
        self.c.showPage(); self.c.save()


def make(key):
    name = 'lesson-5-2-walk-and-neighbors-worksheet%s.pdf' % ('-key' if key else '')
    s = Sheet(os.path.join(OUT_DIR, name),
              'Lesson 5-2 · The walk and the neighbors%s' % (' answer key' if key else ''))
    s.header(key)
    y = s.part_a(key)
    s.part_b(y, key)
    s.footer()


if __name__ == '__main__':
    make(False)
    make(True)
    print('A1: S =', N1[A1['S']], 'path', P1, 'tie', TIE)
