/*
 * Still pictures of the Module 1 animations ported from the XRP Nano course,
 * for the slide decks (a pptx can't hold the animation). Each still is the
 * component's own drawing, rendered with a chosen state and the site's CSS
 * inlined, so the stills match the pages.
 *
 *   node scripts/figures/m1stills.js
 *
 * Writes into scripts/figures/out/:
 *   gyro-heading-sim-still.svg   1-1: a 90 degree turn, then the drift switch on
 *   square-sim-still.svg         1-4: square (20), (35) and (60), one after another
 *   encoder-sim-still.svg        1-6: the encoder wheel part way through a turn
 *   straight-sim-still.svg       1-6: Straight 30 cm, finished at the flag
 */
const fs = require('fs');
const path = require('path');
const babel = require('@babel/core');

const repo = path.resolve(__dirname, '..', '..');
const tmp = path.join(__dirname, 'out', '.m1stills-build');
fs.mkdirSync(tmp, {recursive: true});
for (const f of ['lineFollowCore.js', 'LineFollowSims.js', 'ShapeSims.js', 'GyroSims.js', 'EncoderSims.js']) {
  const src = fs.readFileSync(path.join(repo, 'src/components', f), 'utf8');
  const out = babel.transformSync(src, {
    filename: f, babelrc: false, configFile: false,
    presets: [['@babel/preset-env', {targets: {node: 'current'}, modules: 'commonjs'}], '@babel/preset-react'],
  });
  fs.writeFileSync(path.join(tmp, f), out.code);
}
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');

// Render a component with chosen starting values for its useState / useRef
// calls, counted in the order the component makes them (hooks it calls,
// like useVisible, count too). A value of undefined keeps the component's own.
const realState = React.useState;
const realRef = React.useRef;
function renderWith(Comp, props, {state = [], ref = []} = {}) {
  let si = 0;
  let ri = 0;
  React.useState = (init) => {
    const v = state[si++];
    return v === undefined ? realState(init) : [v, () => {}];
  };
  React.useRef = (init) => {
    const v = ref[ri++];
    return v === undefined ? realRef(init) : {current: v};
  };
  try {
    return renderToStaticMarkup(React.createElement(Comp, props));
  } finally {
    React.useState = realState;
    React.useRef = realRef;
  }
}

// The first <svg class="sim__svg"> in the markup, whole.
function simSvg(markup) {
  const start = markup.indexOf('<svg', markup.indexOf('sim__svg') - 200);
  const re = /<svg\b|<\/svg>/g;
  re.lastIndex = start;
  let depth = 0;
  let m;
  while ((m = re.exec(markup))) {
    depth += m[0] === '<svg' ? 1 : -1;
    if (depth === 0) return markup.slice(start, re.lastIndex);
  }
  throw new Error('no closing </svg>');
}

