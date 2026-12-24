import React from 'react';
import {XrpTop, useVisible, useFrame} from './LineFollowSims';
import {XRP_UNIT_CM} from './lineFollowCore';
import {newDrive, drive, moveName, MOVES, arcade, clamp, circleAcross, CIRCLES, circleMatch} from './driveCore';

/**
 * Driving animations for Lessons 1-5 and 1-6, adapted from the XRP Nano course's
 * DriveSims.js. The model is in driveCore.js.
 *
 *   <DriveSim />         a slider for each wheel's effort. The robot drives as the
 *                        sliders move, and a list of moves to find fills in as
 *                        students make each one.
 *   <DriveSim arcade />  the same with Arcade's Straight and Turn, showing the effort
 *                        that reaches each wheel.
 *   <CircleSim />        Arcade again, but every try starts from the same spot and the
 *                        view fits the whole circle. Three dashed circles to match,
 *                        and a list of the circles made so far, biggest first.
 *
 * The words sit under the drawing as ordinary text, not inside the SVG, so they
 * stay readable when the drawing shrinks to a phone's width. The drawing itself
 * switches to a narrower floor there (useNarrow), so the robot stays big.
 */

const FWD = '#10b981'; // forward
const BACK = '#d1182c';
const K = 4.6; // px per cm

// True when the figure is phone-sized. Starts false, which is what the server renders.
export function useNarrow(ref) {
  const [narrow, setNarrow] = React.useState(false);
  React.useEffect(() => {
    if (!ref.current || typeof ResizeObserver === 'undefined') return undefined;
    const ro = new ResizeObserver(([e]) => setNarrow(e.contentRect.width < 520));
    ro.observe(ref.current);
    return () => ro.disconnect();
  }, [ref]);
  return narrow;
}

// The robot facing right with an arrow outside each wheel, k px per cm.
function Robot({k, left, right}) {
  const u = XRP_UNIT_CM * k;
  return (
    <g>
      <g transform={`scale(${u.toFixed(4)}) rotate(90)`}><XrpTop /></g>
      <g transform={`scale(${(k / K).toFixed(4)})`}>
        <WheelArrow y={-52} effort={left} />
        <WheelArrow y={52} effort={right} />
      </g>
    </g>
  );
}

const sign = (v) => (Math.abs(v) < 0.005 ? '0' : (v < 0 ? '−' : '') + Math.abs(v).toFixed(2).replace(/\.?0+$/, ''));

// The wheel's push: an arrow along the robot's x, from the axle.
function WheelArrow({y, effort}) {
  const col = effort > 0 ? FWD : BACK;
  const dir = Math.sign(effort);
  const len = 14 + Math.abs(effort) * 62;
  if (Math.abs(effort) < 0.005) return <circle cx="0" cy={y} r="5" fill="#6b7480" />;
  return (
    <g>
      <line x1="0" x2={dir * (len - 9)} y1={y} y2={y} stroke={col} strokeWidth="7" strokeLinecap="round" />
      <path d={`M ${dir * len} ${y} L ${dir * (len - 14)} ${y - 9} L ${dir * (len - 14)} ${y + 9} Z`} fill={col} />
    </g>
  );
}

// A bar from -1 to 1, filled from the middle.
function EffortBar({value}) {
  const px = Math.abs(value) * 60;
  return (
    <svg viewBox="0 0 120 14" className="lfSim__bar" aria-hidden="true">
      <rect x="0" y="2" width="120" height="10" rx="5" fill="#111820" />
      <rect x={value >= 0 ? 60 : 60 - px} y="2" width={px} height="10" rx="3" fill={value >= 0 ? FWD : '#f87171'} />
      <line x1="60" x2="60" y1="0" y2="14" stroke="#e8edf2" strokeWidth="1.5" />
    </svg>
  );
}

function Slider({label, ends, value, onChange}) {
  return (
    <label className="sim__slider">
      <span>{label}: <strong>{sign(value)}</strong></span>
      <input type="range" min="-10" max="10" step="1" value={Math.round(value * 10)}
             onChange={(e) => onChange(Number(e.target.value) / 10)} />
      <span className="driveSim__ends"><span>{ends[0]}</span><span>0</span><span>{ends[1]}</span></span>
    </label>
  );
}

const GOALS = [
  {label: 'Straight', is: (m) => m === 'forward'},
  {label: 'Backward', is: (m) => m === 'backward'},
  {label: 'Curve left', is: (m) => m === 'curve-left'},
  {label: 'Curve right', is: (m) => m === 'curve-right'},
  {label: 'Swing around one wheel', is: (m) => m === 'pivot'},
  {label: 'Spin in place', is: (m) => m === 'spin-left' || m === 'spin-right'},
];

