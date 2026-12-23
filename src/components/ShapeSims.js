import React from 'react';
import {useFrame, XrpTop} from './LineFollowSims';

/**
 * ShapeSim: the XRP seen from above runs a shape program (drive a side, turn a
 * corner, so many times) and draws it with its marker, which sits on the axle,
 * the point it turns about. It keeps a running total of how far it has turned
 * and says at the end whether the shape closed: back on the start mark, facing
 * the way it began. Ported from the XRP Nano course, 2026-12-20.
 *
 *   <ShapeSim variant="free" presets={[...]} />   Repeat n: Straight, Turn, with sliders
 *   <ShapeSim variant="square" />                  calls square(side_length)  (Lesson 1-4)
 *   <ShapeSim variant="polygon" />                 calls polygon(sides, side_length)  (Lesson 1-4)
 *
 * A preset is {label, repeat, side, turn}; for square it is {label, side}, for
 * polygon {label, sides, side}. Positive turns are left (counterclockwise), as
 * on the robot. Sizes are to scale: the XRP is about 17 cm wide.
 */

const XRP_W_CM = 17.2; // XrpTop is 118 units wide; 60 units = 8.75 cm
const XRP_BACK = -50 / 118; // back edge behind the axle, in robot widths
const DRIVE_CM_S = 40; // animation speed, not the robot's
const TURN_DEG_S = 150;
const MAX_SCALE = 7; // px per cm
const VIEW = {w: 680, h: 400, pad: 24, bottom: 34};

const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const rad = (d) => (d * Math.PI) / 180;
const fmt = (n) => (Math.abs(n - Math.round(n)) < 0.05 ? String(Math.round(n)) : n.toFixed(1));

// The list of moves a program makes.
function movesFor(p) {
  const moves = [];
  for (let i = 0; i < p.repeat; i += 1) {
    moves.push({kind: 'straight', cm: p.side, rep: i});
    if (p.turn !== null && p.turn !== undefined) moves.push({kind: 'turn', deg: p.turn, rep: i});
  }
  return moves;
}

// Every corner of the path, in cm, starting at 0,0 facing +x (math axes, y up).
function pathPoints(moves) {
  let x = 0;
  let y = 0;
  let h = 0;
  const pts = [[0, 0]];
  moves.forEach((m) => {
    if (m.kind === 'straight') {
      x += m.cm * Math.cos(rad(h));
      y += m.cm * Math.sin(rad(h));
      pts.push([x, y]);
    } else {
      h += m.deg;
    }
  });
  return pts;
}

// Scale and origin so the given points (cm) fit the picture.
function layout(pointSets) {
  const all = pointSets.flat();
  const m = 13.5; // cm: the robot reaches 13 cm ahead of its axle, less behind and to the sides
  const xs = all.map((p) => p[0]);
  const ys = all.map((p) => p[1]);
  const minX = Math.min(...xs) - m;
  const maxX = Math.max(...xs) + m;
  const minY = Math.min(...ys) - m;
  const maxY = Math.max(...ys) + m;
  const availW = VIEW.w - 2 * VIEW.pad;
  const availH = VIEW.h - VIEW.pad - VIEW.bottom;
  const scale = Math.min(MAX_SCALE, availW / (maxX - minX), availH / (maxY - minY));
  const ox = VIEW.pad + (availW - (maxX - minX) * scale) / 2 - minX * scale;
  const oy = VIEW.pad + (availH - (maxY - minY) * scale) / 2 + maxY * scale;
  return {scale, ox, oy};
}

function programFor(variant, s) {
  if (variant === 'square') return {repeat: 4, side: s.side, turn: 90};
  if (variant === 'polygon') return {repeat: s.sides, side: s.side, turn: 360 / s.sides};
  return {repeat: s.repeat, side: s.side, turn: s.turn};
}

const DEFAULTS = {
  free: {repeat: 4, side: 20, turn: 90},
  square: {side: 20},
  polygon: {sides: 4, side: 25},
};
const DEFAULT_PRESETS = {
  square: [{label: 'square (20)', side: 20}, {label: 'square (35)', side: 35}, {label: 'square (60)', side: 60}],
  polygon: [
    {label: 'polygon (4, 30)', sides: 4, side: 30},
    {label: 'polygon (3, 30)', sides: 3, side: 30},
    {label: 'polygon (6, 20)', sides: 6, side: 20},
    {label: 'polygon (8, 15)', sides: 8, side: 15},
  ],
};

