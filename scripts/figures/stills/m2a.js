// Stills for the slide decks of Lessons 2-1 to 2-4.  node scripts/figures/stills/m2a.js
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');
const show = (r) => console.log(JSON.stringify([r.printed, r.vars, r.note, r.error]));

// 2-2: the growing sides, the loop that never ends, and the loop that does
show(S.coderun('s2-2-spiral.svg', 'spiral', {opts: {limit: 25, grow: 5}, side: 300, desc: 'Sides of 10, 15 and 20 cm. side is 25 and the shell says Done. side is 25.'}));
// 2-3: if and else, one picture for each question
show(S.coderun('s2-3-branch-less.svg', 'branch', {opts: {test: 'side < 2'}, vars: false, desc: 'Two sides of 30 cm, then two of 15 cm, with a turn after each.'}));
show(S.coderun('s2-3-branch-equal.svg', 'branch', {opts: {test: 'side == 3'}, vars: false, desc: 'Three sides of 15 cm, then one of 30 cm.'}));
show(S.coderun('s2-3-branch-never.svg', 'branch', {opts: {test: 'side > 5'}, vars: false, desc: 'A square with four sides of 15 cm.'}));
// The bounce on the floor, and at the first reading of the tape
const core = S.part('codeRunCore.js');
const lines = (() => { // how many lines have run when the if is first True
  const world = core.freshRun('bounce', {});
  for (let n = 0; n < 5000; ) {
    if (core.nextLine(world)) n += 1;
    if (/True: the tape/.test(world.note)) return n;
    for (let k = 0; k < 100000; k++) if (core.advance(world, 0.02) && !world.more) break;
  }
  throw new Error('no tape');
})();
show(S.coderun('s2-3-bounce-floor.svg', 'bounce', {lines: 15, vars: false}));
show(S.coderun('s2-3-bounce-tape.svg', 'bounce', {lines, vars: false}));

// Two pictures side by side, each with a heading
function pair(file, parts, desc) {
  const W = 340;
  let body = '';
  let H = 0;
  parts.forEach(([src, head, fill], i) => {
    const svg = fs.readFileSync(path.join(S.OUT, src), 'utf8');
    const [b, h] = S.place(svg.trim(), i * (W + 20), 34, W);
    body += S.words(i * (W + 20) + W / 2, 22, head, {anchor: 'middle', size: 17, font: "'Fira Mono', monospace", fill}) + b;
    H = Math.max(H, h);
  });
  S.save(file, parts.length * (W + 20) - 20, H + 36, body, desc);
}
pair('s2-3-branch-two.svg', [['s2-3-branch-equal.svg', 'if side == 3:'], ['s2-3-branch-never.svg', 'if side > 5:']],
  'side == 3: three sides of 15 cm, then one of 30 cm. side > 5: a square with four sides of 15 cm.');
pair('s2-3-bounce-two.svg', [['s2-3-bounce-floor.svg', 'floor: else runs'], ['s2-3-bounce-tape.svg', 'tape: if runs']],
  'On the floor the else part runs and the robot drives. At the tape the if part runs, and it stops and turns.');
S.coderun('s2-2-edge-once-robot.svg', 'edge', {opts: {read: 'once'}, vars: false, shell: false});
S.coderun('s2-2-edge-again-robot.svg', 'edge', {opts: {read: 'again'}, vars: false, shell: false});
pair('s2-2-edge-two.svg', [['s2-2-edge-once-robot.svg', 'A: left is still 0.2', '#D1182C'], ['s2-2-edge-again-robot.svg', 'B: left is 0.8', '#2E7D32']],
  'Program A drives across the tape and keeps going, because left is still 0.2. Program B stops at the tape, because left is now 0.8.');