export function DriveSim({arcade: isArcade = false}) {
  const wrap = React.useRef(null);
  const narrow = useNarrow(wrap);
  const W = narrow ? 400 : 680; // floor drawn, px
  const H = 280;
  const visible = useVisible(wrap);
  const [a, setA] = React.useState(0); // left effort, or Straight
  const [b, setB] = React.useState(0); // right effort, or Turn
  const [, force] = React.useReducer((n) => n + 1, 0);
  const world = React.useRef(null);
  const fresh = () => ({r: newDrive(), cx: 0, cy: 0, trail: [[0, 0]]});
  if (!world.current) world.current = fresh();
  const found = React.useRef(GOALS.map(() => 0));

  const [left, right] = isArcade ? arcade(a, b) : [a, b];
  const move = moveName(left, right);
  const w = world.current;
  const moving = move !== 'stopped' || Math.abs(w.r.vl) + Math.abs(w.r.vr) > 0.2;

  useFrame(visible && moving, (dt) => {
    const n = Math.max(1, Math.ceil(dt * 250));
    for (let k = 0; k < n; k++) drive(w.r, dt / n, left, right);
    // the floor scrolls when the robot gets near an edge
    const mx = (W / 2 - 100) / K;
    const my = (H / 2 - 90) / K;
    w.cx = clamp(w.cx, w.r.x - mx, w.r.x + mx);
    w.cy = clamp(w.cy, w.r.y - my, w.r.y + my);
    const last = w.trail[w.trail.length - 1];
    if (Math.hypot(w.r.x - last[0], w.r.y - last[1]) > 0.7) {
      w.trail.push([w.r.x, w.r.y]);
      if (w.trail.length > 500) w.trail.shift();
    }
    GOALS.forEach((g, i) => { if (g.is(move)) found.current[i] += dt; });
    force();
  });

  const reset = () => { world.current = fresh(); setA(0); setB(0); force(); };
  const X = (x) => W / 2 + (x - w.cx) * K;
  const Y = (y) => H / 2 + (y - w.cy) * K;
  const deg = (-w.r.h * 180) / Math.PI;
  const grid = 10 * K; // a line every 10 cm
  const gx = ((X(0) % grid) + grid) % grid;
  const gy = ((Y(0) % grid) + grid) % grid;
  const scaled = isArcade && Math.abs(a) + Math.abs(b) > 1.001;

  return (
    <figure className="sim driveSim" ref={wrap}>
      <div className="sim__stage">
        <svg viewBox={`0 0 ${W} ${H}`} className="sim__svg" role="img"
             aria-label={isArcade
               ? 'The XRP seen from above on a grid floor. Two sliders set Arcade\'s Straight and Turn. An arrow at each wheel shows the effort that Arcade works out for it. With Turn at zero both arrows match and the robot drives straight. A plus Turn makes the right wheel stronger and the robot curves left; a minus Turn curves it right.'
               : 'The XRP seen from above on a grid floor. Two sliders set the effort of the left wheel and the right wheel, from minus 1 to 1. An arrow at each wheel shows which way it pushes and how hard, and the robot drives to match, leaving a trail.'}>
          <rect x="0" y="0" width={W} height={H} fill="#fbfbf8" />
          <g className="shapeSim__grid">
            {Array.from({length: Math.ceil(W / grid) + 1}, (_, i) => <line key={`x${i}`} x1={gx + (i - 1) * grid} x2={gx + (i - 1) * grid} y1="0" y2={H} />)}
            {Array.from({length: Math.ceil(H / grid) + 1}, (_, i) => <line key={`y${i}`} y1={gy + (i - 1) * grid} y2={gy + (i - 1) * grid} x1="0" x2={W} />)}
          </g>
          {w.trail.length > 1 && (
            <polyline points={w.trail.concat([[w.r.x, w.r.y]]).map((p) => `${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ')} className="sim__trail" />
          )}
          <g transform={`translate(${X(w.r.x).toFixed(2)} ${Y(w.r.y).toFixed(2)}) rotate(${deg.toFixed(2)})`}>
            <Robot k={K} left={left} right={right} />
          </g>
        </svg>
        <p className="driveSim__say">{move === 'stopped' ? 'Stopped. Move a slider to drive.' : MOVES[move]}</p>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">{isArcade ? 'What Arcade tells each wheel' : 'Effort at each wheel'}</div>
          <div className="lfSim__rows">
            <span className="sim__dashKey">Left</span>
            <EffortBar value={left} />
            <span className="lfSim__num">{sign(left)}</span>
            <span className="sim__dashKey">Right</span>
            <EffortBar value={right} />
            <span className="lfSim__num">{sign(right)}</span>
          </div>
          {isArcade ? (
            <div className="lfSim__eq driveSim__eq">
              <div>Left = Straight − Turn</div>
              <div>Right = Straight + Turn</div>
              {scaled && <div className="driveSim__small">A wheel can't go past 1, so both are shrunk to fit.</div>}
            </div>
          ) : (
            <div className="lfSim__key driveSim__key">
              <span style={{color: '#34d399'}}>➜ forward</span>
              <span style={{color: '#f87171'}}>➜ backward</span>
            </div>
          )}
        </div>
        <div className="sim__controls">
          <Slider label={isArcade ? 'Straight' : 'Left wheel'} ends={['−1 back', 'forward 1']} value={a} onChange={setA} />
          <Slider label={isArcade ? 'Turn' : 'Right wheel'} ends={isArcade ? ['−1 right', 'left 1'] : ['−1 back', 'forward 1']} value={b} onChange={setB} />
          <div className="sim__buttons">
            <button type="button" className="sim__btn" onClick={() => { setA(0); setB(0); }}>■ Stop</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={reset}>Start over</button>
          </div>
        </div>
        {!isArcade && (
          <div className="driveSim__goals" aria-live="polite">
            <strong>Can you find all six?</strong>
            {GOALS.map((g, i) => {
              const ok = found.current[i] > 0.8;
              return <span key={g.label} className={'driveSim__goal' + (ok ? ' is-found' : '')}>{ok ? '✓' : '○'} {g.label}</span>;
            })}
          </div>
        )}
      </div>
    </figure>
  );
}

/* ---------- Drive a circle ---------- */

const CH = 320; // height of the drawing
const PAD = 18; // cm of floor around the biggest circle: room for the robot
const BIG = CIRCLES[CIRCLES.length - 1].across;
// px per cm that fits a circle this far across, on one side of the start
const fitFor = (W) => (across) => Math.min(CH / (across + PAD), (W / 2) / (across + PAD * 0.6));
const fitWide = fitFor(680);
const fitNarrow = fitFor(560); // on a phone the floor is cut off on the empty side
const cm = (d) => (d < 0.5 ? '0 cm' : `${d.toFixed(0)} cm`);

export function CircleSim() {
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const narrow = useNarrow(wrap);
  const W = narrow ? 420 : 680; // floor drawn, px
  const fit = narrow ? fitNarrow : fitWide;
  const [a, setA] = React.useState(0); // Straight
  const [b, setB] = React.useState(0); // Turn
  const [left, right] = arcade(a, b);
  const [tries, setTries] = React.useState([]);
  const [matched, setMatched] = React.useState([false, false, false]);
  const [, force] = React.useReducer((n) => n + 1, 0);
  const fresh = (k = fitWide(BIG)) => ({r: newDrive(0, 0, Math.PI / 2), trail: [[0, 0]], k, half: false, lap: false});
  const world = React.useRef(null);
  if (!world.current) world.current = fresh();
  const w = world.current;

  const move = moveName(left, right);
  const across = circleAcross(left, right);
  const circling = move !== 'stopped' && Number.isFinite(across);
  const straight = move === 'forward' || move === 'backward';
  // which side of the start the circle is on
  const side = circling && Math.sign(left + right) * Math.sign(right - left) < 0 ? 1 : -1;

  // Every new pair of numbers starts again from the same spot.
  const set = (s, t) => { world.current = fresh(world.current.k); setA(s); setB(t); };
  const startOver = () => { world.current = fresh(fit(BIG)); setA(0); setB(0); setTries([]); setMatched([false, false, false]); };

  const wantK = Math.min(fit(BIG), circling ? fit(across) : Infinity);
  const zooming = Math.abs(w.k - wantK) > 0.005;

  useFrame(visible && (move !== 'stopped' || zooming), (dt) => {
    const m = world.current;
    m.k += (wantK - m.k) * Math.min(1, dt * 5);
    if (move !== 'stopped') {
      const n = Math.max(1, Math.ceil(dt * 250));
      for (let i = 0; i < n; i++) drive(m.r, dt / n, left, right);
      const last = m.trail[m.trail.length - 1];
      if (!m.lap && Math.hypot(m.r.x - last[0], m.r.y - last[1]) > 0.6) m.trail.push([m.r.x, m.r.y]);
      const turned = Math.abs(m.r.h - Math.PI / 2);
      if (turned >= Math.PI && !m.half) m.half = true;
      // A lap counts once the numbers have been left alone for a moment.
      if (turned >= 2 * Math.PI && m.r.t > 1.5 && !m.lap && circling) {
        m.lap = true;
        setTries((t) => [...t.filter((x) => x.a !== a || x.b !== b).slice(-5), {a, b, across}]);
        const hit = circleMatch(across);
        if (hit >= 0) setMatched((d) => d.map((v, i) => v || i === hit));
      }
      // Straight ahead never comes back: once it's off the floor, go again.
      if (straight && Math.abs(m.r.y) * m.k > CH / 2 + 30) world.current = fresh(m.k);
    }
    force();
  });

  // On a phone, slide the floor so the start sits near the side away from the circle.
  const x0 = narrow ? W / 2 - side * 70 : W / 2;
  const X = (x) => x0 + x * w.k;
  const Y = (y) => CH / 2 + y * w.k;
  const deg = (-w.r.h * 180) / Math.PI;
  const grid = 10 * w.k; // a line every 10 cm
  const lines = (mid, len) => {
    const n = Math.ceil(len / grid);
    return Array.from({length: 2 * n + 1}, (_, i) => mid + (i - n) * grid).filter((v) => v >= 0 && v <= len);
  };
  const sized = circling && w.half;
  const now = sized && w.lap ? circleMatch(across) : -1;
  const say = move === 'stopped' ? 'Move a slider to drive'
    : straight ? 'Straight: it never comes around'
      : across < 0.5 ? 'Spinning in place' : 'Driving a circle';

  return (
    <figure className="sim driveSim circleSim" ref={wrap}>
      <div className="sim__stage">
        <svg viewBox={`0 0 ${W} ${CH}`} className="sim__svg" role="img"
             aria-label="The XRP seen from above on a grid floor, with three dashed circles to match. All three pass through the robot's starting spot. Two sliders set Arcade's Straight and Turn. The robot drives the circle that they make, and a line shows how far across it is.">
          <rect x="0" y="0" width={W} height={CH} fill="#fbfbf8" />
          <g className="shapeSim__grid">
            {lines(x0, W).map((x) => <line key={`x${x.toFixed(2)}`} x1={x} x2={x} y1="0" y2={CH} />)}
            {lines(CH / 2, CH).map((y) => <line key={`y${y.toFixed(2)}`} y1={y} y2={y} x1="0" x2={W} />)}
          </g>
          {CIRCLES.map((c, i) => (
            <g key={c.name} className={'circleSim__target' + (matched[i] ? ' is-matched' : '')}>
              <circle cx={X((side * c.across) / 2)} cy={Y(0)} r={(c.across / 2) * w.k} />
              {(i === 2 || w.k > 2.6) && <text x={X((side * c.across) / 2)} y={Y(c.across / 2) - 8} textAnchor="middle">{c.name}</text>}
            </g>
          ))}
          {w.trail.length > 1 && (
            <polyline points={w.trail.concat(w.lap ? [w.trail[0]] : [[w.r.x, w.r.y]]).map((p) => `${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ')} className={'circleSim__trail' + (now >= 0 ? ' is-match' : '')} />
          )}
          {sized && across > 0.5 && (
            <g className="circleSim__across">
              <line x1={X(0)} x2={X(side * across)} y1={Y(0)} y2={Y(0)} />
              <circle cx={X(0)} cy={Y(0)} r="4" />
              <circle cx={X(side * across)} cy={Y(0)} r="4" />
            </g>
          )}
          <g transform={`translate(${X(w.r.x).toFixed(2)} ${Y(w.r.y).toFixed(2)}) rotate(${deg.toFixed(2)})`}>
            <Robot k={w.k} left={left} right={right} />
          </g>
        </svg>
        <p className="driveSim__say">
          {say}
          {sized && <> · <strong className="circleSim__big">{cm(across)}</strong> across</>}
          {now >= 0 && <span className="circleSim__hit"> ✓ Matches {CIRCLES[now].name.toLowerCase()}</span>}
        </p>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">Your circles, biggest first</div>
          <table className="circleSim__tries">
            <thead><tr><th scope="col">Straight</th><th scope="col">Turn</th><th scope="col">Across</th></tr></thead>
            <tbody>
              {tries.length === 0 && <tr><td colSpan="3" className="is-empty">Drive all the way around to add one.</td></tr>}
              {[...tries].sort((p, q) => q.across - p.across).map((t) => (
                <tr key={`${t.a}/${t.b}`} className={t.a === a && t.b === b ? 'is-now' : ''}>
                  <td>{sign(t.a)}</td><td>{sign(t.b)}</td><td>{cm(t.across)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="sim__controls">
          <Slider label="Straight" ends={['−1 back', 'forward 1']} value={a} onChange={(v) => set(v, b)} />
          <Slider label="Turn" ends={['−1 right', 'left 1']} value={b} onChange={(v) => set(a, v)} />
          <div className="sim__buttons">
            <button type="button" className="sim__btn" onClick={() => set(0, 0)}>■ Stop</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={startOver}>Start over</button>
          </div>
        </div>
        <div className="driveSim__goals" aria-live="polite">
          <strong>Match all three:</strong>
          {CIRCLES.map((c, i) => (
            <span key={c.name} className={'driveSim__goal' + (matched[i] ? ' is-found' : '')}>{matched[i] ? '✓' : '○'} {c.name}, {cm(c.across)}</span>
          ))}
        </div>
      </div>
    </figure>
  );
}

