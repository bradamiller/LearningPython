/*
 * Stills of the Module 1 driving animations, for the 1-5 and 1-6 decks.
 *   node scripts/figures/stills/m1b.js
 * Output: scripts/figures/out/stills/. The used ones live in scripts/slides/decks/m1/fig/.
 */
const S = require('./lib.js');
const D = S.part('driveCore.js');
const {DriveSim, CircleSim} = S.part('DriveSims.js');

// One <DriveSim> drawing after `seconds`, cut to its middle.
function driveSvg(left, right, seconds, props = {}, sliders = [left, right]) {
  const w = {r: D.newDrive(), cx: 0, cy: 0, trail: [[0, 0]]};
  for (let i = 0; i < seconds * 250; i++) { D.drive(w.r, 0.004, left, right); if (i % 10 === 0) w.trail.push([w.r.x, w.r.y]); }
  const mid = (n) => { const v = w.trail.map((p) => p[n]); return (Math.min(...v) + Math.max(...v)) / 2; };
  w.cx = mid(0); w.cy = mid(1);
  return S.simSvg(S.renderWith(DriveSim, props, {state: [true, true, ...sliders], ref: [undefined, w]}))
    .replace('<polyline', '<polyline style="stroke: #e0697a"'); // darker, for a projector
}

// One <CircleSim> drawing: before it moves (no numbers), or partly around.
function circleSvg(a, b, turnedTo) {
  const [l, r] = D.arcade(a, b);
  const w = {r: D.newDrive(0, 0, Math.PI / 2), trail: [[0, 0]], k: 3.05, half: false, lap: false};
  if (a || b) {
    w.k = 4; // the robot and the smaller circles, bigger than on the page
    for (let i = 0; Math.abs(w.r.h - Math.PI / 2) < turnedTo * 2 * Math.PI; i++) {
      D.drive(w.r, 0.004, l, r);
      if (i % 10 === 0) w.trail.push([w.r.x, w.r.y]);
    }
    w.half = true;
  }
  return S.simSvg(S.renderWith(CircleSim, {}, {state: [true, false, a, b, [], [false, false, false]], ref: [undefined, w]}))
    .replace(/<text /g, '<text style="stroke: none" '); // cairosvg draws the halo over the words
}

// Show only part of a drawing: x, y, width and height in its own units.
const cut = (svg, box) => svg.replace(/viewBox="[^"]+"/, `viewBox="${box.join(' ')}"`);

// Panels in rows, each with a heading and a second line above it.
function panels(file, list, {cols, w = 400, gap = 24, desc}) {
  let body = '';
  let y = 0;
  for (let i = 0; i < list.length; i += cols) {
    let h = 0;
    list.slice(i, i + cols).forEach(([head, sub, svg], c) => {
      const x = c * (w + gap);
      body += S.words(x + w / 2, y + 26, head, {size: 25, anchor: 'middle', fill: '#22527B'}) +
        S.words(x + w / 2, y + 54, sub, {size: 21, anchor: 'middle', weight: 600});
      const [b, ph] = S.place(svg, x, y + 66, w);
      body += b; h = Math.max(h, ph);
    });
    y += h + 66 + 22;
  }
  S.save(file, cols * w + (cols - 1) * gap, y - 22, body, desc);
}

/* ---------- 1-5 ---------- */
panels('s1-5-six-moves.svg', [
  ['Straight', 'left 0.5, right 0.5', driveSvg(0.5, 0.5, 1.6)],
  ['Curve left', 'left 0.3, right 0.6', driveSvg(0.3, 0.6, 1.5)],
  ['Swing around one wheel', 'left 0, right 0.5', driveSvg(0, 0.5, 1.6)],
  ['Backward', 'left -0.5, right -0.5', driveSvg(-0.5, -0.5, 1.6)],
  ['Curve right', 'left 0.6, right 0.3', driveSvg(0.6, 0.3, 1.5)],
  ['Spin in place', 'left -0.5, right 0.5', driveSvg(-0.5, 0.5, 0.6)],
], {cols: 3, desc: 'Six drawings of the XRP from above, one for each move, with a pair of efforts that makes it.'});

