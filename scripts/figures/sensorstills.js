/*
 * Still pictures of the Lesson 2-1, 2-4 and 5-5 sensor animations, for the
 * slide decks (a pptx can't hold the animation). Uses the components' own
 * robot drawing (XrpTop) and models (lineFollowCore.js, SensorSims.js), so
 * the stills match the pages.
 *
 *   node scripts/figures/sensorstills.js
 *
 * Writes into scripts/figures/out/:
 *   line-reading-sim-still.svg        2-1: both on white, left on the tape, right on the tape
 *   random-bounce-step1-still.svg     2-4: turn(180) next to randint(90, 270)
 *   random-bounce-ranges-still.svg    2-4: the three Step 2 ranges after 90 seconds
 *   rangefinder-sim-still.svg         5-5: box at 12 cm, box at 50 cm, no box
 *
 * The bounce runs use a fixed seed, so the pictures don't change between runs.
 */
const fs = require('fs');
const path = require('path');
const babel = require('@babel/core');

const repo = path.resolve(__dirname, '..', '..');
const tmp = path.join(__dirname, 'out', '.sensorstills-build');
fs.mkdirSync(tmp, {recursive: true});
for (const f of ['lineFollowCore.js', 'LineFollowSims.js', 'SensorSims.js']) {
  let src = fs.readFileSync(path.join(repo, 'src/components', f), 'utf8');
  if (f === 'SensorSims.js') src += '\nexport {MODES, INSIDE, newBounceWorld, bounceStep, RF};\n';
  const out = babel.transformSync(src, {
    filename: f, babelrc: false, configFile: false,
    presets: [['@babel/preset-env', {targets: {node: 'current'}, modules: 'commonjs'}], '@babel/preset-react'],
  });
  fs.writeFileSync(path.join(tmp, f), out.code);
}
// react lives in the repo's node_modules; point the build folder at it.
const React = require(path.join(repo, 'node_modules', 'react'));
const {renderToStaticMarkup} = require(path.join(repo, 'node_modules', 'react-dom', 'server'));
const Module = require('module');
const origResolve = Module._resolveFilename;
Module._resolveFilename = function (req, ...rest) {
  if (req === 'react' || req.startsWith('react/') || req.startsWith('react-dom')) {
    return origResolve.call(this, path.join(repo, 'node_modules', req), ...rest);
  }
  return origResolve.call(this, req, ...rest);
};
const core = require(path.join(tmp, 'lineFollowCore.js'));
const {XrpTop} = require(path.join(tmp, 'LineFollowSims.js'));
const sims = require(path.join(tmp, 'SensorSims.js'));
const {LS, XRP_UNIT_CM, CIRCLE, lineValue} = core;

const robot = renderToStaticMarkup(React.createElement(XrpTop, {showSensors: false}));
const robotWithSensors = renderToStaticMarkup(React.createElement(XrpTop, {}));

const PURPLE = '#8b5cf6';
const CYAN = '#06b6d4';
const NAVY = '#142D50';
const RED = '#D1182C';
const GREEN = '#2E7D32';
const FONT = 'Montserrat, sans-serif';
const MONO = 'Fira Mono, monospace';
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const W = 680;
const svgDoc = (h, title, desc, body) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${h}" role="img" aria-label="${esc(desc)}">` +
  `<title>${esc(title)}</title><desc>${esc(desc)}</desc>` +
  `<rect width="${W}" height="${h}" fill="#ffffff"/>${body}</svg>\n`;
const text = (x, y, s, {size = 16, weight = 700, fill = NAVY, family = FONT, anchor = 'middle'} = {}) =>
  `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${family}" font-weight="${weight}" font-size="${size}" fill="${fill}">${esc(s)}</text>`;

/* ---------- 2-1: what the two sensors read ---------- */