// A ring that fills as the robot turns: one full ring is 360°.
function TurnDial({total}) {
  const r = 30;
  const c = 2 * Math.PI * r;
  const first = clamp(Math.abs(total), 0, 360) / 360;
  const extra = clamp(Math.abs(total) - 360, 0, 360) / 360;
  return (
    <svg viewBox="0 0 80 80" className="shapeSim__dial" aria-hidden="true">
      <circle cx="40" cy="40" r={r} fill="none" stroke="#33404d" strokeWidth="9" />
      <circle cx="40" cy="40" r={r} fill="none" stroke="#fbbf24" strokeWidth="9"
              strokeDasharray={`${first * c} ${c}`} transform="rotate(-90 40 40)" />
      {extra > 0 && (
        <circle cx="40" cy="40" r={r - 9} fill="none" stroke="#10b981" strokeWidth="6"
                strokeDasharray={`${extra * 2 * Math.PI * (r - 9)} ${c}`} transform="rotate(-90 40 40)" />
      )}
      <text x="40" y="45" textAnchor="middle" className="shapeSim__dialText">{fmt(Math.abs(total))}°</text>
    </svg>
  );
}

export function ShapeSim({
  variant = 'free',
  presets,
  start,
  unrolled = false,
  sliders = variant !== 'free' || !unrolled,
  hideProgram = false,
  keepTrails = variant !== 'free',
  judge = true,
  sideMax = variant === 'square' ? 60 : 40,
  sidesMax = 12,
  label,
}) {
  const [settings, setSettings] = React.useState({...DEFAULTS[variant], ...(start || {})});
  const program = programFor(variant, settings);
  const moves = React.useMemo(() => movesFor(program), [program.repeat, program.side, program.turn]);
  const plan = React.useMemo(() => pathPoints(moves), [moves]);
  const allPresets = presets || DEFAULT_PRESETS[variant] || [];

  const [run, setRun] = React.useState({phase: 'idle', i: 0, p: 0, x: 0, y: 0, h: 0, turned: 0, trail: [[0, 0]]});
  const [kept, setKept] = React.useState([]);

  const view = layout([plan, ...kept, run.trail]);
  const sx = (x) => view.ox + x * view.scale;
  const sy = (y) => view.oy - y * view.scale;

  const begin = (next) => {
    if (keepTrails && run.trail.length > 1) setKept((k) => [...k.slice(-3), run.trail]);
    if (next) setSettings((s) => ({...s, ...next}));
    setRun({phase: 'running', i: 0, p: 0, x: 0, y: 0, h: 0, turned: 0, trail: [[0, 0]]});
  };
  const reset = () => {
    setKept([]);
    setRun({phase: 'idle', i: 0, p: 0, x: 0, y: 0, h: 0, turned: 0, trail: [[0, 0]]});
  };
  const change = (key, v) => {
    setSettings((s) => ({...s, [key]: v}));
    if (run.phase !== 'idle') {
      if (keepTrails && run.trail.length > 1) setKept((k) => [...k.slice(-3), run.trail]);
      setRun({phase: 'idle', i: 0, p: 0, x: 0, y: 0, h: 0, turned: 0, trail: [[0, 0]]});
    }
  };

  useFrame(run.phase === 'running', (dt) => {
    setRun((r) => {
      if (r.phase !== 'running') return r;
      let {i, p, x, y, h, turned, trail} = r;
      let budget = dt;
      while (budget > 0 && i < moves.length) {
        const m = moves[i];
        if (m.kind === 'straight') {
          const left = m.cm - p;
          const step = Math.min(left, DRIVE_CM_S * budget);
          x += step * Math.cos(rad(h));
          y += step * Math.sin(rad(h));
          p += step;
          budget -= step / DRIVE_CM_S;
          trail = [...trail, [x, y]];
          if (p >= m.cm - 1e-6) { i += 1; p = 0; }
        } else {
          const left = Math.abs(m.deg) - p;
          const step = Math.min(left, TURN_DEG_S * budget);
          const sign = m.deg < 0 ? -1 : 1;
          h += sign * step;
          turned += sign * step;
          p += step;
          budget -= step / TURN_DEG_S;
          if (p >= Math.abs(m.deg) - 1e-6) { i += 1; p = 0; }
        }
      }
      return {phase: i >= moves.length ? 'done' : 'running', i, p, x, y, h, turned, trail};
    });
  });

  // Where the robot is drawn: at rest before a run, else where the run has it.
  const rx = run.phase === 'idle' ? 0 : run.x;
  const ry = run.phase === 'idle' ? 0 : run.y;
  const rh = run.phase === 'idle' ? 0 : run.h;
  const size = XRP_W_CM * view.scale;
  const current = run.phase === 'running' ? moves[run.i] : null;
  const sidesDone = moves.slice(0, run.phase === 'idle' ? 0 : run.i).filter((m) => m.kind === 'straight').length;
  const sidesAll = moves.filter((m) => m.kind === 'straight').length;

  const gap = Math.hypot(run.x, run.y);
  const facing = ((run.h % 360) + 360) % 360;
  const facingSame = facing < 1 || facing > 359;
  let verdict = null;
  if (run.phase === 'done' && judge) {
    if (gap < 1 && facingSame) verdict = {ok: true, text: 'Closed! Back on the start mark, facing the way it began.'};
    else if (gap < 1) verdict = {ok: false, text: `Back on the start mark, but facing a different way (turned ${fmt(Math.abs(run.turned))}° in all).`};
    else verdict = {ok: false, text: `Not closed: it stopped ${fmt(gap)} cm from the start mark, having turned ${fmt(Math.abs(run.turned))}° in all.`};
  }

  // Grid lines every 10 cm, lined up with the start mark.
  const grid = [];
  const step = 10 * view.scale;
  for (let gx = view.ox % step; gx < VIEW.w; gx += step) grid.push(<line key={`x${gx}`} x1={gx} x2={gx} y1="0" y2={VIEW.h} className="shapeSim__grid" />);
  for (let gy = view.oy % step; gy < VIEW.h; gy += step) grid.push(<line key={`y${gy}`} y1={gy} y2={gy} x1="0" x2={VIEW.w} className="shapeSim__grid" />);

  const turnText = variant === 'polygon' ? `360 ÷ sides = ${fmt(program.turn)}` : fmt(program.turn);
  const isOn = (kind, rep) => current && current.kind === kind && (rep === undefined || current.rep === rep);

  let listing;
  if (variant === 'free' && unrolled) {
    const lines = [];
    for (let k = 0; k < program.repeat; k += 1) {
      lines.push(<li key={`s${k}`} className={isOn('straight', k) ? 'is-on' : ''}>Straight cm: {program.side}</li>);
      if (program.turn !== null && program.turn !== undefined) {
        lines.push(<li key={`t${k}`} className={isOn('turn', k) ? 'is-on' : ''}>Turn Deg: {program.turn}</li>);
      }
    }
    listing = (
      <ol className="sim__steps shapeSim__code">
        <li>Wait for button press</li>
        {lines}
      </ol>
    );
  } else {
    const head = variant === 'square'
      ? [<li key="call" className={run.phase === 'running' ? 'is-on' : ''}>square with: side_length {program.side}</li>,
         <li key="def" className="shapeSim__def">to square with: side_length</li>]
      : variant === 'polygon'
        ? [<li key="call" className={run.phase === 'running' ? 'is-on' : ''}>polygon with: sides {program.repeat}, side_length {program.side}</li>,
           <li key="def" className="shapeSim__def">to polygon with: sides, side_length</li>]
        : [];
    const rep = variant === 'polygon' ? `sides (${program.repeat})` : program.repeat;
    const side = variant === 'free' ? program.side : `side_length (${program.side})`;
    listing = (
      <ul className="sim__steps sim__steps--loop shapeSim__code">
        {variant === 'free' && <li>Wait for button press</li>}
        {head}
        <li className={variant !== 'free' ? 'shapeSim__in' : ''}>Repeat {rep} times</li>
        <li className={(variant !== 'free' ? 'shapeSim__in2 ' : 'shapeSim__in1 ') + (isOn('straight') ? 'is-on' : '')}>Straight cm: {side}</li>
        <li className={(variant !== 'free' ? 'shapeSim__in2 ' : 'shapeSim__in1 ') + (isOn('turn') ? 'is-on' : '')}>Turn Deg: {turnText}</li>
      </ul>
    );
  }

  const presetMatches = (pr) => (variant === 'polygon'
    ? pr.sides === settings.sides && pr.side === settings.side
    : variant === 'square'
      ? pr.side === settings.side
      : pr.repeat === settings.repeat && pr.side === settings.side && pr.turn === settings.turn);

  return (
    <figure className="sim shapeSim">
      <div className="sim__stage">
        <svg viewBox={`0 0 ${VIEW.w} ${VIEW.h}`} className="sim__svg" role="img"
             aria-label={label || 'A floor with a 10 cm grid, seen from above, and the XRP on a tape start mark. Run the program and the robot drives each side and turns at each corner, drawing the path with its marker. A panel keeps a running total of how far it has turned and says whether the shape closed.'}>
          <rect x="0" y="0" width={VIEW.w} height={VIEW.h} className="shapeSim__floor" />
          {grid}
          {kept.map((t, k) => (
            <polyline key={k} points={t.map(([x, y]) => `${sx(x)},${sy(y)}`).join(' ')} className="shapeSim__path shapeSim__path--old" />
          ))}
          {/* masking tape start mark: a strip under the robot's back edge and an arrow strip forward */}
          <g transform={`translate(${sx(0)} ${sy(0)})`}>
            <rect x={XRP_BACK * size - 3} y={-size / 2 - 4} width={6} height={size + 8} className="shapeSim__tape" />
            <rect x={XRP_BACK * size} y={-2.5} width={size * 0.9} height={5} className="shapeSim__tape" />
          </g>
          <polyline points={run.trail.map(([x, y]) => `${sx(x)},${sy(y)}`).join(' ')} className="shapeSim__path" />
          <g transform={`translate(${sx(rx)} ${sy(ry)}) rotate(${-rh})`}>
            <g transform={`scale(${size / 118}) rotate(90)`}><XrpTop showSensors={false} /></g>
          </g>
          {run.phase === 'idle' && (
            <text x={VIEW.w / 2} y={VIEW.pad + 4} className="sim__label" textAnchor="middle">Press Run, or pick a program below</text>
          )}
          <g transform={`translate(${VIEW.pad} ${VIEW.h - 14})`}>
            <line x1="0" x2={step} y1="0" y2="0" className="shapeSim__scale" />
            <line x1="0" x2="0" y1="-5" y2="5" className="shapeSim__scale" />
            <line x1={step} x2={step} y1="-5" y2="5" className="shapeSim__scale" />
            <text x={step + 8} y="4" className="sim__small">10 cm</text>
          </g>
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">Turned in all</div>
          <div className="shapeSim__dialRow">
            <TurnDial total={run.phase === 'idle' ? 0 : run.turned} />
            <div className="sim__stat shapeSim__stat">
              Sides driven: <strong>{sidesDone} of {sidesAll}</strong>
              <br />
              One full ring is <strong>360°</strong>.
            </div>
          </div>
          {verdict && <div className={'shapeSim__verdict' + (verdict.ok ? ' is-ok' : '')}>{verdict.text}</div>}
        </div>
        <div className="sim__controls">
          {!hideProgram && listing}
          {sliders && variant === 'free' && (
            <>
              <label className="sim__slider">Repeat: {settings.repeat} times
                <input type="range" min="1" max="12" step="1" value={settings.repeat} onChange={(e) => change('repeat', Number(e.target.value))} />
              </label>
              <label className="sim__slider">Straight: {settings.side} cm
                <input type="range" min="10" max={sideMax} step="5" value={settings.side} onChange={(e) => change('side', Number(e.target.value))} />
              </label>
              <label className="sim__slider">Turn: {settings.turn}°
                <input type="range" min="0" max="180" step="1" value={settings.turn ?? 0} onChange={(e) => change('turn', Number(e.target.value))} />
              </label>
            </>
          )}
          {sliders && variant === 'polygon' && (
            <label className="sim__slider">sides: {settings.sides}
              <input type="range" min="3" max={sidesMax} step="1" value={settings.sides} onChange={(e) => change('sides', Number(e.target.value))} />
            </label>
          )}
          {sliders && variant !== 'free' && (
            <label className="sim__slider">side_length: {settings.side} cm
              <input type="range" min="10" max={sideMax} step="5" value={settings.side} onChange={(e) => change('side', Number(e.target.value))} />
            </label>
          )}
          <div className="sim__buttons">
            {allPresets.map((pr) => (
              <button key={pr.label} type="button"
                      className={'sim__btn' + (presetMatches(pr) && run.phase !== 'idle' ? ' is-active' : '')}
                      onClick={() => begin(variant === 'polygon' ? {sides: pr.sides, side: pr.side}
                        : variant === 'square' ? {side: pr.side} : {repeat: pr.repeat, side: pr.side, turn: pr.turn})}>
                ▶ {pr.label}
              </button>
            ))}
            {(sliders || allPresets.length === 0) && (
              <button type="button" className="sim__btn" onClick={() => begin()}>▶ Run</button>
            )}
            <button type="button" className="sim__btn sim__btn--quiet" onClick={reset}>Reset</button>
          </div>
        </div>
      </div>
    </figure>
  );
}

export default ShapeSim;
