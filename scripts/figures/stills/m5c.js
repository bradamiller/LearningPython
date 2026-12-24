/* Slide stills for Lessons 5-5 to 5-7. node scripts/figures/stills/m5c.js, then copy
   the ones the decks use into scripts/slides/decks/m5/fig/ */
const S = require('./lib.js');
const {detectRun} = S.part('waveCore.js');
const {DetectSim} = S.part('ObstacleSims.js');
const {fmtList} = S.part('gridCore.js');

const STOPS = {once: [[3, 3]], until: [[3, 3]], stops: [[1, 3], [3, 3], [3, 0], [0, 0]]};
const noPicks = (s) => s.replace(/<(circle|rect)[^>]*turnSim__pick[^>]*(\/>|><\/\1>)/g, '').replace(/<g class="turnSim__pick"[\s\S]*?<\/g>/g, '');
// A long printed line broken between two intersections
const wrap = (line, cols) => {
  const out = [];
  let rest = line;
  while (rest.length > cols) {
    let cut = rest.lastIndexOf(' (', cols);
    if (cut < cols / 2) cut = rest.lastIndexOf(' ', cols);
    out.push(rest.slice(0, cut));
    rest = '    ' + rest.slice(cut + 1);
  }
  return [...out, rest].join('\n');
};
/* <DetectSim mode> after event `at`: an index, or a function that finds it (the
   last match). board: only the grid. Otherwise BLOCKED, the counts and the last
   `lines` printed lines stand beside it. */
function detect(file, mode, {boxes, known = [], at = -1, board = false, lines = 6, w = 400, side = 620, desc = ''}) {
  const events = detectRun({mode, boxes, known, stops: STOPS[mode]});
  const i = typeof at === 'number' ? at : events.reduce((m, e, n) => (at(e) ? n : m), -1);
  if (typeof at !== 'number' && i < 0) throw new Error(`${file}: no such moment`);
  const st = {boxes, runs: [], known, i, run: false, busy: false, t: 0};
  const svg = noPicks(S.simSvg(S.renderWith(DetectSim, {mode}, {ref: [st]})));
  let [body, H] = S.place(svg, 0, 0, w);
  if (board) { S.save(file, w, H, body, desc); return; }
  const e = i < 0 ? {blocked: known, steps: 0, reroutes: 0} : events[i];
  const x = w + 24;
  let y = 4;
  const [b1, h1] = S.varBoxes(x, y, side, [['The list', {BLOCKED: fmtList(e.blocked)}]], 20);
  body += b1; y += h1 + 4;
  if (mode !== 'once') { const [b, h] = S.varBoxes(x, y, side, [['So far', {steps: e.steps, reroutes: e.reroutes}]], 20); body += b; y += h + 4; }
  const said = events.slice(0, i + 1).filter((q) => q.text).map((q) => wrap(q.text, 48)).slice(-lines);
  if (said.length) { const [b, h] = S.shellBox(x, y, side, said, '', {size: 20, title: 'What it prints'}); body += b; y += h; }
  S.save(file, x + side, Math.max(H, y + 4), body, desc);
}
const looks = (x, y) => (e) => e.doing === 'look' && e.next.join() === `${x},${y}`;
const marks = (x, y) => (e) => e.doing === 'mark' && e.next.join() === `${x},${y}`;
const end = (e) => e.doing === 'done';

// 5-5: one box on (2, 0)
const one = [[2, 0]];
detect('s5-5-start.svg', 'once', {boxes: one, board: true, desc: 'The robot at (0, 0) facing North, D at (3, 3), and a box on (2, 0).'});
detect('s5-5-look.svg', 'once', {boxes: one, at: looks(2, 0), board: true, desc: 'The robot is at (1, 0), facing (2, 0), and its rangefinder sees the box.'});
const planned = (e) => e.doing === 'plan';
detect('s5-5-new-path.svg', 'once', {boxes: one, at: planned, lines: 5, desc: '(2, 0) is on the list, and the new path starts at (1, 0) and goes around it.'});
detect('s5-5-new-path-board.svg', 'once', {boxes: one, at: planned, board: true, desc: 'The new path starts at (1, 0) and goes around (2, 0).'});

// 5-6: three hidden boxes, two runs, closed in, and a box that moved
const three = [[2, 0], [2, 2], [3, 1]];
const found = [[2, 0], [3, 1], [2, 2]];
detect('s5-6-start.svg', 'until', {boxes: three, board: true, desc: 'The robot at (0, 0), D at (3, 3), and boxes on (2, 0), (2, 2) and (3, 1).'});
detect('s5-6-run1.svg', 'until', {boxes: three, at: end, lines: 3, desc: 'Run 1 is over: 8 steps, 3 reroutes, and three intersections on the list.'});
detect('s5-6-run2.svg', 'until', {boxes: three, known: found, at: end, lines: 3, desc: 'Run 2 is over: 6 steps and no reroutes.'});
detect('s5-6-closed-start.svg', 'until', {boxes: [[1, 0], [0, 1]], board: true, desc: 'The robot at (0, 0) with boxes on (1, 0) and (0, 1).'});
detect('s5-6-closed.svg', 'until', {boxes: [[1, 0], [0, 1]], at: (e) => /^No path/.test(e.text || ''), lines: 5, desc: 'The robot found both boxes and says No path.'});
const moved = [[2, 0], [2, 2], [1, 1]];
detect('s5-6-moved-start.svg', 'until', {boxes: moved, known: found, board: true, desc: 'The list has (2, 0), (3, 1) and (2, 2), but the box from (3, 1) is now on (1, 1).'});
detect('s5-6-moved.svg', 'until', {boxes: moved, known: found, at: looks(1, 1), board: true, desc: 'The robot is at (1, 0) and sees a box on (1, 1), which is not on its list.'});
detect('s5-6-dry-start.svg', 'until', {boxes: [[2, 0], [2, 2]], board: true, desc: 'The robot at (0, 0), D at (3, 3), and boxes on (2, 0) and (2, 2).'});
detect('s5-6-dry-end.svg', 'until', {boxes: [[2, 0], [2, 2]], at: end, lines: 3, desc: 'Two boxes: 6 steps and 1 reroute. Only (2, 0) is on the list.'});

// 5-7: four stops, two runs
const cap = [[1, 0], [2, 2], [3, 1]];
detect('s5-7-start.svg', 'stops', {boxes: cap, board: true, desc: 'The robot at (0, 0), four numbered stops, and boxes on (1, 0), (2, 2) and (3, 1).'});
detect('s5-7-leg3.svg', 'stops', {boxes: cap, at: marks(3, 1), lines: 4, desc: 'Leg 3 of Run 1: the robot is at (3, 2) and has found the box on (3, 1).'});
detect('s5-7-run1.svg', 'stops', {boxes: cap, at: end, lines: 4, desc: 'Run 1 is over: 20 steps and 3 reroutes.'});
detect('s5-7-run2.svg', 'stops', {boxes: cap, known: [[1, 0], [3, 1], [2, 2]], at: end, lines: 4, desc: 'Run 2 is over: 18 steps and no reroutes.'});
