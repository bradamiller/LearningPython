/*
 * Stills for the slides of Lessons 5-1 and 5-2 (see lib.js).
 *
 *   node scripts/figures/stills/m5a.js
 *
 * Copy the s5-*.svg files into scripts/slides/decks/m5/fig/. The boards are
 * the page's own GridBoard, and waveCore.js works out every number.
 */
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');
const S = require('./lib.js');
const {GridBoard, grid} = S.part('WaveSims.js');
const {waveSteps, numbersFrom, lookAround} = S.part('waveCore.js');

const G3 = grid(3);
const G4 = grid(4);
const G8 = grid(8, 6);
const MONO = "'Fira Mono', monospace";
const pt = ([x, y]) => `(${x}, ${y})`;
const upTo = (numbers, n) => Object.fromEntries(Object.entries(numbers).filter(([, v]) => v <= n));
const only = (numbers, n, look) => Object.fromEntries(Object.entries(numbers).filter(([, v]) => v === n).map(([k]) => [k, look]));

// The board, without the strip of blank space under the x label.
const board = (props) => S.simSvg(renderToStaticMarkup(React.createElement(GridBoard, {label: '', ...props})));
function one(file, props, desc, w = 480) {
  const [b, h] = S.place(board(props), 0, 0, w);
  S.save(file, w, h, b, desc);
}
function row(file, parts, desc, {w = 420, gap = 36, foot = 0, wide = 0} = {}) {
  let body = '';
  let H = 0;
  parts.forEach(([head, props, under], i) => {
    const x = i * (w + gap);
    const [b, h] = S.place(board(props).replace(/viewBox="0 0 (\d+)/, (_, n) => `viewBox="0 0 ${+n + wide}`), x, 40, w);
    body += S.words(x + w / 2 + 18, 26, head, {size: 26, anchor: 'middle'}) + b;
    if (under) body += S.words(x + w / 2 + 18, 40 + h + 26, under, {size: 25, anchor: 'middle', fill: '#D1182C'});
    H = Math.max(H, 40 + h + foot);
  });
  S.save(file, parts.length * w + (parts.length - 1) * gap, H, body, desc);
}

/* ---------- 5-1: the walk ---------- */

const WALL = {blocked: [[1, 0], [1, 1]], start: [0, 0], dest: [3, 0]};
const full = (o) => numbersFrom({blocked: [], ...o});
const FIRST = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [2, 1], [2, 0], [3, 0]];
const SECOND = [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2], [3, 2], [3, 1], [3, 0]];
one('s5-1-wall.svg', {g: G4, ...WALL}, 'A 4 by 4 grid with a wall: (1, 0) and (1, 1) are blocked. S is (0, 0) and D is (3, 0). No numbers yet.');
one('s5-1-walk-start.svg', {g: G4, ...WALL, numbers: full(WALL)}, 'The wall grid with every number of steps to D written in. S is a 7.');
row('s5-1-walk-two.svg', [FIRST, SECOND].map((path, i) => [['One way', 'Another way'][i], {g: G4, ...WALL, numbers: full(WALL), path}]),
  `Two shortest paths from S to D, 7 steps each: ${FIRST.slice(1).map(pt).join(', ')} and ${SECOND.slice(1).map(pt).join(', ')}.`);

/* ---------- 5-1: write the numbers ---------- */

const OPEN = {blocked: [], start: [0, 0], dest: [3, 3]};
const IN = {blocked: [[1, 0], [1, 1], [0, 2]], start: [0, 0], dest: [3, 2]};
one('s5-1-number-0.svg', {g: G4, ...OPEN, numbers: {'3,3': 0}}, 'An open 4 by 4 grid. S is (0, 0). D is (3, 3), with a 0.');
one('s5-1-number-2.svg', {g: G4, ...OPEN, numbers: upTo(full(OPEN), 2), hot: only(full(OPEN), 2, 'fresh')}, 'The same grid after the 1s and the 2s. (1, 3), (2, 2) and (3, 1) have just got a 2.');
one('s5-1-number-done.svg', {g: G4, ...OPEN, numbers: full(OPEN)}, 'The open grid with every number written. S is a 6.');
row('s5-1-number-more.svg', [['A wall', {g: G4, ...WALL, numbers: {'3,0': 0}}], ['Walled in', {g: G4, ...IN, numbers: {'3,2': 0}}]],
  'Two more grids with only the 0 on D. A wall: (1, 0) and (1, 1) are blocked. Walled in: (1, 0), (1, 1) and (0, 2) are blocked.');
row('s5-1-number-more-done.svg', [['A wall', {g: G4, ...WALL, numbers: full(WALL)}, 'S is a 7'], ['Walled in', {g: G4, ...IN, numbers: full(IN)}, 'S has no number']],
  'Both grids numbered. With the wall, S is a 7. Walled in, S never gets a number.', {foot: 34});

/* ---------- 5-1: the wave ---------- */

const BIG = {blocked: [[3, 1], [3, 2], [3, 3], [3, 4]], start: [0, 4], dest: [7, 4]};
const wave = numbersFrom({cols: 8, rows: 6, ...BIG});
const last = waveSteps({cols: 8, rows: 6, ...BIG}).pop();
one('s5-1-wave-0.svg', {g: G8, ...BIG, numbers: {'7,4': 0}}, 'A grid of 8 by 6 intersections with a wall of four at x = 3. D, (7, 4), has a 0.', 560);
one('s5-1-wave-5.svg', {g: G8, ...BIG, numbers: upTo(wave, 5), hot: only(wave, 5, 'fresh')}, 'The numbers have spread 5 steps out from D and are starting to bend around the top of the wall.', 560);
one('s5-1-wave-done.svg', {g: G8, ...BIG, numbers: wave, path: [BIG.start, ...last.path]}, `The whole grid is numbered. S is a ${wave['0,4']}. The path goes over the wall.`, 560);

/* ---------- 5-1: the computer's way, with its to-visit list ---------- */

function listBoxes(x, y, boxes, columns = 3) {
  let out = S.words(x, y, 'To-visit list', {size: 22});
  boxes.forEach((b, i) => {
    const bx = x + (i % columns) * 100;
    const by = y + 16 + Math.floor(i / columns) * 56;
    out += `<rect x="${bx}" y="${by}" width="92" height="46" rx="6" fill="${b.out ? '#f1f3f5' : '#ffffff'}" stroke="#22527B" stroke-width="2"/>` +
      S.words(bx + 46, by + 31, pt(b.at), {size: 20, anchor: 'middle', font: MONO, weight: 500, fill: b.out ? '#868e96' : '#142D50'}) +
      (b.out ? `<path d="M${bx + 8} ${by + 38}L${bx + 84} ${by + 8}" stroke="#D1182C" stroke-width="3"/>` : '');
  });
  return out;
}
function withList(file, g, o, i, desc, {walk = false} = {}) {
  const steps = waveSteps({cols: g.cols, rows: g.rows, ...o});
  const e = steps[i < 0 ? steps.length + i : i];
  const hot = Object.fromEntries(e.fresh.map((p) => [p.join(), 'fresh']));
  const [b, h] = S.place(board({g, ...o, numbers: e.numbers, hot, current: e.current, path: walk ? [o.start, ...e.path] : []}), 0, 0, 460);
  S.save(file, 800, h, b + listBoxes(490, 60, e.list), desc);
  console.log(file, e.kind, 'current', e.current, 'fresh', JSON.stringify(e.fresh), 'list', e.list.map((x) => (x.out ? 'x' : '') + pt(x.at)).join(' '));
}
const THREE = {blocked: [[1, 1]], start: [0, 0], dest: [2, 2]};
// Which one comes next? After D and one of the 1s.
{
  const e = waveSteps(OPEN)[4];
  one('s5-1-which-next.svg', {g: G4, ...OPEN, numbers: e.numbers, current: e.current, hot: only(e.numbers, 2, 'fresh')},
    'The open grid. D is 0. (2, 3) and (3, 2) are 1. (2, 3) was the current intersection, and it gave (1, 3) and (2, 2) a 2.');
  withList('s5-1-which-next-list.svg', G4, OPEN, 4, 'The same grid beside the to-visit list: (3, 3) and (2, 3) are crossed out, and (3, 2), (1, 3) and (2, 2) are waiting.');
}
withList('s5-1-steps-0.svg', G3, THREE, 0, 'A 3 by 3 grid with (1, 1) blocked. D, (2, 2), has a 0 and is the only one on the to-visit list.');
withList('s5-1-steps-1.svg', G3, THREE, 2, 'D is crossed out. Its neighbors (1, 2) and (2, 1) have a 1 and are on the list.');
withList('s5-1-steps-2.svg', G3, THREE, 4, '(1, 2) is crossed out. Its neighbor (0, 2) has a 2 and is on the end of the list.');
withList('s5-1-steps-done.svg', G3, THREE, -1, 'Every box is crossed out. S is a 4, and the path has 4 steps.', {walk: true});

/* ---------- 5-1: the worksheet ---------- */

const SHEET = {blocked: [[2, 1], [2, 2]], start: [0, 1], dest: [3, 1]};
one('s5-1-worksheet.svg', {g: G4, ...SHEET}, 'The worksheet grid: 4 by 4, with (2, 1) and (2, 2) blocked, S at (0, 1) and D at (3, 1).');

/* ---------- 5-2: worksheet 2, Part A ---------- */

const PART_A = {blocked: [[1, 1], [2, 2]], start: [0, 0], dest: [3, 3]};
const SHUT = {blocked: [[0, 1], [1, 0]], start: [0, 0], dest: [2, 2]};
const pathA = waveSteps(PART_A).pop().path;
row('s5-2-part-a.svg', [['Questions 1 to 3', {g: G4, ...PART_A, numbers: full(PART_A)}], ['Question 4', {g: G3, ...SHUT, numbers: numbersFrom({cols: 3, rows: 3, ...SHUT})}]],
  'The two grids of Part A. On the first, S is a 6. On the second, S has no number.');
one('s5-2-part-a-done.svg', {g: G4, ...PART_A, numbers: full(PART_A), path: [[0, 0], ...pathA]}, `The path of Part A: ${pathA.map(pt).join(', ')}.`);
console.log('Part A', JSON.stringify(pathA));

/* ---------- 5-2: the current intersection, and its neighbors ---------- */

one('s5-2-remember.svg', {g: G4, blocked: [], dest: [3, 3], numbers: {'3,3': 0, '2,3': 1, '3,2': 1}, current: [2, 3]}, 'An open 4 by 4 grid. D is (3, 3). The current intersection, (2, 3), has a 1.');

// NeighborsSim's drawing: arms from the current intersection to the four sides.
function sides(pos, blocked = [], checked = true) {
  const [cx, cy] = G4.px(pos);
  const el = React.createElement;
  const arms = checked ? lookAround(pos, 4, 4, blocked).map((d) => {
    const [tx, ty] = [cx + (d.at[0] - pos[0]) * 46, cy - (d.at[1] - pos[1]) * 46];
    const no = d.why ? ' is-no' : '';
    return el('g', {key: d.side}, el('line', {x1: cx, y1: cy, x2: tx, y2: ty, className: 'waveSim__arm' + no}), el('circle', {cx: tx, cy: ty, r: 8, className: 'waveSim__armEnd' + no}));
  }) : [];
  return {g: G4, blocked, children: [...arms, el('circle', {key: 'at', cx, cy, r: 17, className: 'waveSim__num is-current'})]};
}
row('s5-2-part-b.svg', [['(1, 2)', sides([1, 2])], ['(0, 0)', sides([0, 0])], ['(3, 1)', sides([3, 1])]],
  'The four sides of each worksheet intersection. (1, 2) has 4 neighbors. (0, 0) has 2: left and down are off the grid. (3, 1) has 3: right is off the grid.', {wide: 26, gap: 14}); // room for the arm that points off the grid
const TWO = [[1, 1], [2, 2]];
one('s5-2-blocked-ask.svg', sides([2, 1], TWO, false), 'A 4 by 4 grid with (1, 1) and (2, 2) blocked. The current intersection is (2, 1).');
one('s5-2-blocked-check.svg', sides([2, 1], TWO), '(2, 1) has two neighbors: (3, 1) on the right and (2, 0) below. Left and up are blocked.');
