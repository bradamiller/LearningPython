"""Lesson 5-3: the wave worksheet with an open grid, so the teacher can mark S, D and the
blocked intersections differently on each copy and every student gets their own problem.
Writes static/printables/lesson-5-3-your-own-wave-worksheet.pdf. No answer key: each sheet
is different, and the student's own bfs_distances() checks it (Lesson 5-3, Step 3).
Reuses the Lesson 5-1 sheet's drawing code. Needs reportlab."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lesson_5_1_wave_worksheet as w1

w1.BLOCKED = set()          # an open grid: the teacher adds the X's by hand
M, W, H = w1.M, w1.W, w1.H


def student():
    s = w1.Sheet(os.path.join(w1.OUT_DIR, 'lesson-5-3-your-own-wave-worksheet.pdf'),
                 'Lesson 5-3 · Your own wave')
    s.text(M, H - 58, 'Lesson 5-3 · Your own wave', 'Helvetica-Bold', 17)
    s.text(M, H - 82, 'Name: ________________________________', size=10)
    s.text(W - M - 160, H - 82, 'Date: ______________', size=10)
    s.text(M, H - 106, 'Your teacher marked the blocked intersections with an X, and wrote S and D here:',
           size=10.5)
    s.text(M, H - 130, 'S = ( ____ , ____ )', 'Helvetica-Bold', 11.5, w1.RED)
    s.text(M + 150, H - 130, 'D = ( ____ , ____ )', 'Helvetica-Bold', 11.5, w1.RED)
    s.grid(M + 48, H - 434, 72)
    s.steps_panel(M + 290, H - 148, W - M - (M + 290),
                  ready=['Write S and D on the grid.',
                         'Write 0 on D.',
                         'Write D\'s coordinates in the first box.'])
    y = H - 508
    s.text(M, y, 'To-visit list', 'Helvetica-Bold', 11.5, w1.BLUE)
    s.text(M + 86, y, 'Add to the end. Take from the front.', size=9.5, col=w1.MUTE)
    y = s.boxes(M, y - 10)
    y -= 34
    s.text(M, y, 'Then', 'Helvetica-Bold', 11.5, w1.BLUE)
    s.text(M, y - 18, 'From S, draw the path: keep stepping to a neighbor one less, until you reach 0.', size=10)
    s.text(M, y - 42, 'How many steps is it from S to D?  ______   (If S has no number, write: no path.)',
           size=10)
    s.footer()


if __name__ == '__main__':
    student()
