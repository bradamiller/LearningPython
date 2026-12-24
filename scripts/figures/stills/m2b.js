/*
 * Stills for the slides of Lessons 2-5 to 2-9 (see lib.js).
 *
 *   node scripts/figures/stills/m2b.js
 *
 * Copy the s2-*.svg files into scripts/slides/decks/m2/fig/. Files that start
 * with part- are only used to build the others.
 */
const fs = require('fs');
const path = require('path');
const S = require('./lib.js');
const {LS} = S.part('lineFollowCore.js');
const {LineErrorSim} = S.part('LineFollowSims.js');

const MONO = "'Fira Mono', monospace";
const GREEN = '#2E7D32';
const RED = '#D1182C';
const GRAY = '#495057';
const RADIUS = 'rx="10" fill="none" stroke="#b8c5d0" stroke-width="1.5"';

/* ---------- The robot at the tape (2-5 and 2-6) ---------- */

const ZOOM = 24; // px per cm, as in LineErrorSim
const TAPE = 340;
const gap = (LS.gapCm / 2) * ZOOM;
const half = (LS.tapeCm / 2) * ZOOM;
const VW = 300; // the part of the 680-wide drawing to keep
const VH = 262;

function errorPanel(sensors, x, {steer, numbers}) {
  let svg = S.simSvg(S.renderWith(LineErrorSim, {sensors, ask: true}, {state: [steer, x]}));
  svg = svg.replace(/<text[^>]*>drag the robot<\/text>/, '');
  if (!numbers) svg = svg.replace(/<g class="lfSim__tag">.*?<\/g>/g, '');
  return svg.replace(/viewBox="[^"]+"/, `viewBox="${TAPE - VW / 2} 20 ${VW} ${VH}"`)
    .replace(/<text x="[^"]*" y="22"([^>]*)>the edge/, `<text x="${TAPE - half - 8}" y="44"$1>the edge`);
}

function errorRow(file, sensors, places, look, desc) {
  const w = 300;
  let body = '';
  const below = places.some((p) => p.below);
  places.forEach((p, i) => {
    const x = i * (w + 16);
    const [b, h] = S.place(errorPanel(sensors, p.x, look), x, 34, w);
    body += S.words(x + w / 2, 22, p.label, {size: 20, anchor: 'middle'}) + b +
      `<rect x="${x + 1}" y="35" width="${w - 2}" height="${h - 2}" ${RADIUS}/>`;
    if (p.below) body += S.words(x + w / 2, 34 + h + 30, p.below, {size: 21, anchor: 'middle', font: MONO, fill: RED});
  });
  S.save(file, 3 * w + 32, 34 + VH + (below ? 46 : 2), body, desc);
}
const one = [
  {label: 'On the white side', x: TAPE - half - 1.4 * ZOOM + gap},
  {label: 'On the edge', x: TAPE - half + gap},
  {label: 'On the tape', x: TAPE + gap},
];
errorRow('s2-5-three-places.svg', 1, one, {steer: false, numbers: false},
  'The left line sensor in three places: on the white side of the tape, on its edge, and on the tape.');
errorRow('s2-5-three-places-steer.svg', 1, one, {steer: true, numbers: true},
  'The same three places with the reading and the steering. White side: 0.20, steer right. Edge: 0.50, straight. Tape: 0.80, steer left.');
errorRow('s2-6-three-places.svg', 2, [
  {label: 'Tape under the left sensor', x: TAPE + gap, below: 'error  0.60'},
  {label: 'Tape in the middle', x: TAPE, below: 'error  0.00'},
  {label: 'Tape under the right sensor', x: TAPE - gap, below: 'error -0.60'},
], {steer: false, numbers: true},
  'Two line sensors and the tape. Under the left sensor: 0.80 and 0.20, error 0.60. In the middle: 0.50 and 0.50, error 0. Under the right sensor: 0.20 and 0.80, error -0.60.');

/* ---------- Robots from the CodeRunSim programs (2-7 and 2-8) ---------- */

