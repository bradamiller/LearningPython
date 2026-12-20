/*
 * Still pictures of the Lesson 2-5 and 2-6 line-following animations, for the
 * slide decks (a pptx can't hold the animation). Uses the components' own
 * robot drawing (XrpTop) and robot model (lineFollowCore.js), so the stills
 * match the pages.
 *
 *   node scripts/figures/lfstills.js
 *
 * Writes into scripts/figures/out/:
 *   line-error-sim-still.svg       one sensor: on white, on the edge, on the line
 *   line-error-sim-two-still.svg   two sensors: line under left, middle, right
 *   kp-sim-still.svg               the one-sensor follower at KP 0.2, 0.5, 1.0
 */
const fs = require('fs');
const path = require('path');
const babel = require('@babel/core');

const repo = path.resolve(__dirname, '..', '..');
const tmp = path.join(__dirname, 'out', '.lfstills-build');
fs.mkdirSync(tmp, {recursive: true});
for (const f of ['lineFollowCore.js', 'LineFollowSims.js']) {
  const src = fs.readFileSync(path.join(repo, 'src/components', f), 'utf8');
  const out = babel.transformSync(src, {
    filename: f, babelrc: false, configFile: false,
    presets: [['@babel/preset-env', {targets: {node: 'current'}, modules: 'commonjs'}], '@babel/preset-react'],
  });
  fs.writeFileSync(path.join(tmp, f), out.code);
}
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');
const core = require(path.join(tmp, 'lineFollowCore.js'));
const {XrpTop} = require(path.join(tmp, 'LineFollowSims.js'));
const {LS, SETPOINT, XRP_UNIT_CM, CIRCLE, lineValue, newRobot, step, sensorPoints, clamp} = core;

const robot = renderToStaticMarkup(React.createElement(XrpTop, {showSensors: false}));

const PURPLE = '#8b5cf6';
const CYAN = '#06b6d4';
const LEFT_COL = '#2563eb';
const RIGHT_COL = '#f59e0b';
const STRAIGHT_COL = '#10b981';
const NAVY = '#142D50';
const FONT = 'Montserrat, sans-serif';
const MONO = 'Fira Mono, monospace';
const MINUS = '\u2212';
const fmt = (v) => (Math.abs(v) < 0.005 ? '0.00' : (v > 0 ? '+' : MINUS) + Math.abs(v).toFixed(2));
const steerColor = (t) => (Math.abs(t) < 0.02 ? STRAIGHT_COL : t > 0 ? LEFT_COL : RIGHT_COL);
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

// The components' curved steering arrow, as SVG text.
function steerArrow(x, y, turn, max, len) {
  const f = clamp(Math.abs(turn) / max, 0, 1);
  const dir = turn > 0 ? -1 : 1;
  const col = steerColor(turn);
  if (f < 0.03) {
    return `<g stroke="${col}" stroke-width="7" stroke-linecap="round" fill="${col}">` +
      `<line x1="${x}" y1="${y}" x2="${x}" y2="${y - len + 6}"/>` +
      `<path d="M ${x - 11} ${y - len + 10} L ${x} ${y - len - 6} L ${x + 11} ${y - len + 10} Z" stroke-width="2"/></g>`;
  }
  const ex = x + dir * f * 1.5 * len;
  const ey = y - len + f * 0.4 * len;
  const cx = x;
  const cy = y - len;
  const ang = Math.atan2(ey - cy, ex - cx);
  const hx = (a) => (ex + 12 * Math.cos(ang + a)).toFixed(1);
  const hy = (a) => (ey + 12 * Math.sin(ang + a)).toFixed(1);
  return `<path d="M ${x} ${y} Q ${cx} ${cy} ${ex.toFixed(1)} ${ey.toFixed(1)}" fill="none" stroke="${col}" stroke-width="7" stroke-linecap="round"/>` +
    `<path d="M ${(ex + 6 * Math.cos(ang)).toFixed(1)} ${(ey + 6 * Math.sin(ang)).toFixed(1)} L ${hx(2.5)} ${hy(2.5)} L ${hx(-2.5)} ${hy(-2.5)} Z" fill="${col}"/>`;
}

const W = 680;
const PW = 220;
const GAP = 10;
const panelX = (i) => i * (PW + GAP);

