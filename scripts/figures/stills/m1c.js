// Stills for the decks of Lessons 1-9 to 1-12.
//   node scripts/figures/stills/m1c.js
// Writes the single pictures first (_part-*.svg), then puts two to four of them
// side by side, each with a label, into the s1-*.svg pictures the decks use.
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');

const MONO = "'Fira Mono', monospace";
const PLAIN = {vars: false, shell: false};
const part = (name, program, options = {}) => S.coderun(`_part-${name}.svg`, program, {...PLAIN, ...options});
const read = (name) => fs.readFileSync(path.join(S.OUT, `_part-${name}.svg`), 'utf8').trim();

// A run of words where `code` is set in the code font.
function label(x, y, s, size = 24) {
  let out = '';
  s.split('`').forEach((t, n) => {
    if (!t) return;
    const lead = t.length - t.trimStart().length;
    out += S.words(x + lead * size * 0.3, y, t.trim(), {size: n % 2 ? size * 0.9 : size, ...(n % 2 ? {font: MONO} : {})});
    x += t.length * size * (n % 2 ? 0.54 : 0.6);
  });
  return out;
}

// Pictures in a grid. Each item is {pic, label, vars}; vars is [[title, {name: value}]].
function panels(file, items, {cols = items.length, w = 460, gap = 36, desc = ''} = {}) {
  let body = '';
  let y = 0;
  let W = 0;
  for (let r = 0; r < items.length; r += cols) {
    const row = items.slice(r, r + cols);
    const hasVars = row.some((p) => p.vars);
    let high = 0;
    row.forEach((p, c) => {
      const x = c * (w + gap);
      body += label(x + 2, y + 24, p.label);
      let top = y + 42;
      if (hasVars) {
        body += p.vars ? S.varBoxes(x + 2, top, w, p.vars, 20)[0]
          : S.words(x + 2, top + 43, 'no variables', {size: 20, weight: 500, fill: '#6b7480'});
        top += 70;
      }
      const [b, h] = S.place(read(p.pic), x, top, w);
      body += b;
      high = Math.max(high, top + h - y);
      W = Math.max(W, x + w);
    });
    y += high + 20;
  }
  S.save(file, W, y - 16, body, desc);
}

/* ---------- 1-9: variables ---------- */
const mem = {side: 516};
part('store-2', 'store', {lines: 2, ...mem});
part('store-45', 'store', {opts: {last: 'side_length = 45'}, ...mem});
part('store-25', 'store', {opts: {last: 'side_length = 20 + 5'}, ...mem});
part('store-dash', 'store', {opts: {last: 'robot_name = "Dash"'}, ...mem});
part('store-new', 'store', {opts: {last: 'threshold = 0.5'}, ...mem});
part('count-1', 'count', {lines: 1, ...mem});
part('count-2', 'count', {lines: 2, ...mem});
panels('s1-9-store-2.svg', [{pic: 'store-2', label: 'After the first two lines'}], {w: 516, desc: 'side_length holds 30 and robot_name holds "Bolt"'});
panels('s1-9-store-all.svg', [
  {pic: 'store-45', label: '`side_length = 45`'}, {pic: 'store-25', label: '`side_length = 20 + 5`'},
  {pic: 'store-dash', label: '`robot_name = "Dash"`'}, {pic: 'store-new', label: '`threshold = 0.5`'},
], {cols: 2, w: 516, desc: 'What the boxes hold after each version of line 3: 45, 25, "Dash", and a new box threshold holding 0.5'});
panels('s1-9-count.svg', [
  {pic: 'count-1', label: '`count = 0`'}, {pic: 'count-2', label: '`count = count + 1`'},
], {cols: 1, w: 516, desc: 'The same box holds 0, then 1'});

/* ---------- 1-10: loops ---------- */
S.coderun('s1-10-loop-mid.svg', 'loop', {lines: 6, side: 120, desc: 'Two sides are drawn, and side is 1'});
part('triangle', 'loop', {opts: {count: 3, deg: 120}});
part('hexagon', 'loop', {opts: {count: 6, deg: 60}});
part('only-range', 'loop', {opts: {count: 3}});
panels('s1-10-shapes.svg', [
  {pic: 'triangle', label: '`range(3)`, turn 120'}, {pic: 'hexagon', label: '`range(6)`, turn 60'}, {pic: 'only-range', label: '`range(3)`, turn 90'},
], {desc: 'A triangle, a hexagon, and three sides of a square'});
for (const n of [3, 2, 1]) part(`indent-${n}`, 'indent', {opts: {inside: n}});
panels('s1-10-indent.svg', [
  {pic: 'indent-3', label: '3 lines: beeps 4 times'}, {pic: 'indent-2', label: '2 lines: beeps once'}, {pic: 'indent-1', label: '1 line: beeps once'},
], {desc: 'With three or two lines indented the robot draws a square; with one it drives 80 cm straight'});
part('grow-10', 'grow', {opts: {cm: 'i * 10'}});
part('grow-5', 'grow', {opts: {cm: '10 + i * 5'}});
panels('s1-10-grow.svg', [
  {pic: 'grow-10', label: '`straight(i * 10)`'}, {pic: 'grow-5', label: '`straight(10 + i * 5)`'},
], {desc: 'Two spirals: one with sides from 0 to 70 cm, one with sides from 10 to 45 cm'});
part('nested-1', 'nested', {lines: 13});
part('nested-2', 'nested');
panels('s1-10-nested.svg', [
  {pic: 'nested-1', label: '`square` is 0'}, {pic: 'nested-2', label: '`square` is 1'},
], {desc: 'One square, then a second one turned 45 degrees'});
S.coderun('s1-10-nested-8.svg', 'nested', {opts: {count: 8}, vars: false, desc: 'Eight squares make a complete flower'});

/* ---------- 1-11: functions ---------- */
part('call-1', 'call', {lines: 1});
part('call-4', 'call', {lines: 4});
part('call-end', 'call');
panels('s1-11-call.svg', [
  {pic: 'call-1', label: 'At `def`'},
  {pic: 'call-4', label: 'Inside the first call', vars: [['Inside square', {side_length: 20, side: 0}]]},
  {pic: 'call-end', label: 'After the last call'},
], {desc: 'At def nothing moves. During the call, side_length is 20. At the end both squares are drawn and the variables are gone.'});
S.coderun('s1-11-answer.svg', 'answer', {side: 160, desc: 'middle holds 30.0, and the robot is back where it started'});
{
  const [a, h] = S.varBoxes(2, 0, 480, [['Inside drive_double', {cm: 15, far: 30}]], 20);
  const [b, k] = S.shellBox(0, h + 30, 480, [], "NameError: name 'far' isn't defined", {size: 20, title: 'After it: print(far)'});
  S.save('s1-11-local.svg', 484, h + k + 36, a + b, 'Inside drive_double, far is 30. After it, print(far) stops with a NameError.');
}
for (const [k, c] of [['none', 'square()'], ['10', 'square(10)'], ['30', 'square(30)']]) part(`default-${k}`, 'default', {opts: {c}});
panels('s1-11-default.svg', [
  {pic: 'default-none', label: '`square()`: 20 cm'}, {pic: 'default-10', label: '`square(10)`: 10 cm'}, {pic: 'default-30', label: '`square(30)`: 30 cm'},
], {desc: 'square() draws a 20 cm square, square(10) a 10 cm one and square(30) a 30 cm one'});
