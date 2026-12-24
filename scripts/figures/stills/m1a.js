// Stills for the slides of lessons 1-1 to 1-4. See lib.js.
//   node scripts/figures/stills/m1a.js
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');

const read = (f) => fs.readFileSync(path.join(S.OUT, f), 'utf8').trim();
// Several stills in a row (or in rows), each with a label above it.
function sheet(file, panels, {w = 620, cols = panels.length, gap = 24, size = 24, desc = ''} = {}) {
  const top = size + 18;
  let body = '';
  let rowH = 0;
  let y = 0;
  panels.forEach(([label, svg], i) => {
    const c = i % cols;
    if (i && c === 0) { y += rowH + gap; rowH = 0; }
    const x = c * (w + gap);
    const [b, h] = S.place(svg, x, y + top, w);
    body += S.words(x + w / 2, y + size + 2, label, {size, anchor: 'middle'}) + b;
    rowH = Math.max(rowH, h + top);
  });
  S.save(file, cols * w + (cols - 1) * gap, y + rowH, body, desc);
}

/* ---------- 1-1: Straight 20, then 20 or -20 ---------- */
S.coderun('part-first-20.svg', 'first', {opts: {back: 20}, w: 620});
S.coderun('part-first-back.svg', 'first', {opts: {back: -20}, w: 620});
sheet('s1-1-first-program.svg', [['Program A', read('part-first-20.svg')], ['Program B', read('part-first-back.svg')]],
  {desc: 'The robot after the program. After Straight 20, Straight 20 it stops 40 cm from its start mark. After Straight 20, Straight -20 it is back on its start mark.'});

// The middle of each view in the lesson page's own still, so the angle is readable from the back row.
const gyro = fs.readFileSync(path.join(__dirname, '../../../static/img/lesson-01/gyro-heading-sim-still.svg'), 'utf8').trim();
const view = (x) => gyro.replace('viewBox="0 0 1384 400"', `viewBox="${x} 36 370 336"`);
sheet('s1-1-heading.svg', [['Turned left 90 degrees', view(118)], ['Sitting still, with drift', view(822)]],
  {desc: 'The robot from above. Left: it has turned 90 degrees to the left, and the heading reads 90. Right: it has not moved, but the heading has drifted to 9.'});

/* ---------- 1-2 and 1-4: shapes ---------- */
const {ShapeSim} = S.part('ShapeSims.js');
const rad = (d) => (d * Math.PI) / 180;
// A finished run: `repeat` times Straight side, Turn turn.
function shape(variant, settings, repeat, side, turn) {
  let x = 0; let y = 0; let h = 0;
  const trail = [[0, 0]];
  for (let i = 0; i < repeat; i++) { x += side * Math.cos(rad(h)); y += side * Math.sin(rad(h)); trail.push([x, y]); h += turn; }
  const run = {phase: 'done', i: repeat * 2, p: 0, x, y, h, turned: h, trail};
  return S.simSvg(S.renderWith(ShapeSim, {variant}, {state: [settings, run, []]}));
}
const free = (n, side, turn) => shape('free', {repeat: n, side, turn}, n, side, turn);
const poly = (n, side) => shape('polygon', {sides: n, side}, n, side, 360 / n);

S.save('s1-2-triangle-at-90.svg', 680, 400, S.place(free(3, 20, 90), 0, 0, 680)[0],
  'Repeat 3, Straight 20, Turn 90: three sides of a square. The robot stops one side away from its start mark.');
// The middle of the drawing, so three fit side by side at a readable size.
const mid = (svg) => svg.replace('viewBox="0 0 680 400"', 'viewBox="140 0 400 400"');
sheet('s1-2-closed-shapes.svg', [['3 sides, turn 120', mid(free(3, 20, 120))], ['5 sides, turn 72', mid(free(5, 20, 72))], ['8 sides, turn 45', mid(free(8, 20, 45))]],
  {w: 420, desc: 'Three closed shapes drawn by the robot: a triangle, a pentagon and an octagon.'});
// 1-4: two calls that aren't in the lesson's test list, then the three that are.
sheet('s1-4-polygon-two-calls.svg', [['polygon (4, 30)', poly(4, 30)], ['polygon (5, 20)', poly(5, 20)]],
  {desc: 'One function, two calls: a square with 30 cm sides and a pentagon with 20 cm sides.'});
sheet('s1-4-polygon-tests.svg', [['polygon (3, 30)', mid(poly(3, 30))], ['polygon (6, 20)', mid(poly(6, 20))], ['polygon (8, 15)', mid(poly(8, 15))]],
  {w: 420, desc: 'The three test calls: a triangle, a hexagon and an octagon, all closed.'});

/* ---------- 1-3: three squares from one block ---------- */
S.coderun('s1-3-three-squares.svg', 'callblock', {w: 760, desc: 'The robot has drawn three 20 cm squares in a row, with a 30 cm drive between them.'});
S.coderun('s1-3-three-small-squares.svg', 'callblock', {opts: {look: 'show', cm: 10}, w: 760, desc: 'The same three squares, now 10 cm on a side.'});