function errorStill(two) {
  const Z = 20; // px per cm
  const H = 360;
  const sceneTop = 34;
  const sceneH = 190;
  const half = LS.tapeCm / 2;
  const gapPx = (LS.gapCm / 2) * Z;
  const tapeX = PW / 2;
  const sy = sceneTop + 150;
  const presets = two
    ? [{label: 'Line under left', x: tapeX + gapPx},
      {label: 'Line in the middle', x: tapeX},
      {label: 'Line under right', x: tapeX - gapPx}]
    : [{label: 'On white', x: tapeX - half * Z - 1.4 * Z + gapPx + 20},
      {label: 'On the edge', x: tapeX - half * Z + gapPx},
      {label: 'On the line', x: tapeX + gapPx}];
  // In the one-sensor case shift the tape right so the robot stays centred-ish.
  let body = '';
  presets.forEach((p, i) => {
    const ox = panelX(i);
    const shift = two ? 0 : 0;
    const tx = tapeX + shift;
    // On white: keep the sensor 1.4 cm off the tape, but move the picture so it fits.
    let x = p.x;
    let tapeAt = tx;
    if (!two && i === 0) { tapeAt = tx + 20; x = tapeAt - half * Z - 1.4 * Z + gapPx; }
    const lx = x - gapPx;
    const rx = x + gapPx;
    const left = lineValue((lx - tapeAt) / Z, half);
    const right = lineValue((rx - tapeAt) / Z, half);
    const error = two ? left - right : SETPOINT - left;
    const turn = two ? error : -error;
    const maxErr = two ? LS.black - LS.white : (LS.black - LS.white) / 2;
    const col = steerColor(turn);
    const word = Math.abs(turn) < 0.02 ? 'Drive straight' : turn > 0 ? 'Steer left' : 'Steer right';
    const axleY = sy + LS.aheadOfAxle * Z;
    const scale = Z * XRP_UNIT_CM;
    body += `<g transform="translate(${ox} 0)">`;
    body += `<text x="${PW / 2}" y="22" text-anchor="middle" font-family="${FONT}" font-weight="700" font-size="16" fill="${NAVY}">${p.label}</text>`;
    body += `<clipPath id="c${two ? 2 : 1}${i}"><rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" rx="10"/></clipPath>`;
    body += `<g clip-path="url(#c${two ? 2 : 1}${i})">`;
    body += `<rect x="0" y="${sceneTop}" width="${PW}" height="${sceneH}" fill="#fbfbf8"/>`;
    body += `<rect x="${tapeAt - half * Z}" y="${sceneTop}" width="${LS.tapeCm * Z}" height="${sceneH}" fill="#151515"/>`;
    if (!two) {
      body += `<line x1="${tapeAt - half * Z}" x2="${tapeAt - half * Z}" y1="${sceneTop}" y2="${sceneTop + sceneH}" stroke="#fbbf24" stroke-width="3" stroke-dasharray="8 6"/>`;
    }
    body += `<g transform="translate(${x} ${axleY}) scale(${scale})"><g opacity="0.55">${robot}</g></g>`;
    body += `<circle cx="${lx}" cy="${sy}" r="8" fill="${PURPLE}" stroke="#fff" stroke-width="3"/>`;
    body += `<circle cx="${rx}" cy="${sy}" r="8" fill="${CYAN}" stroke="#fff" stroke-width="3" opacity="${two ? 1 : 0.35}"/>`;
    body += steerArrow(x, sy - 18, turn, maxErr, 52);
    body += `</g>`;
    body += `<rect x="0.5" y="${sceneTop + 0.5}" width="${PW - 1}" height="${sceneH - 1}" rx="10" fill="none" stroke="#d6d8db"/>`;
    // the numbers
    let ty = sceneTop + sceneH + 30;
    const line = (txt, color, size = 15, weight = 600, family = MONO) => {
      body += `<text x="${PW / 2}" y="${ty}" text-anchor="middle" font-family="${family}" font-weight="${weight}" font-size="${size}" fill="${color}">${esc(txt)}</text>`;
    };
    if (two) {
      body += `<text x="${PW / 4 + 4}" y="${ty}" text-anchor="middle" font-family="${MONO}" font-size="15" font-weight="700" fill="${PURPLE}">left ${left.toFixed(2)}</text>`;
      body += `<text x="${(3 * PW) / 4 - 4}" y="${ty}" text-anchor="middle" font-family="${MONO}" font-size="15" font-weight="700" fill="${CYAN}">right ${right.toFixed(2)}</text>`;
      ty += 26;
      line(`error = ${left.toFixed(2)} ${MINUS} ${right.toFixed(2)}`, '#343A40');
    } else {
      body += `<text x="${PW / 2}" y="${ty}" text-anchor="middle" font-family="${MONO}" font-size="15" font-weight="700" fill="${PURPLE}">left ${left.toFixed(2)}</text>`;
      ty += 26;
      line(`error = 0.50 ${MINUS} ${left.toFixed(2)}`, '#343A40');
    }
    ty += 32;
    line(fmt(error), col, 24, 700);
    ty += 28;
    line(word, col, 16, 700, FONT);
    body += `</g>`;
  });
  const title = two
    ? 'Two line sensors over the tape, with left minus right and the way the program steers'
    : 'The left line sensor on white, on the edge and on the tape, with the error and the way the program steers';
  const desc = two
    ? 'Line under the left sensor: left 0.80, right 0.20, error +0.60, steer left. Line in the middle: both 0.50, error 0, drive straight. Line under the right sensor: left 0.20, right 0.80, error -0.60, steer right.'
    : 'On white: left 0.20, error 0.50 - 0.20 = +0.30, steer right toward the line. On the edge: left 0.50, error 0, drive straight. On the line: left 0.80, error -0.30, steer left back off it.';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(desc)}">` +
    `<title>${esc(title)}</title><desc>${esc(desc)}</desc>` +
    `<rect width="${W}" height="${H}" fill="#ffffff"/>${body}</svg>\n`;
}

