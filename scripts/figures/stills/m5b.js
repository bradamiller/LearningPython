/* Slide stills for Lessons 5-3 and 5-4. node scripts/figures/stills/m5b.js, then copy
   the ones the decks use into scripts/slides/decks/m5/fig/ */
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');
const {waveSteps} = S.part('waveCore.js');

// The board without the page's click targets (a slide can't be clicked)
const edit = (s) => s.replace(/<g class="turnSim__pick"[\s\S]*?<\/g>/g, '');
const read = (f) => fs.readFileSync(path.join(S.OUT, f), 'utf8').trim();
// Stills in a row, each with a heading over it and a line under it
function row(file, parts, {w = 420, gap = 60, desc = ''} = {}) {
  let body = '';
  let H = 0;
  parts.forEach(([f, head, foot]) => {
    const x = parts.findIndex((p) => p[0] === f) * (w + gap);
    const [b, h] = S.place(read(f), x, 46, w);
    body += S.words(x + w / 2, 30, head, {size: 26, anchor: 'middle'}) + b;
    if (foot) body += S.words(x + w / 2, 46 + h + 32, foot, {size: 24, anchor: 'middle', fill: '#D1182C'});
    H = Math.max(H, 46 + h + (foot ? 44 : 0));
  });
  S.save(file, parts.length * w + (parts.length - 1) * gap, H, body, desc);
}

// 5-3: global, seen while the function is running
for (const [file, on] of [['s5-3-local.svg', false], ['s5-3-global.svg', true]]) {
  const r = S.coderun(file, 'setlist', {opts: {global: on}, lines: on ? 5 : 4, side: 420, desc: on ? 'With global, the BLOCKED at the top of the file holds the wall.' : 'Without global, build_wall has its own BLOCKED, and the one at the top is still empty.'});
  console.log(JSON.stringify([r.vars, r.note]));
  console.log(JSON.stringify(S.coderun('x-' + file, 'setlist', {opts: {global: on}}).printed));
}
row('s5-3-global-or-not.svg', [['s5-3-local.svg', 'Nothing on line 4'], ['s5-3-global.svg', 'global BLOCKED']],
  {desc: 'While build_wall runs. Nothing on line 4: the function has its own BLOCKED, and the one at the top is empty. global BLOCKED: the one at the top holds the wall.'});

// 5-3: take from the front, or from the end, on the wall
const wall = {blocked: [[1, 0], [1, 1]], start: [0, 0], dest: [3, 0]};
const stepState = (take, i) => ({ref: [{name: 'A wall', blocked: wall.blocked, take, costs: false, i, run: false, t: 0}]});
S.plain('s5-3-wall-start.svg', 'StepSim', {choose: 'end'}, stepState('front', -1), {w: 420, edit, desc: 'The wall grid, with no numbers yet. S is (0, 0) and D is (3, 0).'});
for (const take of ['front', 'end']) {
  const all = waveSteps({...wall, take}).filter((e) => e.kind !== 'end' || e.none);
  console.log(take, JSON.stringify(all[all.length - 1].numbers), all[all.length - 1].path.length);
  S.plain(`s5-3-${take}.svg`, 'StepSim', {choose: 'end'}, stepState(take, all.length - 1), {w: 420, edit, desc: `Taking from the ${take}: the numbers, and a path of ${all[all.length - 1].path.length} steps.`});
}
row('s5-3-front-or-end.svg', [['s5-3-front.svg', 'From the front: pop(0)', '7 steps'], ['s5-3-end.svg', 'From the end: pop()', '9 steps']],
  {desc: 'The wall grid numbered twice. From the front, the path has 7 steps. From the end, some numbers are too big and the path has 9 steps.'});

// 5-4: the grid, and the four paths in the page's reveal
const pathBoard = (file, p, desc) => S.plain(file, 'PathCheckSim', {}, {ref: [{name: 'A wall', path: p, checked: false}]}, {w: 420, edit, desc});
pathBoard('s5-4-wall.svg', [], 'A 4 by 4 grid. S is (0, 0), D is (3, 0), and (1, 0) and (1, 1) are blocked.');
const {badProperties} = S.part('waveCore.js');
const PATHS = [
  ['s5-4-path1.svg', [[0, 1], [0, 2], [1, 2], [2, 2], [3, 2], [3, 1], [3, 0]]],
  ['s5-4-path2.svg', [[0, 1], [0, 2], [1, 2], [2, 2], [3, 2], [3, 1], [2, 1]]],
  ['s5-4-path3.svg', [[0, 1], [0, 2], [0, 3], [1, 3], [2, 3], [3, 3], [3, 0]]],
  ['s5-4-path4.svg', [[1, 0], [1, 1], [1, 2], [2, 2], [3, 2], [3, 1], [3, 0]]],
];
PATHS.forEach(([f, p]) => {
  console.log(f, JSON.stringify(badProperties(p, wall.start, wall.dest, wall.blocked, 7)));
  pathBoard(f, p, `Path: ${p.map(([x, y]) => `(${x}, ${y})`).join(', ')}.`);
});
row('s5-4-paths-1-2.svg', [['s5-4-path1.svg', '1. Passes all five'], ['s5-4-path2.svg', '2. Fails only number 2', 'It doesn\u2019t end at D']], {desc: 'Two paths from S. The first goes around the wall to D. The second stops next to D.'});
row('s5-4-paths-3-4.svg', [['s5-4-path3.svg', '3. Fails only number 3', 'It jumps to D'], ['s5-4-path4.svg', '4. Fails only number 4', 'It goes through the wall']], {desc: 'Two paths from S. One jumps from (3, 3) to (3, 0). The other goes through (1, 0) and (1, 1).'});
