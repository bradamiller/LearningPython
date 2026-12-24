/*
 * Still pictures of the site's animations, for the slide decks (a pptx can't
 * hold the animation). Every still is the component's own drawing, rendered
 * with a chosen state and the site's CSS inlined, so slides match the pages.
 *
 *   node scripts/figures/stills/m1.js        one spec file for each module
 *
 * Output goes to scripts/figures/out/stills/. Copy what a deck uses into
 * scripts/slides/decks/m<N>/fig/ (slides only) and commit it there.
 *
 * coderun(file, program, {opts, lines, side, vars, shell, robot, w})
 *   The robot drawing of <CodeRunSim program>, after `lines` lines have run
 *   ('all' by default), with the variables and the shell beside it. Put the
 *   program itself on the slide as code, so teachers can edit it.
 * grid(file, 'PlanSim' | 'PlannerSim' | 'HeadingSim' | 'DeliverySim', props, state)
 *   A grid drawing. `state` is merged into the component's own first state.
 *   shell: true adds the printed lines (DeliverySim).
 * drive(file, {arcade, a, b, seconds})   <DriveSim>, after driving that long
 * circles(file, {tries})                 <CircleSim>, one drawing per try
 * wheel(file, {turns})                   <WheelRollSim>
 * plain(file, component, props, {state, ref})   any other component's drawing
 */
const fs = require('fs');
const path = require('path');
const babel = require('@babel/core');

const repo = path.resolve(__dirname, '..', '..', '..');
const OUT = path.join(__dirname, '..', 'out', 'stills');
const tmp = path.join(__dirname, '..', 'out', '.stills-build');
fs.mkdirSync(tmp, {recursive: true});
fs.mkdirSync(OUT, {recursive: true});
for (const f of fs.readdirSync(path.join(repo, 'src/components')).filter((n) => /(Sims|Core)\.js$/.test(n))) {
  const src = fs.readFileSync(path.join(repo, 'src/components', f), 'utf8');
  fs.writeFileSync(path.join(tmp, f), babel.transformSync(src, {
    filename: f, babelrc: false, configFile: false,
    presets: [['@babel/preset-env', {targets: {node: 'current'}, modules: 'commonjs'}], '@babel/preset-react'],
  }).code);
}
const React = require('react');
const {renderToStaticMarkup} = require('react-dom/server');
const part = (f) => require(path.join(tmp, f));

// Render with chosen values for the useState / useRef calls, counted in the
// order the component makes them (hooks it calls count too). undefined keeps
// the component's own value; a function gets that value and returns the new one.
const {useState, useRef} = React;
function renderWith(Comp, props = {}, {state = [], ref = []} = {}) {
  let si = 0;
  let ri = 0;
  React.useState = (init) => {
    const v = state[si++];
    if (v === undefined) return useState(init);
    return [typeof v === 'function' ? v(typeof init === 'function' ? init() : init) : v, () => {}];
  };
  React.useRef = (init) => {
    const v = ref[ri++];
    return v === undefined ? useRef(init) : {current: typeof v === 'function' ? v(init) : v};
  };
  try {
    return renderToStaticMarkup(React.createElement(Comp, props));
  } finally {
    React.useState = useState;
    React.useRef = useRef;
  }
}