function lineReadingStill() {
  const PW = 220;
  const GAP = 10;
  const Z = 20; // px per cm
  const sceneTop = 34;
  const sceneH = 190;
  const half = LS.tapeCm / 2;
  const gapPx = (LS.gapCm / 2) * Z;
  const tapeX = PW / 2;
  const sy = sceneTop + 150;
  const panels = [
    {label: 'Both on white', x: tapeX - half * Z - 1.5 * Z - gapPx, tapeAt: tapeX + 40},
    {label: 'Left on the tape', x: tapeX + gapPx, tapeAt: tapeX},
    {label: 'Right on the tape', x: tapeX - gapPx, tapeAt: tapeX},
  ];
  let body = '';
  const said = [];
  panels.forEach((p, i) => {
    const ox = i * (PW + GAP);
    // panel 0: slide the picture so the robot sits in the middle
    const tapeAt = i === 0 ? p.tapeAt : p.tapeAt;
    const x = i === 0 ? tapeAt - half * Z - 1.5 * Z - gapPx : p.x;
    const lx = x - gapPx;
    const rx = x + gapPx;
    const left = lineValue((lx - tapeAt) / Z, half);
    const right = lineValue((rx - tapeAt) / Z, half);
    said.push(`${p.label}: left ${left.toFixed(2)}, right ${right.toFixed(2)}.`);
    const axleY = sy + LS.aheadOfAxle * Z;
    const scale = Z * XRP_UNIT_CM;
    body += `<g transform="translate(${ox} 0)">`;
    body += text(PW / 2, 22, p.label);
    body += `<clipPath id="lr${i}"><rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" rx="10"/></clipPath>`;
    body += `<g clip-path="url(#lr${i})"><rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" fill="#fbfbf8"/>`;
    body += `<rect x="${tapeAt - half * Z}" y="${sceneTop}" width="${LS.tapeCm * Z}" height="${sceneH}" fill="#151515"/>`;
    body += `<g transform="translate(${x} ${axleY}) scale(${scale})"><g opacity="0.55">${robot}</g></g>`;
    body += `<circle cx="${lx}" cy="${sy}" r="8" fill="${PURPLE}" stroke="#fff" stroke-width="3"/>`;
    body += `<circle cx="${rx}" cy="${sy}" r="8" fill="${CYAN}" stroke="#fff" stroke-width="3"/>`;
    body += `</g><rect x="0.5" y="${sceneTop + 0.5}" width="${PW - 1}" height="${sceneH - 1}" rx="10" fill="none" stroke="#d6d8db"/>`;
    const ty = sceneTop + sceneH + 34;
    body += text(PW / 4 + 4, ty, `left ${left.toFixed(2)}`, {family: MONO, size: 17, fill: PURPLE});
    body += text((3 * PW) / 4 - 4, ty, `right ${right.toFixed(2)}`, {family: MONO, size: 17, fill: CYAN});
    body += `</g>`;
  });
  const desc = 'The front of the XRP from above, over a strip of black tape, in three positions. ' + said.join(' ') +
    ' White reads low and black tape reads high, and each sensor reads only what is under it.';
  return svgDoc(272, 'What the two line sensors read', desc, body);
}

/* ---------- 2-4: random bounces ---------- */

function mulberry32(seed) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function runBounce(modeKey, seed, seconds) {
  const realRandom = Math.random;
  Math.random = mulberry32(seed);
  const mode = sims.MODES.find((m) => m.key === modeKey);
  const w = sims.newBounceWorld();
  w.phase = 'drive';
  let t = 0;
  while (t < seconds && w.phase !== 'out') {
    sims.bounceStep(w, 0.02, mode);
    t += 0.02;
  }
  Math.random = realRandom;
  return {w, t, covered: Math.round((100 * w.cells.size) / sims.INSIDE.size)};
}

// Pick a seed whose run is typical of the range: for 90-270 one that stays in,
// for 45-315 one that leaves.
function pickRun(modeKey, seconds, wantOut, before = Infinity) {
  for (let seed = 1; seed < 500; seed++) {
    const r = runBounce(modeKey, seed, seconds);
    const out = r.w.phase === 'out';
    if ((wantOut === undefined || out === wantOut) && r.t < before) return {...r, seed};
  }
  throw new Error(`no seed for ${modeKey}`);
}

