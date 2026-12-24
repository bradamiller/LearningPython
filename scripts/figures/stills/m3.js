/* Stills for the Module 3 decks. node scripts/figures/stills/m3.js */
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');

// Several drawings of one program side by side, a heading over each.
// runs: [[heading, opts, extra], ...]; extra goes to coderun (lines, shell, ...).
function row(file, program, runs, {w = 360, gap = 26, size = 19, desc = '', cols = runs.length, ...rest} = {}) {
  let body = '';
  let W = 0;
  let y = 0;
  let x = 0;
  let high = 0;
  runs.forEach(([heading, opts, extra = {}], n) => {
    if (n && n % cols === 0) { y += high + 22; x = 0; high = 0; }
    S.coderun('tmp-row.svg', extra.program || program, {opts, w, shell: false, vars: false, ...rest, ...extra});
    const f = path.join(S.OUT, 'tmp-row.svg');
    const svg = fs.readFileSync(f, 'utf8').replace(/<style>[\s\S]*?<\/style>/, '').replace(/<desc>[\s\S]*?<\/desc>/, '').trim();
    fs.unlinkSync(f);
    const wide = Number(svg.match(/viewBox="0 0 ([\d.]+)/)[1]);
    const [b, h] = S.place(svg, x, y + 34, wide);
    body += S.words(x + 4, y + 22, heading, {size}) + b;
    x += wide + gap;
    W = Math.max(W, x - gap);
    high = Math.max(high, h + 34);
  });
  S.save(file, W, y + high, body, desc);
}

/* ---------- 3-0 and 3-1 ---------- */
S.coderun('s3-1-grid-start.svg', 'arrive', {lines: 0, desc: 'A taped grid. The robot is on a segment, between two intersections, facing the next one.'});
S.coderun('s3-1-sensors-on.svg', 'arrive', {opts: {from: 'sensors'}, lines: 0, desc: 'The robot with both sensors on the tape of the crossing line.'});
const starts = [['Between two', {from: 'between'}], ['Its center on one', {from: 'center'}], ['Its sensors on one', {from: 'sensors'}]];
row('s3-1-starts.svg', 'arrive', starts, {lines: 0, desc: 'Three places to start on the same line of the grid.'});
row('s3-1-stops.svg', 'arrive', starts, {desc: 'Where the robot is after two calls, for each start, with its path behind it.'});
S.coderun('s3-1-count-3.svg', 'several', {opts: {n: 3}, vars: false, desc: 'The robot on the third intersection, and the shell: Intersection 1 of 3, 2 of 3, 3 of 3, Parked.'});
S.coderun('s3-1-count-4-start.svg', 'several', {opts: {n: 4}, lines: 0, desc: 'The robot on an intersection with three more ahead of it.'});
S.coderun('s3-1-count-4.svg', 'several', {opts: {n: 4}, vars: false, desc: 'The robot past the end of the tape. The shell stops at Intersection 4 of 4.'});

/* ---------- 3-2 ---------- */
S.coderun('s3-2-route-start.svg', 'route', {lines: 0, desc: 'The grid with three places marked A, B and C.'});
row('s3-2-route-a-b.svg', 'route', [
  ['A: drive 2, turn clockwise, drive 2', {a: 2, turn: -1, b: 2}],
  ['B: drive 3, turn counterclockwise, drive 1', {a: 3, turn: 1, b: 1}],
], {w: 420, gap: 40, desc: 'The robot parked at A, and the robot parked at B.'});
// The talk-about-it question: the robot already faces left. Not a program on the page.
const core = S.part('codeRunCore.js');
core.PROGRAMS.left = {...core.PROGRAMS.route, marks: [], options: {}, start: () => ({x: 60, y: 60, h: 180}), lines: () => ['turn_clockwise()'],
  *run() { yield {line: 0, move: {deg: -90}, note: ''}; }};
S.coderun('s3-2-facing-left.svg', 'left', {lines: 0, desc: 'The robot on an intersection, facing left.'});
S.coderun('s3-2-facing-left-turned.svg', 'left', {desc: 'After one clockwise turn the robot faces away from you.'});
row('s3-2-around.svg', 'around', [1, 2, 3, 4].map((n) => [n === 1 ? '1 turn' : `${n} turns`, {n}]), {w: 300, gap: 22, desc: 'Where the robot goes after one, two, three and four clockwise turns.'});

/* ---------- 3-3: never the loop, which only the teacher copy shows ---------- */
S.coderun('s3-3-square-start.svg', 'square', {opts: {side: 2}, lines: 0, desc: 'The robot on the corner of the grid nearest you, facing away.'});
// 1 line for SIDE, 8 steps for each side, then the print that starts side 3
S.coderun('s3-3-side-3.svg', 'square', {opts: {side: 2}, lines: 18, vars: false, desc: 'The robot on the opposite corner of the square, facing you. The shell has just said Side 3 of 4.'});
S.coderun('s3-3-side-setting-3.svg', 'square', {opts: {side: 3}, vars: false, side: 300, desc: 'The finished square with SIDE set to 3. The shell shows four sides of three intersections each, then Square complete!'});