// The first <svg class="sim__svg"> in the markup, whole.
function simSvg(markup) {
  const start = markup.lastIndexOf('<svg', markup.indexOf('sim__svg'));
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

// The site's rules that are plain class selectors, as an SVG <style>. The font
// shorthand is split up, since cairosvg doesn't read it.
const FONT = 'Montserrat, sans-serif';
const MONO = "'Fira Mono', monospace";
function siteStyle() {
  const css = fs.readFileSync(path.join(repo, 'src/css/custom.css'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
  const rules = [];
  const re = /([^{}]+)\{([^{}]*)\}/g;
  let m;
  while ((m = re.exec(css))) {
    const sel = m[1].trim();
    if (!sel.split(',').every((p) => /^\.[\w-]+(\.[\w-]+)*(\s+[a-z]+)?$/.test(p.trim()))) continue;
    if (!/sim|Sim/.test(sel)) continue;
    const body = m[2].replace(/var\(--ifm-font-family-base\)/g, FONT)
      .replace(/var\(--ifm-font-family-monospace\)/g, MONO)
      .replace(/font:\s*(\d{3})\s+([\d.]+(?:px|rem))\s+([^;]+)/g, (_, w, s, fam) => {
        const px = s.endsWith('rem') ? `${parseFloat(s) * 16}px` : s;
        return `font-weight: ${w}; font-size: ${px}; font-family: ${fam.trim()}`;
      });
    rules.push(`${sel} { ${body.trim()} }`);
  }
  return `<style>${rules.join('\n')}</style>`;
}
const STYLE = siteStyle();

const NAVY = '#142D50';
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const words = (x, y, s, {size = 16, fill = NAVY, anchor = 'start', weight = 700, font = FONT} = {}) =>
  `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="${font}" font-weight="${weight}" font-size="${size}" fill="${fill}" xml:space="preserve">${esc(s)}</text>`;

const viewBox = (svg) => svg.match(/viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"/).slice(1).map(Number);
// A sim drawing placed at x, y, scaled to width w. Returns [markup, height].
let seq = 0;
function place(svg, x, y, w) {
  const vb = viewBox(svg);
  const h = (vb[3] * w) / vb[2];
  seq += 1; // ids are per drawing on a page, so keep them apart here
  const inner = svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '')
    .replace(/\bid="([^"]+)"/g, `id="s${seq}-$1"`).replace(/href="#([^"]+)"/g, `href="#s${seq}-$1"`)
    .replace(/url\(#([^)]+)\)/g, `url(#s${seq}-$1)`);
  return [`<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="${vb.join(' ')}">${inner}</svg>`, h];
}
function save(file, W, H, body, desc = '') {
  fs.writeFileSync(path.join(OUT, file), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${Math.ceil(H)}" role="img" aria-label="${esc(desc)}">` +
    `<desc>${esc(desc)}</desc>${STYLE}<rect width="${W}" height="${Math.ceil(H)}" fill="#ffffff"/>${body}</svg>\n`);
  console.log('wrote', file);
}

// The shell as a dark box, printed lines and all. Returns [markup, height].
function shellBox(x, y, w, printed, error = '', {size = 16, title = 'Shell'} = {}) {
  const lh = size * 1.45;
  const cols = Math.floor((w - 28) / (size * 0.6));
  const wrapped = [];
  const push = (s, fill) => {
    let rest = String(s);
    do { wrapped.push([rest.slice(0, cols), fill]); rest = rest.slice(cols); } while (rest);
  };
  printed.forEach((p) => String(p).split('\n').forEach((l) => push(l, '#f1f5f9')));
  if (error) String(error).split('\n').forEach((l) => push(l, '#ff9a9a'));
  if (!wrapped.length) push(' ', '#fff');
  const h = wrapped.length * lh + 22;
  let out = words(x, y + 14, title, {size: 14});
  out += `<rect x="${x}" y="${y + 22}" width="${w}" height="${h}" rx="8" fill="#1f2937"/>`;
  wrapped.forEach(([l, fill], i) => { out += words(x + 14, y + 22 + 11 + lh * (i + 0.75), l, {size, fill, weight: 400, font: MONO}); });
  return [out, h + 22];
}
// Variables, one box each, in groups: [[title, {name: value}], ...]
function varBoxes(x, y, w, groups, size = 16) {
  let out = '';
  let cy = y;
  for (const [title, vars] of groups) {
    if (!Object.keys(vars).length) continue;
    out += words(x, cy + 14, title, {size: 14});
    cy += 22;
    let cx = x;
    for (const [name, v] of Object.entries(vars)) {
      const nw = String(name).length * size * 0.6 + 18;
      const vw = Math.max(1, String(v).length) * size * 0.6 + 18;
      if (cx > x && cx + nw + vw > x + w) { cx = x; cy += 38; }
      out += `<rect x="${cx}" y="${cy}" width="${nw + vw}" height="30" rx="6" fill="#e8f0f7" stroke="#22527B"/>` +
        `<rect x="${cx + nw}" y="${cy + 1}" width="${vw - 1}" height="28" rx="5" fill="#ffffff"/>` +
        words(cx + 9, cy + 21, name, {size, font: MONO}) + words(cx + nw + 9, cy + 21, v, {size, font: MONO, fill: '#D1182C'});
      cx += nw + vw + 10;
    }
    cy += 44;
  }
  return [out, cy - y];
}
// Memory boxes, as the page draws them (1-9).
function memory(x, y, vars) {
  let out = '';
  [2040, 2044, 2048, 2052].forEach((a, n) => {
    const name = Object.keys(vars)[n];
    const bx = x + n * 132;
    out += `<rect x="${bx}" y="${y}" width="120" height="112" rx="8" fill="${name ? '#ffffff' : '#f1f3f5'}" stroke="#22527B" stroke-width="2"/>` +
      `<rect x="${bx + 34}" y="${y + 8}" width="52" height="20" rx="4" fill="#e9ecef"/>` + words(bx + 60, y + 23, a, {size: 13, anchor: 'middle'}) +
      (name ? words(bx + 60, y + 68, vars[name], {size: 26, anchor: 'middle', font: MONO}) +
        `<rect x="${bx + 8}" y="${y + 82}" width="104" height="22" rx="4" fill="#D1182C"/>` + words(bx + 60, y + 98, name, {size: 14, anchor: 'middle', fill: '#fff', font: MONO})
        : words(bx + 60, y + 98, 'no name yet', {size: 12, anchor: 'middle', fill: '#6b7480', weight: 500}));
  });
  return [out, 114];
}

/* ---------- One function per kind of animation ---------- */

function coderun(file, program, {opts = {}, lines = 'all', side = 330, vars = true, shell = true, robot, w = 460, desc = ''} = {}) {
  const core = part('codeRunCore.js');
  const {CodeRunSim} = part('CodeRunSims.js');
  const P = core.PROGRAMS[program];
  const o = {...core.startOptions(program), ...opts};
  for (const k of Object.keys(opts)) if (!(k in P.options)) throw new Error(`${program} has no option ${k}: ${Object.keys(P.options)}`);
  const world = core.freshRun(program, o);
  let n = 0;
  while (n !== lines && core.nextLine(world)) {
    n += 1;
    if (n > 20000) throw new Error(`${program} doesn't end; give lines`);
    for (let k = 0; k < 100000; k++) { if (world.hold) core.pressButton(world); if (core.advance(world, 0.02) && !world.more) break; }
  }
  const showRobot = robot === undefined ? P.view !== 'shell' && P.view !== 'memory' : robot;
  let body = '';
  let left = 0;
  let H = 0;
  if (showRobot) {
    const svg = simSvg(renderWith(CodeRunSim, {program}, {state: [true, o, 'idle', false], ref: [undefined, world]}));
    const [b, h] = place(svg, 0, 0, w);
    body += b; H = h; left = w + 24;
  }
  const groups = [['Variables', world.vars], ...world.frames.map((f) => [`Inside ${f.name}`, f.vars])];
  let y = 0;
  if (P.view === 'memory') { const [b, h] = memory(left, y, world.vars); body += b; y += h + 14; side = Math.max(side, 516); }
  else if (vars && groups.some(([, v]) => Object.keys(v).length)) { const [b, h] = varBoxes(left, y, side, groups); body += b; y += h + 6; }
  if (shell && (world.printed.length || world.error)) { const [b, h] = shellBox(left, y, side, world.printed, world.error); body += b; y += h; }
  const W = y ? left + side : w;
  save(file, W, Math.max(H, y + 4), body, desc);
  return {printed: world.printed, vars: world.vars, line: world.line, note: world.note, error: world.error, lines: P.lines(o)};
}

function grid(file, name, props = {}, state = {}, {w = 420, side = 420, shell = false, size = 14, desc = ''} = {}) {
  const G = part('GridSims.js');
  let st;
  const ref = [(init) => init];
  // GridSims keep everything in one ref that starts as null; hand it a full state.
  const first = {
    PlanSim: {trip: 0, pos: [0, 0], angle: 0, plan: [], at: -1, leg: null, t: 0, phase: 'plan'},
    PlannerSim: {start: [0, 0], dest: [2, 3], move: 'dest', done: 0, run: false, t: 0},
    HeadingSim: {pos: [1, 1], angle: 270, target: null, wrong: null, right: false, leg: null, t: 0, wait: 0},
    DeliverySim: {stops: part('gridCore.js').STOPS, edit: false, done: 0, run: false, t: 0, busy: false},
  }[name];
  st = {...first, ...state};
  ref[0] = st;
  const svg = simSvg(renderWith(G[name], props, {ref}));
  let [body, H] = place(svg, 0, 0, w);
  let W = w;
  if (shell) {
    const all = part('gridCore.js').deliveryLines(st.stops, props).slice(0, st.done).map((l) => l.text);
    const [b, h] = shellBox(w + 20, 0, side, typeof shell === 'number' ? all.slice(-shell) : all, '', {size});
    body += b; H = Math.max(H, h + 4); W = w + 20 + side;
  }
  save(file, W, H, body, desc);
}

function drive(file, {arcade: isArcade = false, a = 0, b = 0, seconds = 3, w = 680, desc = ''} = {}) {
  const {DriveSim} = part('DriveSims.js');
  const D = part('driveCore.js');
  const [l, r] = isArcade ? D.arcade(a, b) : [a, b];
  const world = {r: D.newDrive(), cx: 0, cy: 0, trail: [[0, 0]]};
  for (let t = 0; t < seconds; t += 0.004) { D.drive(world.r, 0.004, l, r); if (Math.round(t / 0.004) % 10 === 0) world.trail.push([world.r.x, world.r.y]); }
  // keep the whole trail in view
  const xs = world.trail.map((p) => p[0]); const ys = world.trail.map((p) => p[1]);
  world.cx = (Math.min(...xs) + Math.max(...xs)) / 2; world.cy = (Math.min(...ys) + Math.max(...ys)) / 2;
  const [body, H] = place(simSvg(renderWith(DriveSim, {arcade: isArcade}, {state: [false, true, a, b], ref: [undefined, world]})), 0, 0, w);
  save(file, w, H, body, desc);
}

function plain(file, comp, props = {}, hooks = {}, {w = 680, desc = '', edit = (s) => s} = {}) {
  let C;
  for (const f of fs.readdirSync(tmp)) if (/Sims\.js$/.test(f) && part(f)[comp]) C = part(f)[comp];
  const [body, H] = place(edit(simSvg(renderWith(C, props, hooks))), 0, 0, w);
  save(file, w, H, body, desc);
}

// Print a component's hooks in order, to know which state goes where.
function order(comp, props = {}) {
  let C;
  for (const f of fs.readdirSync(tmp)) if (/Sims\.js$/.test(f) && part(f)[comp]) C = part(f)[comp];
  const log = [];
  React.useState = (init) => { log.push(['state', typeof init === 'function' ? init() : init]); return useState(init); };
  React.useRef = (init) => { log.push(['ref', init]); return useRef(init); };
  renderToStaticMarkup(React.createElement(C, props));
  React.useState = useState; React.useRef = useRef;
  console.log(comp, JSON.stringify(log).slice(0, 1500));
}

module.exports = {coderun, grid, drive, plain, order, part, renderWith, simSvg, place, save, words, shellBox, varBoxes, OUT};