function bounceStill(runs, title, intro) {
  const n = runs.length;
  const GAP = 10;
  const PW = (W - GAP * (n - 1)) / n;
  const K = n === 2 ? 3.4 : 2.45; // px per cm
  const sceneTop = 34;
  const sceneH = n === 2 ? 250 : 220;
  let body = '';
  const said = [];
  runs.forEach((r, i) => {
    const ox = i * (PW + GAP);
    const cx = PW / 2;
    const cy = sceneTop + sceneH / 2;
    const P = (x, y) => [cx + (x - CIRCLE.cx) * K, cy + (y - CIRCLE.cy) * K];
    const {w} = r;
    const [px, py] = P(w.x, w.y);
    const deg = 90 - (w.h * 180) / Math.PI;
    const out = w.phase === 'out';
    const pts = w.trail.map(([x, y]) => P(x, y).map((v) => v.toFixed(1)).join(',')).join(' ');
    body += `<g transform="translate(${ox.toFixed(1)} 0)">`;
    body += text(PW / 2, 22, r.label, {family: MONO, size: n === 2 ? 17 : 15});
    body += `<clipPath id="b${title.length}${i}"><rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" rx="10"/></clipPath>`;
    body += `<g clip-path="url(#b${title.length}${i})"><rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" fill="#fbfbf8"/>`;
    body += `<circle cx="${cx}" cy="${cy}" r="${CIRCLE.r * K}" fill="none" stroke="#151515" stroke-width="${LS.tapeCm * K}"/>`;
    body += `<polyline points="${pts}" fill="none" stroke="rgba(209, 24, 44, 0.45)" stroke-width="${n === 2 ? 2.5 : 2}" stroke-linejoin="round" stroke-linecap="round"/>`;
    body += `<g transform="translate(${px.toFixed(1)} ${py.toFixed(1)}) rotate(${deg.toFixed(1)}) scale(${(K * XRP_UNIT_CM).toFixed(4)})">${robotWithSensors}</g>`;
    body += `</g><rect x="0.5" y="${sceneTop + 0.5}" width="${PW - 1}" height="${sceneH - 1}" rx="10" fill="none" stroke="#d6d8db"/>`;
    const ty = sceneTop + sceneH + 28;
    const verdict = out ? `left the circle after ${Math.round(r.t)} s` : `${r.covered}% of the floor`;
    body += text(PW / 2, ty, verdict, {size: 16, fill: out ? RED : r.good ? GREEN : NAVY});
    body += text(PW / 2, ty + 22, `${w.bounces} bounces`, {size: 13, weight: 500, fill: '#495057'});
    body += `</g>`;
    said.push(`${r.label}: ${out ? `left the circle after ${Math.round(r.t)} seconds` : `covered ${r.covered} percent of the floor`}, ${w.bounces} bounces.`);
  });
  const desc = `${intro} ${said.join(' ')}`;
  return svgDoc(sceneTop + sceneH + 62, title, desc, body);
}

/* ---------- 5-5: the rangefinder ---------- */

