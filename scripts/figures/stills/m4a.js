/* Slide stills for Lessons 4-0 to 4-3. node scripts/figures/stills/m4a.js, then copy
   the ones the decks use into scripts/slides/decks/m4/fig/ */
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');
const log = (r) => console.log(JSON.stringify({p: r.printed, v: r.vars, line: r.line, note: r.note}));

// The board without the page's click targets (a slide can't be clicked) or, for
// a plan on paper, without the robot sitting on S.
const read = (f) => fs.readFileSync(path.join(S.OUT, f), 'utf8').trim();
const strip = (s) => s.replace(/<g class="turnSim__pick"[\s\S]*?<\/g>/g, '').replace(/<g transform="translate[^>]*scale\(0\.36\)"><use[^>]*?(\/>|><\/use>)<\/g>/g, '');
function board(file, name, props, state, opts) { S.grid(file, name, props, state, opts); fs.writeFileSync(path.join(S.OUT, file), strip(read(file))); }
// Several stills in a row, each with a heading and lines of text under it
function row(file, parts, {w = 400, gap = 40, foot = 0, desc = ''} = {}) {
  let body = '';
  let H = 0;
  parts.forEach(([f, head, lines = []], i) => {
    const x = i * (w + gap);
    const [b, h] = S.place(read(f), x, 44, w);
    body += S.words(x + w / 2, 28, head, {size: 25, anchor: 'middle'}) + b;
    lines.forEach((l, k) => { body += S.words(x + w / 2, 44 + h + 34 + k * 34, l, {size: 24, anchor: 'middle', font: "'Fira Mono', monospace", weight: 500}); });
    H = Math.max(H, 44 + h + foot);
  });
  S.save(file, parts.length * w + (parts.length - 1) * gap, H, body, desc);
}

// 4-0: the first trip, then all three, then the three plans by the rule
const TRIPS = [
  ['(0, 0) to (2, 3)', [[1, 0], [2, 0], [2, 1], [2, 2], [2, 3]]],
  ['(3, 3) to (1, 0)', [[2, 3], [1, 3], [1, 2], [1, 1], [1, 0]]],
  ['(0, 2) to (3, 0)', [[1, 2], [2, 2], [3, 2], [3, 1], [3, 0]]],
];
const pts = (l) => l.map(([x, y]) => `(${x}, ${y})`).join(', ');
TRIPS.forEach(([name, plan], trip) => {
  board(`s4-0-trip${trip + 1}.svg`, 'PlanSim', {}, {trip}, {desc: `A 4 by 4 grid. The trip goes from S to D: ${name}.`});
  board(`s4-0-plan${trip + 1}.svg`, 'PlanSim', {}, {trip, plan}, {desc: `The route for ${name}: ${pts(plan)}.`});
});
row('s4-0-three-trips.svg', TRIPS.map(([n], i) => [`s4-0-trip${i + 1}.svg`, n]), {desc: 'Three grids, each with a start S and a destination D: (0, 0) to (2, 3), (3, 3) to (1, 0), and (0, 2) to (3, 0).'});
row('s4-0-three-plans.svg', TRIPS.map(([n, p], i) => [`s4-0-plan${i + 1}.svg`, n, [`${pts(p.slice(0, 3))},`, pts(p.slice(3))]]), {foot: 80, desc: `The three routes. ${TRIPS.map(([n, p]) => `${n}: ${pts(p)}`).join('. ')}.`});

// 4-1: two deliveries, before the first and after it
const two = {stops: [[2, 3], [1, 0]]};
const {deliveryLines} = S.part('gridCore.js');
S.grid('s4-1-two-stops.svg', 'DeliverySim', {}, two, {desc: 'The robot at (0, 0), facing North. Delivery 1 goes to (2, 3) and delivery 2 to (1, 0).'});
S.grid('s4-1-after-first.svg', 'DeliverySim', {}, {...two, done: deliveryLines(two.stops).findIndex((l) => l.text.startsWith('new position')) + 1}, {desc: 'After delivery 1 the robot is at (2, 3).'});

// 4-1: one position written on the grid, and the position that comes back
board('s4-1-grid.svg', 'PlannerSim', {loops: 4}, {start: [3, 2], dest: [2, 3]}, {desc: 'A 4 by 4 grid with (2, 3) and (3, 2) marked.'});
fs.writeFileSync(path.join(S.OUT, 's4-1-two-spots.svg'), read('s4-1-grid.svg')
  .replace(/<circle [^>]*class="gridSim__mark[^>]*>(<\/circle>)?<text ([^>]*)>([SD])<\/text>/g, (m, _, attrs, l) => {
    const cx = +m.match(/cx="([\d.]+)"/)[1]; const cy = +m.match(/cy="([\d.]+)"/)[1];
    const [t, fill] = l === 'D' ? ['(2, 3)', '#D1182C'] : ['(3, 2)', '#22527B'];
    return `<rect x="${cx - 31}" y="${cy - 15}" width="62" height="30" rx="15" fill="${fill}"/>` + S.words(cx, cy + 6, t, {size: 17, anchor: 'middle', fill: '#fff'});
  }));
log(S.coderun('s4-1-keep.svg', 'keep', {side: 460, desc: 'Keeping what comes back: the second move starts at (2, 3).'}));
log(S.coderun('s4-1-lost.svg', 'keep', {side: 460, opts: {keep: 'drive_to('}, desc: 'Just calling it: the second move starts at (0, 0) again.'}));
row('s4-1-keep-or-lose.svg', [['s4-1-keep.svg', 'Keep what comes back'], ['s4-1-lost.svg', 'Just call it']], {w: 460, desc: 'Keep what comes back: the second move starts at (2, 3). Just call it: the second move starts at (0, 0) again.'});

// 4-2: the planner, east and north only
board('s4-2-leg1-east.svg', 'PlannerSim', {loops: 2}, {done: 2}, {desc: 'Leg 1 after two steps east. The planner is at (2, 0).'});
board('s4-2-leg1-done.svg', 'PlannerSim', {loops: 2}, {done: 7}, {desc: 'Leg 1 finished: two steps east, then three north.'});
board('s4-2-leg2-start.svg', 'PlannerSim', {loops: 2}, {start: [2, 3], dest: [1, 0]}, {desc: 'Leg 2 goes from S at (2, 3) to D at (1, 0).'});
board('s4-2-leg2.svg', 'PlannerSim', {loops: 2}, {start: [2, 3], dest: [1, 0], done: 2}, {desc: 'Leg 2 with east and north only: the planner never leaves S.'});

// 4-3: all four directions
board('s4-3-leg2-done.svg', 'PlannerSim', {loops: 4}, {start: [2, 3], dest: [1, 0], done: 8}, {desc: 'Leg 2 finished: one step west, then three south.'});