const only = {vars: false, shell: false};
const read = (file) => fs.readFileSync(path.join(S.OUT, file), 'utf8').trim();
function panels(file, rows, {w = 300, cols, desc}) {
  let body = '';
  let y = 0;
  let W = 0;
  for (const row of rows) {
    if (row.title) { body += S.words(0, y + 20, row.title, {size: 19}); y += 30; }
    let high = 0;
    row.items.forEach((p, i) => {
      const x = i * (w + 16);
      const [b, h] = S.place(read(p.from), x, y + (p.label ? 28 : 0), w);
      const top = y + (p.label ? 28 : 0);
      if (p.label) body += S.words(x + w / 2, y + 20, p.label, {size: 18, anchor: 'middle'});
      body += b + `<rect x="${x + 1}" y="${top + 1}" width="${w - 2}" height="${h - 2}" ${RADIUS}/>`;
      let end = top + h;
      (p.below || []).forEach(([s, fill, font]) => { end += 26; body += S.words(x + w / 2, end, s, {size: 18, anchor: 'middle', fill: fill || GRAY, ...(font ? {font} : {})}); });
      high = Math.max(high, end - y);
      W = Math.max(W, x + w);
    });
    y += high + 22;
  }
  S.save(file, W, y - 14, body, desc);
}

// 2-7: the follower, on the way and at the cross
S.coderun('part-track-follow.svg', 'track', {lines: 12, ...only});
let n = 13;
while (!/motors are off/.test(S.coderun('part-track-cross.svg', 'track', {lines: n, ...only}).note)) n += 1;
panels('s2-7-follow-then-stop.svg', [{items: [
  {from: 'part-track-follow.svg', label: 'On the way', below: [['is_at_cross() is False', RED, MONO], ['so the loop follows the line', GRAY]]},
  {from: 'part-track-cross.svg', label: 'At the cross', below: [['is_at_cross() is True', GREEN, MONO], ['so the loop is over', GRAY]]},
]}], {w: 440, desc: 'Two moments of the program. On the way, the robot follows the line and is_at_cross() is False. At the cross, both sensors are on the strip, is_at_cross() is True and the loop is over.'});
panels('s2-7-stopped.svg', [{items: [{from: 'part-track-cross.svg'}]}], {w: 440, desc: 'The robot stopped with its sensors on the cross. The hole between its wheels is well behind the cross.'});

// 2-8: what ends a turn
for (const floor of ['short', 'grid']) {
  S.coderun(`part-spin-${floor}-start.svg`, 'spin', {opts: {floor}, lines: 0, ...only});
  for (const blind of [10, 60, 120]) S.coderun(`part-spin-${floor}-${blind}.svg`, 'spin', {opts: {floor, blind}, ...only});
}
panels('s2-8-two-floors.svg', [{items: [
  {from: 'part-spin-short-start.svg', label: 'Your short cross'},
  {from: 'part-spin-grid-start.svg', label: 'A long cross street'},
]}], {w: 330, desc: 'The robot with its center on the cross, facing right. On the left the cross is a short strip. On the right it is a long street.'});
const stops = (floor, says) => [10, 60, 120].map((b, i) => ({
  from: `part-spin-${floor}-${b}.svg`, label: `Step 1 turns ${b} degrees`, below: [[says[i][0], says[i][1]]],
}));
panels('s2-8-stops-short.svg', [{items: stops('short', [
  ['stops at once', RED], ['finds the circle behind it', GREEN], ['finds the circle behind it', GREEN]])}],
{desc: 'On the short cross. Step 1 at 10 degrees: the robot stops at once. At 60 and at 120 degrees: it turns until it finds the circle again, behind it.'});
panels('s2-8-stops-long.svg', [{items: stops('grid', [
  ['stops at once', RED], ['finds the cross street', GREEN], ['passes it, finds the wrong line', RED]])}],
{desc: 'On the long cross street. Step 1 at 10 degrees: the robot stops at once. At 60 degrees: it stops on the cross street, a quarter turn. At 120 degrees: it has passed the cross street and finds the line behind it.'});