function rangefinderStill() {
  const {RF} = sims;
  const rowH = 150;
  const rows = [
    {label: 'Box at 12 cm', cm: 12, present: true},
    {label: 'Box at 50 cm', cm: 50, present: true},
    {label: 'No box', cm: 0, present: false},
  ];
  // The scene is the component's side view, cropped to y 100..250 and x 40..480.
  const cropY = 96;
  const s = 0.95;
  let body = '';
  const said = [];
  rows.forEach((r, i) => {
    const oy = i * rowH;
    const reading = r.present ? r.cm + 0.3 : 65535;
    const blocked = reading < RF.obstacleCm;
    const boxX = RF.sensorX + r.cm * RF.scale;
    const thX = RF.sensorX + RF.obstacleCm * RF.scale;
    let g = '';
    g += `<rect x="0" y="${RF.floorY}" width="470" height="40" fill="#e4ddd0"/>`;
    for (let c = 0; c <= 60; c += 10) {
      const x = RF.sensorX + c * RF.scale;
      g += `<line x1="${x}" x2="${x}" y1="${RF.floorY + 6}" y2="${RF.floorY + (c % 50 === 0 ? 20 : 14)}" stroke="#6b6258" stroke-width="1.5"/>`;
      if (c % 20 === 0) g += text(x, RF.floorY + 34, `${c} cm`, {size: 12, weight: 500, fill: '#495057'});
    }
    g += `<line x1="${thX}" x2="${thX}" y1="104" y2="${RF.floorY}" stroke="#b5172a" stroke-width="2" stroke-dasharray="6 4"/>`;
    if (i === 1) g += text(thX + 6, 124, 'OBSTACLE_CM = 15', {size: 12, weight: 600, fill: '#b5172a', anchor: 'start'});
    g += `<g stroke-linejoin="round">` +
      `<rect x="52" y="150" width="96" height="32" rx="7" fill="#D3D7DB" stroke="#5F666D" stroke-width="2"/>` +
      `<rect x="76" y="137" width="44" height="13" rx="2" fill="#D1182C"/>` +
      `<circle cx="84" cy="187" r="18" fill="#2B2B2B"/><circle cx="84" cy="187" r="6" fill="#AEB4BA"/>` +
      `<circle cx="134" cy="197" r="8" fill="#2B2B2B"/>` +
      `<rect x="142" y="150" width="9" height="32" rx="2" fill="#B5172A"/>` +
      `<circle cx="${RF.sensorX - 3}" cy="${RF.sensorY - 7}" r="6" fill="#E4E7EA" stroke="#868E96" stroke-width="1.5"/>` +
      `<circle cx="${RF.sensorX - 3}" cy="${RF.sensorY + 7}" r="6" fill="#E4E7EA" stroke="#868E96" stroke-width="1.5"/></g>`;
    const arc = (x, back) => back
      ? `<path d="M ${x + 6} ${RF.sensorY - 16} Q ${x - 6} ${RF.sensorY} ${x + 6} ${RF.sensorY + 16}" fill="none" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>`
      : `<path d="M ${x - 6} ${RF.sensorY - 16} Q ${x + 6} ${RF.sensorY} ${x - 6} ${RF.sensorY + 16}" fill="none" stroke="#10b981" stroke-width="3" stroke-linecap="round"/>`;
    if (r.present) {
      const span = boxX - RF.sensorX;
      g += arc(RF.sensorX + 8 + span * 0.55, false);
      g += arc(RF.sensorX + 8 + span * 0.25, true);
      g += `<rect x="${boxX}" y="110" width="46" height="${RF.floorY - 110}" rx="3" fill="#c8a06a" stroke="#8b6b3e" stroke-width="2"/>`;
      g += `<path d="M ${boxX} 140 h 46" stroke="#8b6b3e" stroke-width="2"/>`;
    } else {
      g += arc(RF.sensorX + 60, false);
      g += arc(RF.sensorX + 160, false).replace('stroke-width="3"', 'stroke-width="3" opacity="0.5"');
      g += arc(RF.sensorX + 260, false).replace('stroke-width="3"', 'stroke-width="3" opacity="0.2"');
      g += text(360, 135, 'nothing comes back', {size: 14, weight: 600, fill: '#495057'});
    }
    body += `<g transform="translate(0 ${oy}) "><g transform="scale(${s}) translate(-30 ${-cropY})">${g}</g>`;
    if (i < rows.length - 1) body += `<line x1="0" x2="${W}" y1="${rowH - 2}" y2="${rowH - 2}" stroke="#e9ecef" stroke-width="2"/>`;
    // the readout
    const rx = 452;
    body += text(rx, 30, r.label, {anchor: 'start', size: 16});
    body += text(rx, 62, `ahead_cm  ${r.present ? reading.toFixed(1) : '65535'}`, {anchor: 'start', family: MONO, size: 17, fill: '#343A40'});
    body += `<rect x="${rx}" y="78" width="222" height="32" rx="6" fill="#111820"/>`;
    body += text(rx + 10, 100, blocked ? 'OBSTACLE DETECTED' : 'Path is clear', {anchor: 'start', family: MONO, size: 15, weight: 600, fill: blocked ? '#fbbf24' : '#c7f5d9'});
    body += `</g>`;
    said.push(`${r.label}: ahead_cm reads ${r.present ? reading.toFixed(1) : 65535}, and the program prints ${blocked ? 'OBSTACLE DETECTED' : 'Path is clear'}.`);
  });
  const desc = 'A side view of the XRP with its rangefinder facing a box, in three rows, with a dashed line at OBSTACLE_CM, 15 cm. ' + said.join(' ') + ' With no box the reading is 65535, which is not less than OBSTACLE_CM, so the path reads as clear.';
  return svgDoc(rowH * rows.length - 4, 'The rangefinder with a box close, a box far away, and no box', desc, body);
}

const outDir = path.join(__dirname, 'out');
fs.mkdirSync(outDir, {recursive: true});
fs.writeFileSync(path.join(outDir, 'line-reading-sim-still.svg'), lineReadingStill());

const r180 = {...runBounce('180', 1, 60), label: 'turn(180)'};
const r90a = {...pickRun('90', 60, false), label: 'randint(90, 270)', good: true};
fs.writeFileSync(path.join(outDir, 'random-bounce-step1-still.svg'), bounceStill([r180, r90a],
  'The bounce program with turn(180) and with randint(90, 270), after a minute',
  'Two runs of the bounce program inside a circle of black tape, one minute each, with a red trail where the robot went.'));

const r170 = {...pickRun('170', 90), label: 'randint(170, 190)'};
const r90 = {...pickRun('90', 90, false), label: 'randint(90, 270)', good: true};
const r45 = {...pickRun('45', 90, true, 25), label: 'randint(45, 315)'};
fs.writeFileSync(path.join(outDir, 'random-bounce-ranges-still.svg'), bounceStill([r170, r90, r45],
  'The three Step 2 ranges after 90 seconds',
  'Three runs of the bounce program inside a circle of black tape, up to 90 seconds each, with a red trail where the robot went.'));
for (const r of [r180, r90a, r170, r90, r45]) {
  process.stdout.write(`${r.label} seed ${r.seed || 1}: ${r.w.phase} t=${r.t.toFixed(0)} covered=${r.covered} bounces=${r.w.bounces}\n`);
}

fs.writeFileSync(path.join(outDir, 'rangefinder-sim-still.svg'), rangefinderStill());
fs.rmSync(tmp, {recursive: true, force: true});