const TAU = 2 * Math.PI;
S.plain('s1-5-roll-start.svg', 'WheelRollSim', {}, {state: [true, 0, 0]}, {desc: 'A wheel with paint around its tire, at the start mark.'});
S.plain('s1-5-roll-one-turn.svg', 'WheelRollSim', {}, {state: [true, TAU, TAU]}, {desc: 'After one turn, the paint on the floor is as long as the distance around the tire.'});
{
  const pulse = (6 * Math.PI) / 12;
  const goal = Math.round(30 / pulse) * pulse;
  S.plain('s1-5-straight-start.svg', 'StraightSim', {}, {state: [true, 30, 0.5, [], false, 0]}, {desc: 'An XRP at the start of a ruler, with a flag at 30 cm and a row of empty boxes, one for each pulse.'});
  S.plain('s1-5-straight-three-efforts.svg', 'StraightSim', {}, {state: [true, 30, 0.8, [0.3, 0.5, 0.8], false, 0], ref: [undefined, {d: goal, t: 2, going: false, goal}]},
    {desc: 'After three runs at efforts 0.3, 0.5 and 0.8, the XRP is at the 30 cm flag with one dot for each run.'});
}

/* ---------- 1-6 ---------- */
const arc = (s, t, secs) => driveSvg(...D.arcade(s, t), secs, {arcade: true}, [s, t]);
panels('s1-6-arcade-start.svg', [['Straight 0.5, Turn 0', 'left 0.5, right 0.5', arc(0.5, 0, 1.6)]],
  {cols: 1, w: 480, desc: 'Arcade with Turn at 0: both wheels get the same effort and the XRP drives straight.'});
panels('s1-6-arcade-turns.svg', [
  ['Straight 0.5, Turn 0.1', 'left 0.4, right 0.6', arc(0.5, 0.1, 1.8)],
  ['Straight 0.5, Turn 0.3', 'left 0.2, right 0.8', arc(0.5, 0.3, 1.8)],
  ['Straight 0.5, Turn -0.3', 'left 0.8, right 0.2', arc(0.5, -0.3, 1.8)],
], {cols: 3, desc: 'Arcade at Straight 0.5 with three values of Turn, and the effort each wheel gets.'});
S.save('s1-6-circles-start.svg', 600, 556, S.place(cut(circleSvg(0, 0), [75, 15, 315, 292]), 0, 0, 600)[0], 'Three dashed circles to match: small, medium and large.');
const small = (a, b) => cut(circleSvg(a, b, 0.85), [130, 40, 270, 240]).replace(/<text [^>]*>[^<]*<\/text>/g, '');
panels('s1-6-circles-size.svg', [
  ['Straight 0.4, Turn 0.2', '31 cm across', small(0.4, 0.2)],
  ['Straight 0.6, Turn 0.3', '31 cm across', small(0.6, 0.3)],
  ['Straight 0.6, Turn 0.2', '47 cm across', small(0.6, 0.2)],
], {cols: 3, w: 440, desc: 'Three circles: 0.4 with 0.2 and 0.6 with 0.3 drive the same circle; 0.6 with 0.2 drives a bigger one.'});

// ---------- Lesson 1-8: the blocks-beside-Python program, run three ways ----------
const fs = require('fs');
const path = require('path');
function pairsSvg(opts) {
  S.coderun('s1-8-tmp.svg', 'pairs', {opts, vars: false});
  const file = path.join(S.OUT, 's1-8-tmp.svg');
  const svg = fs.readFileSync(file, 'utf8');
  fs.unlinkSync(file);
  return svg.trim();
}
panels('s1-8-pairs-run.svg', [['Straight 30, Turn 90, Straight 20', '', pairsSvg({})]],
  {cols: 1, w: 460, desc: 'The robot drove 30 cm, turned left and drove 20 cm.'});
panels('s1-8-pairs-changes.svg', [
  ['turn(-90)', 'turns right instead of left', pairsSvg({deg: -90})],
  ['First straight(-30)', 'backs up, then turns left', pairsSvg({cm: -30})],
], {cols: 2, w: 460, desc: 'With a Turn of -90 the robot turns right. With a first Straight of -30 it backs up first.'});