// The site's CSS rules that are plain class selectors, as an SVG <style>.
// The font shorthand is split up, since cairosvg doesn't read it.
const FONT = 'Montserrat, sans-serif';
function siteStyle() {
  const css = fs.readFileSync(path.join(repo, 'src/css/custom.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
  const rules = [];
  const re = /([^{}]+)\{([^{}]*)\}/g;
  let m;
  while ((m = re.exec(css))) {
    const sel = m[1].trim();
    // Class selectors, optionally followed by a tag (".gyroSim__compass circle").
    if (!sel.split(',').every((p) => /^\.[\w-]+(\.[\w-]+)*(\s+[a-z]+)?$/.test(p.trim()))) continue;
    if (!/sim|Sim/.test(sel)) continue;
    let body = m[2].replace(/var\(--ifm-font-family-base\)/g, FONT);
    body = body.replace(/font:\s*(\d{3})\s+([\d.]+(?:px|rem))\s+([^;]+)/g, (_, w, s, fam) => {
      const px = s.endsWith('rem') ? `${parseFloat(s) * 16}px` : s;
      return `font-weight: ${w}; font-size: ${px}; font-family: ${fam.trim()}`;
    });
    rules.push(`${sel} { ${body.trim()} }`);
  }
  return `<style>${rules.join('\n')}</style>`;
}
const STYLE = siteStyle();

const NAVY = '#142D50';
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const label = (x, y, s, size = 22) =>
  `<text x="${x}" y="${y}" text-anchor="middle" font-family="${FONT}" font-weight="700" font-size="${size}" fill="${NAVY}">${esc(s)}</text>`;

// Place sim svgs side by side (each scaled to width w) with a label above each.
function compose(file, title, desc, panels, {w, gap = 24, top = 40, extra = ''} = {}) {
  const sizes = panels.map((p) => {
    const vb = p.svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    return {vw: +vb[1], vh: +vb[2]};
  });
  const pw = w || 680;
  const H = Math.max(...sizes.map((s) => (s.vh * pw) / s.vw));
  const W = panels.length * pw + (panels.length - 1) * gap;
  let body = '';
  panels.forEach((p, i) => {
    const x = i * (pw + gap);
    if (p.label) body += label(x + pw / 2, 28, p.label, p.size || 22);
    const inner = p.svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
    const vb = p.svg.match(/viewBox="([^"]+)"/)[1];
    body += `<svg x="${x}" y="${top}" width="${pw}" height="${(sizes[i].vh * pw) / sizes[i].vw}" viewBox="${vb}">${inner}</svg>`;
  });
  const total = top + H;
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${total}" role="img" aria-label="${esc(desc)}">` +
    `<title>${esc(title)}</title><desc>${esc(desc)}</desc>${STYLE}` +
    `<rect width="${W}" height="${total}" fill="#ffffff"/>${body}${extra}</svg>\n`;
  fs.writeFileSync(path.join(__dirname, 'out', file), svg);
  console.log('wrote', file);
}

const lf = require(path.join(tmp, 'LineFollowSims.js'));
void lf;
const {ShapeSim} = require(path.join(tmp, 'ShapeSims.js'));
const gyro = require(path.join(tmp, 'GyroSims.js'));
const enc = require(path.join(tmp, 'EncoderSims.js'));

module.exports = {renderWith, simSvg, compose};
if (process.argv[2] === '--order') {
  // Print the hook order of each component, to set the state lists below.
  for (const [n, C] of [['ShapeSim', ShapeSim], ['Gyro', gyro.GyroHeadingSim], ['Encoder', enc.EncoderSim], ['Straight', enc.StraightSim]]) {
    const log = [];
    React.useState = (init) => { log.push(['state', typeof init === 'function' ? init() : init]); return realState(init); };
    React.useRef = (init) => { log.push(['ref', init]); return realRef(init); };
    renderToStaticMarkup(React.createElement(C, n === 'ShapeSim' ? {variant: 'square'} : {}));
    React.useState = realState; React.useRef = realRef;
    console.log(n, JSON.stringify(log));
  }
  process.exit(0);
}

/* ---------- 1-4: square (20), (35), (60) ---------- */
{
  const sq = (s) => [[0, 0], [s, 0], [s, s], [0, s], [0, 0]];
  const run = {phase: 'done', i: 8, p: 0, x: 0, y: 0, h: 360, turned: 360, trail: sq(60)};
  const svg = simSvg(renderWith(ShapeSim, {variant: 'square'}, {state: [{side: 60}, run, [sq(20), sq(35)]]}));
  compose('square-sim-still.svg', 'square (20), square (35), square (60)',
    'The XRP seen from above, back on its start mark after drawing three squares from the same corner: 20, 35 and 60 cm on a side. The two earlier squares are gray, the last one blue.',
    [{svg, label: 'square (20), then (35), then (60)'}]);
}

/* ---------- 1-1: a 90 degree turn, then drift ---------- */
{
  const fresh = () => ({angle: 90, start: 90, heading: 0, rate: 0, acc: 0, moved: 0, rates: [], headings: [], chips: [], hold: 0, goal: null});
  let a = {...fresh(), goal: {dir: 1, until: 90}};
  for (let t = 0; t < 2; t += 0.05) a = gyro.advance(a, 0.05, 90, false);
  let b = fresh();
  for (let t = 0; t < 6; t += 0.05) b = gyro.advance(b, 0.05, 90, true);
  // The prompt to the reader means nothing on a slide.
  const noPrompt = (svg) => svg.replace('Hold Left or Right, or pick a turn below', '');
  const svgA = noPrompt(simSvg(renderWith(gyro.GyroHeadingSim, {}, {state: [a, 90, false]})));
  const svgB = noPrompt(simSvg(renderWith(gyro.GyroHeadingSim, {}, {state: [b, 90, true]})));
  console.log('gyro headings', a.heading.toFixed(1), b.heading.toFixed(1));
  compose('gyro-heading-sim-still.svg', 'The heading after a turn, and with drift',
    `Two views of the XRP from above. Left: it has turned 90 degrees to the left and the heading reads 90. Right: badly calibrated, it has sat still for 6 seconds and the heading has crept to ${Math.round(b.heading)} degrees anyway.`,
    [{svg: svgA, label: 'Turn left 90°: heading 90'}, {svg: svgB, label: 'Sitting still, drift on'}]);
}

/* ---------- 1-6: the encoder, and Straight finishing ---------- */
{
  const WHEEL = 6.0 * Math.PI;
  const PER = WHEEL / 12;
  const sim = {theta: 0.42 * 2 * Math.PI, simT: 10, open: false, edges: [], arrived: 5, count: 5, flash: 0, target: null};
  const svgE = simSvg(renderWith(enc.EncoderSim, {}, {state: [true, 0, false, 0.25], ref: [undefined, sim]}));
  compose('encoder-sim-still.svg', 'The encoder counting',
    'A wheel with a slotted disk on its axle. Each time a slot passes the light sensor, a pulse goes down the wire and the count goes up by one. The count reads 5.',
    [{svg: svgE}], {top: 0});
  const goal = Math.round(30 / PER) * PER;
  const runS = {d: goal, t: 2, going: false, goal};
  const svgS = simSvg(renderWith(enc.StraightSim, {}, {state: [true, 30, 0.5, [0.5], false, 0], ref: [undefined, runS]}));
  compose('straight-sim-still.svg', 'Straight 30 cm, finished',
    'An XRP has driven along a ruler to a flag at 30 cm. Every box in the row of pulse boxes is lit, so it stopped.',
    [{svg: svgS}], {top: 0});
}