function kpStill() {
  const H = 302;
  const K = 2.3; // px per cm
  const runs = [
    {kp: 0.2, label: 'KP = 0.2', note: 'too low: drifts off'},
    {kp: 0.5, label: 'KP = 0.5', note: 'about right: holds the edge'},
    {kp: 1.0, label: 'KP = 1.0', note: 'too high: weaves'},
  ];
  let body = '';
  const report = [];
  runs.forEach((r, i) => {
    const w = newRobot();
    const trail = [];
    const dt = 1 / 240;
    let flips = 0;
    let lastSign = 0;
    while (w.t < 9 && !w.lost) {
      step(w, dt, {mode: 'one', kp: r.kp, straight: 0.3});
      const sp = sensorPoints(w);
      const nx = (sp.left.x + sp.right.x) / 2;
      const ny = (sp.left.y + sp.right.y) / 2;
      const last = trail[trail.length - 1];
      if (!last || Math.hypot(nx - last[0], ny - last[1]) > 0.4) trail.push([nx, ny]);
      const sg = Math.abs(w.error) > 0.05 ? Math.sign(w.error) : 0;
      if (sg && sg !== lastSign) { if (lastSign) flips++; lastSign = sg; }
    }
    report.push(`KP ${r.kp}: t=${w.t.toFixed(1)} lost=${w.lost} flips=${flips} dist=${w.dist.toFixed(0)}`);
    const ox = panelX(i);
    const cx = PW / 2;
    const cy = 34 + 112;
    const P = (x, y) => [cx + (x - CIRCLE.cx) * K, cy + (y - CIRCLE.cy) * K];
    const deg = 90 - (w.h * 180) / Math.PI;
    const [px, py] = P(w.x, w.y);
    const sp = sensorPoints(w);
    const [lpx, lpy] = P(sp.left.x, sp.left.y);
    body += `<g transform="translate(${ox} 0)">`;
    body += `<text x="${PW / 2}" y="22" text-anchor="middle" font-family="${MONO}" font-weight="700" font-size="17" fill="${NAVY}">${r.label}</text>`;
    body += `<clipPath id="k${i}"><rect x="0" y="34" width="${PW}" height="224" rx="10"/></clipPath>`;
    body += `<g clip-path="url(#k${i})"><rect x="0" y="34" width="${PW}" height="224" fill="#fbfbf8"/>`;
    body += `<circle cx="${cx}" cy="${cy}" r="${CIRCLE.r * K}" fill="none" stroke="#151515" stroke-width="${LS.tapeCm * K}"/>`;
    body += `<polyline points="${trail.map((p) => P(p[0], p[1]).map((v) => v.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="#2563eb" stroke-width="2" opacity="0.8" stroke-linejoin="round"/>`;
    body += `<g transform="translate(${px.toFixed(1)} ${py.toFixed(1)}) rotate(${deg.toFixed(1)}) scale(${(K * XRP_UNIT_CM).toFixed(4)})">${robot}</g>`;
    body += `<circle cx="${lpx.toFixed(1)}" cy="${lpy.toFixed(1)}" r="3" fill="${PURPLE}" stroke="#fff" stroke-width="1"/>`;
    body += `</g><rect x="0.5" y="34.5" width="${PW - 1}" height="223" rx="10" fill="none" stroke="#d6d8db"/>`;
    const col = i === 1 ? '#2E7D32' : '#D1182C';
    body += `<text x="${PW / 2}" y="288" text-anchor="middle" font-family="${FONT}" font-weight="700" font-size="16" fill="${col}">${r.note}</text>`;
    body += `</g>`;
  });
  const desc = 'The one-sensor follower on a circle of tape at BASE_EFFORT 0.3, with a blue trail where its sensors went. KP 0.2 can\'t turn enough and drifts off the outside of the circle. KP 0.5 follows the edge smoothly. KP 1.0 stays on but weaves from side to side.';
  process.stdout.write(report.join('\n') + '\n');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(desc)}">` +
    `<title>The one-sensor follower at three values of KP</title><desc>${esc(desc)}</desc>` +
    `<rect width="${W}" height="${H}" fill="#ffffff"/>${body}</svg>\n`;
}

const outDir = path.join(__dirname, 'out');
fs.mkdirSync(outDir, {recursive: true});
fs.writeFileSync(path.join(outDir, 'line-error-sim-still.svg'), errorStill(false));
fs.writeFileSync(path.join(outDir, 'line-error-sim-two-still.svg'), errorStill(true));
fs.writeFileSync(path.join(outDir, 'kp-sim-still.svg'), kpStill());
fs.rmSync(tmp, {recursive: true, force: true});
