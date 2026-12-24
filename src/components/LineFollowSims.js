import React from 'react';
import {
  LS, SETPOINT, XRP_UNIT_CM, CIRCLE, TRACK_SIZE, TRACK_LENGTH,
  lineValue, clamp, newRobot, step, sensorPoints,
} from './lineFollowCore';

/**
 * Line-following animations for Lessons 2-5 and 2-6.
 *
 *   <LineReadingSim />             slide the robot across a line and watch
 *                                  both raw readings, now and over time
 *                                  (Lesson 2-1)
 *   <LineErrorSim sensors={1} />   slide the robot across a line: the left
 *                                  reading, the setpoint, the error and which
 *                                  way the program steers
 *   <LineErrorSim sensors={2} />   the same with left minus right
 *   <LineFollowSim sensors={1} />  the follower program on a taped circle,
 *                                  with a KP slider: too small drifts off,
 *                                  too big weaves
 *
 * Adapted from the XRP Nano course's animations (Brad's LearningTheNano
 * site), with the XRP drawn to scale and this course's code and signs. The
 * robot model is in lineFollowCore.js.
 */

const PURPLE = '#8b5cf6'; // left sensor
const CYAN = '#06b6d4'; // right sensor
const LEFT_COL = '#2563eb'; // steer left (positive turn)
const RIGHT_COL = '#f59e0b'; // steer right (negative turn)
const STRAIGHT_COL = '#10b981';

const fmt = (v, d = 2) => (v >= 0 ? '+' : '\u2212') + Math.abs(v).toFixed(d);
const steerColor = (turn) => (Math.abs(turn) < 0.02 ? STRAIGHT_COL : turn > 0 ? LEFT_COL : RIGHT_COL);

/* ---------- shared pieces ---------- */

export function useVisible(ref) {
  const [visible, setVisible] = React.useState(true);
  React.useEffect(() => {
    if (!ref.current || typeof IntersectionObserver === 'undefined') return undefined;
    const io = new IntersectionObserver(([e]) => setVisible(e.isIntersecting), {threshold: 0.05});
    io.observe(ref.current);
    return () => io.disconnect();
  }, [ref]);
  return visible;
}

// Calls fn(dtSeconds) every animation frame while `on` is true.
export function useFrame(on, fn) {
  const fnRef = React.useRef(fn);
  fnRef.current = fn;
  React.useEffect(() => {
    if (!on) return undefined;
    let id;
    let last = null;
    const tick = (t) => {
      const dt = last === null ? 0 : Math.min(0.05, (t - last) / 1000);
      last = t;
      fnRef.current(dt);
      id = requestAnimationFrame(tick);
    };
    id = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(id);
  }, [on]);
}

// A small line graph of recent values.
export function Sparkline({series, min, max, threshold, colors, width = 220, height = 70}) {
  const n = 120;
  const toY = (v) => height - 4 - ((clamp(v, min, max) - min) / (max - min)) * (height - 8);
  return (
    <svg className="sim__spark" viewBox={`0 0 ${width} ${height}`} aria-hidden="true">
      <rect x="0" y="0" width={width} height={height} rx="6" className="sim__sparkBg" />
      {threshold !== undefined && (
        <line x1="0" x2={width} y1={toY(threshold)} y2={toY(threshold)} className="sim__sparkThreshold" />
      )}
      {series.map((s, k) => {
        const pts = s.slice(-n).map((v, i, arr) => `${(width * (i + n - arr.length)) / (n - 1)},${toY(v)}`);
        return pts.length > 1 ? (
          <polyline key={k} points={pts.join(' ')} fill="none" stroke={colors[k]} strokeWidth="2" />
        ) : null;
      })}
    </svg>
  );
}

// The XRP from above, front UP, centered on the middle of the axle (the pen
// hole), in the drawing's own units (60 units = 8.75 cm). The same drawing as
// the course's turning figures. showSensors=false leaves the line sensors
// off, so a caller can draw them on top in its own colors.
export function XrpTop({showSensors = true}) {
  return (
    <g strokeLinejoin="round">
      <rect x="-59" y="-80" width="8" height="40" fill="#C3C8CD" stroke="#5F666D" strokeWidth="1.3" />
      <rect x="51" y="-80" width="8" height="40" fill="#C3C8CD" stroke="#5F666D" strokeWidth="1.3" />
      <rect x="-59" y="-46" width="118" height="75" rx="8" fill="#D3D7DB" fillOpacity="0.92" stroke="#5F666D" strokeWidth="1.5" />
      <rect x="-50" y="-38" width="100" height="58" rx="4" fill="#E9ECEF" fillOpacity="0.85" stroke="#9AA1A8" strokeWidth="0.8" />
      <circle cx="-49" cy="-79" r="10" fill="#C3C8CD" stroke="#5F666D" strokeWidth="1.3" />
      <circle cx="49" cy="-79" r="10" fill="#C3C8CD" stroke="#5F666D" strokeWidth="1.3" />
      <circle cx="-49" cy="-79" r="4.5" fill="#F1EBDD" stroke="#8A7E62" strokeWidth="0.8" />
      <circle cx="49" cy="-79" r="4.5" fill="#F1EBDD" stroke="#8A7E62" strokeWidth="0.8" />
      <rect x="-56" y="-21" width="11" height="42" rx="3.5" fill="#2B2B2B" />
      <rect x="45" y="-21" width="11" height="42" rx="3.5" fill="#2B2B2B" />
      <line x1="-50.5" y1="-17" x2="-50.5" y2="17" stroke="#6C757D" strokeWidth="1" />
      <line x1="50.5" y1="-17" x2="50.5" y2="17" stroke="#6C757D" strokeWidth="1" />
      <rect x="-40" y="-30" width="6" height="12" rx="2" fill="#F05A28" />
      <rect x="34" y="-30" width="6" height="12" rx="2" fill="#F05A28" />
      <rect x="-24" y="-42" width="48" height="37" rx="2" fill="#D1182C" />
      <rect x="-6" y="-41" width="12" height="35" rx="1" fill="#2B2B2B" />
      <rect x="-26" y="22" width="15" height="13" rx="1.5" fill="#2B2B2B" />
      <rect x="-34" y="24" width="8" height="26" rx="2" fill="#AEB4BA" stroke="#5F666D" strokeWidth="1" />
      <rect x="-16" y="-58" width="32" height="13" rx="2" fill="#AEB4BA" stroke="#5F666D" strokeWidth="1" />
      <rect x="-18" y="-65" width="36" height="8" rx="1.5" fill="#B5172A" />
      <circle cx="-8" cy="-68" r="5.5" fill="#E4E7EA" stroke="#868E96" strokeWidth="1" />
      <circle cx="8" cy="-68" r="5.5" fill="#E4E7EA" stroke="#868E96" strokeWidth="1" />
      {showSensors && (
        <g>
          <circle cx="-6.5" cy="-60" r="4" fill="#FFD43B" stroke="#142D50" strokeWidth="1.4" />
          <circle cx="6.5" cy="-60" r="4" fill="#FFD43B" stroke="#142D50" strokeWidth="1.4" />
        </g>
      )}
      <circle cx="0" cy="0" r="5" fill="#FFFFFF" stroke="#142D50" strokeWidth="1.8" />
      <circle cx="0" cy="0" r="1.8" fill="#142D50" />
    </g>
  );
}

// A curved arrow from (x, y) pointing up, bending left (turn > 0) or right.
function SteerArrow({x, y, turn, max, len = 46}) {
  const f = clamp(Math.abs(turn) / max, 0, 1);
  const dir = turn > 0 ? -1 : 1; // screen: left is smaller x
  const col = steerColor(turn);
  const ex = x + dir * f * 1.5 * len;
  const ey = y - len + f * 0.4 * len;
  const cx = x;
  const cy = y - len;
  const ang = Math.atan2(ey - cy, ex - cx) || -Math.PI / 2;
  const hx = (a) => ex + 12 * Math.cos(ang + a);
  const hy = (a) => ey + 12 * Math.sin(ang + a);
  if (f < 0.03) {
    return (
      <g stroke={col} strokeWidth="7" strokeLinecap="round" fill={col}>
        <line x1={x} y1={y} x2={x} y2={y - len + 6} />
        <path d={`M ${x - 11} ${y - len + 10} L ${x} ${y - len - 6} L ${x + 11} ${y - len + 10} Z`} strokeWidth="2" />
      </g>
    );
  }
  return (
    <g>
      <path d={`M ${x} ${y} Q ${cx} ${cy} ${ex} ${ey}`} fill="none" stroke={col} strokeWidth="7" strokeLinecap="round" />
      <path d={`M ${ex + 6 * Math.cos(ang)} ${ey + 6 * Math.sin(ang)} L ${hx(2.5)} ${hy(2.5)} L ${hx(-2.5)} ${hy(-2.5)} Z`} fill={col} />
    </g>
  );
}

// A small bar from 0 to 1, with the setpoint marked if there is one.
function ReadingBar({value, color, setpoint}) {
  return (
    <svg viewBox="0 0 120 14" className="lfSim__bar" aria-hidden="true">
      <rect x="0" y="2" width="120" height="10" rx="5" fill="#111820" />
      <rect x="0" y="2" width={120 * clamp(value, 0, 1)} height="10" rx="5" fill={color} />
      {setpoint !== undefined && <line x1={120 * setpoint} x2={120 * setpoint} y1="0" y2="14" stroke="#fbbf24" strokeWidth="2" />}
    </svg>
  );
}

/* ---------- Slide the robot across the line ---------- */

const ZOOM = 24; // px per cm
const W = 680;
const H = 320;

export function LineErrorSim({sensors = 1, ask = false}) {
  const two = sensors === 2;
  // ask: hide which way to steer until the student chooses to see it
  const [steer, setSteer] = React.useState(!ask);
  const svg = React.useRef(null);
  const drag = React.useRef(null);
  const tapeX = 340;
  const half = LS.tapeCm / 2;
  const gapPx = (LS.gapCm / 2) * ZOOM;
  const scale = ZOOM * XRP_UNIT_CM;
  // where the robot's middle sits for each preset
  const presets = two
    ? [
      {label: 'Line under left', x: tapeX + gapPx},
      {label: 'Line in the middle', x: tapeX},
      {label: 'Line under right', x: tapeX - gapPx},
    ]
    : [
      {label: 'On white', x: tapeX - half * ZOOM - 1.4 * ZOOM + gapPx},
      {label: 'On the edge', x: tapeX - half * ZOOM + gapPx},
      {label: 'On the line', x: tapeX + gapPx},
    ];
  const [x, setX] = React.useState(two ? tapeX + 1.0 * ZOOM : presets[1].x - 0.12 * ZOOM);

  // Only the front of the robot shows; the axle is below the picture.
  const sy = 205;
  const axleY = sy + LS.aheadOfAxle * ZOOM;
  const lx = x - gapPx;
  const rx = x + gapPx;
  const left = lineValue((lx - tapeX) / ZOOM, half);
  const right = lineValue((rx - tapeX) / ZOOM, half);
  // This course's code: one sensor  error = SETPOINT - left, arcade(-correction)
  //                     two sensors error = left - right,    arcade(correction)
  const error = two ? left - right : SETPOINT - left;
  const turn = two ? error : -error;
  const maxErr = two ? LS.black - LS.white : (LS.black - LS.white) / 2;
  const col = steerColor(turn);
  const word = Math.abs(turn) < 0.02 ? 'Drive straight' : turn > 0 ? 'Steer left' : 'Steer right';

  const toX = (clientX) => {
    const r = svg.current.getBoundingClientRect();
    return clamp(((clientX - r.left) / r.width) * W, tapeX - 190, tapeX + 190);
  };

  return (
    <figure className="sim lfSim">
      <div className="sim__stage">
        <svg ref={svg} viewBox={`0 0 ${W} ${H}`} className="sim__svg" role="img"
             aria-label={two
               ? 'A close-up from above of the XRP over a strip of black tape, with its left and right line sensors marked. Slide the robot sideways. When the line is under the left sensor, left minus right is positive and an arrow bends left. With the line in the middle, both read the same, the error is zero and the arrow points straight. With the line under the right sensor, the error is negative and the arrow bends right.'
               : 'A close-up from above of the XRP over a strip of black tape, with its left line sensor marked. Slide the robot sideways. On white the reading is small, the error is positive and an arrow bends right, toward the line. On the edge of the tape the reading is halfway, the error is zero and the arrow points straight. On the tape the reading is big, the error is negative and the arrow bends left, back off the line.'}
             onPointerMove={(e) => { if (drag.current !== null) setX(toX(e.clientX) - drag.current); }}
             onPointerUp={() => { drag.current = null; }}
             onPointerLeave={() => { drag.current = null; }}>
          <rect x="0" y="0" width={W} height={H} fill="#fbfbf8" />
          <rect x={tapeX - half * ZOOM} y="0" width={LS.tapeCm * ZOOM} height={H} fill="#151515" />
          {!two && (
            <g>
              <line x1={tapeX - half * ZOOM} x2={tapeX - half * ZOOM} y1="0" y2={H} stroke="#fbbf24" strokeWidth="3" strokeDasharray="8 6" />
              <text x={tapeX - half * ZOOM - 8} y="22" className="sim__small" textAnchor="end">the edge</text>
            </g>
          )}
          <g transform={`translate(${x} ${axleY}) scale(${scale})`} style={{cursor: 'grab'}}
             onPointerDown={(e) => { drag.current = toX(e.clientX) - x; e.currentTarget.ownerSVGElement.setPointerCapture?.(e.pointerId); }}>
            <g opacity="0.55"><XrpTop showSensors={false} /></g>
          </g>
          {/* sensors, drawn on top so they show over the tape */}
          <circle cx={lx} cy={sy} r="9" fill={PURPLE} stroke="#fff" strokeWidth="3" />
          <circle cx={rx} cy={sy} r="9" fill={CYAN} stroke="#fff" strokeWidth="3" opacity={two ? 1 : 0.35} />
          <g className="lfSim__tag">
            <rect x={lx - 64} y={sy - 13} width="46" height="26" rx="6" fill={PURPLE} />
            <text x={lx - 41} y={sy + 5} textAnchor="middle">{left.toFixed(2)}</text>
          </g>
          {two && (
            <g className="lfSim__tag">
              <rect x={rx + 18} y={sy - 13} width="46" height="26" rx="6" fill={CYAN} />
              <text x={rx + 41} y={sy + 5} textAnchor="middle">{right.toFixed(2)}</text>
            </g>
          )}
          {steer && <SteerArrow x={x} y={sy - 20} turn={turn} max={maxErr} len={85} />}
          <text x={x} y={H - 14} className="sim__small" textAnchor="middle" style={{pointerEvents: 'none', paintOrder: 'stroke', stroke: '#fff', strokeWidth: 4}}>drag the robot</text>
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">{two ? 'Left minus right' : 'Setpoint minus left'}</div>
          <div className="lfSim__rows">
            {!two && (
              <>
                <span className="sim__dashKey" style={{color: '#fbbf24'}}>Setpoint</span>
                <span />
                <span className="lfSim__num">{SETPOINT.toFixed(2)}</span>
              </>
            )}
            <span className="sim__dashKey" style={{color: PURPLE}}>Left</span>
            <ReadingBar value={left} color={PURPLE} setpoint={two ? undefined : SETPOINT} />
            <span className="lfSim__num">{left.toFixed(2)}</span>
            {two && (
              <>
                <span className="sim__dashKey" style={{color: CYAN}}>Right</span>
                <ReadingBar value={right} color={CYAN} />
                <span className="lfSim__num">{right.toFixed(2)}</span>
              </>
            )}
          </div>
          <div className="lfSim__eq">
            error = {two ? `${left.toFixed(2)} \u2212 ${right.toFixed(2)}` : `${SETPOINT.toFixed(2)} \u2212 ${left.toFixed(2)}`}
          </div>
          <div className="lfSim__error" style={{color: col}}>{fmt(error)}</div>
          <div className="lfSim__word" style={{color: steer ? col : undefined}}>{steer ? word : 'Which way should it steer?'}</div>
        </div>
        <div className="sim__controls">
          <label className="sim__slider">
            Slide the robot
            <input type="range" min={tapeX - 190} max={tapeX + 190} value={Math.round(x)}
                   onChange={(e) => setX(Number(e.target.value))} />
          </label>
          <div className="sim__buttons">
            {presets.map((p) => (
              <button key={p.label} type="button" className="sim__btn sim__btn--quiet" onClick={() => setX(p.x)}>{p.label}</button>
            ))}
            {ask && <button type="button" className="sim__btn" aria-pressed={steer} onClick={() => setSteer(!steer)}>{steer ? 'Hide the steering' : 'Show the steering'}</button>}
          </div>
          {steer && (
          <div className="lfSim__key">
            {two ? (
              <>
                <span style={{color: LEFT_COL}}>■ plus: steer left</span>
                <span style={{color: STRAIGHT_COL}}>■ zero: straight</span>
                <span style={{color: RIGHT_COL}}>■ minus: steer right</span>
              </>
            ) : (
              <>
                <span style={{color: RIGHT_COL}}>■ plus: steer right</span>
                <span style={{color: STRAIGHT_COL}}>■ zero: straight</span>
                <span style={{color: LEFT_COL}}>■ minus: steer left</span>
              </>
            )}
          </div>
          )}
        </div>
      </div>
    </figure>
  );
}

/* ---------- Lesson 2-1: the two raw readings ---------- */

export function LineReadingSim() {
  const svg = React.useRef(null);
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const drag = React.useRef(null);
  const tapeX = 340;
  const half = LS.tapeCm / 2;
  const gapPx = (LS.gapCm / 2) * ZOOM;
  const scale = ZOOM * XRP_UNIT_CM;
  const presets = [
    {label: 'Both on white', x: tapeX - 5 * ZOOM},
    {label: 'Left on the tape', x: tapeX + gapPx},
    {label: 'Tape in the middle', x: tapeX},
    {label: 'Right on the tape', x: tapeX - gapPx},
  ];
  const [x, setX] = React.useState(presets[0].x);
  const [hist, setHist] = React.useState({l: [], r: []});
  const acc = React.useRef(0);

  const sy = 205;
  const axleY = sy + LS.aheadOfAxle * ZOOM;
  const lx = x - gapPx;
  const rx = x + gapPx;
  const left = lineValue((lx - tapeX) / ZOOM, half);
  const right = lineValue((rx - tapeX) / ZOOM, half);

  // Record both readings a few times a second, like a print loop would.
  const now = React.useRef({left, right});
  now.current = {left, right};
  useFrame(visible, (dt) => {
    acc.current += dt;
    if (acc.current < 0.05) return;
    acc.current = 0;
    const {left: l, right: r} = now.current;
    setHist((h) => ({l: [...h.l.slice(-119), l], r: [...h.r.slice(-119), r]}));
  });

  const toX = (clientX) => {
    const r = svg.current.getBoundingClientRect();
    return clamp(((clientX - r.left) / r.width) * W, tapeX - 190, tapeX + 190);
  };

  return (
    <figure className="sim lfSim" ref={wrap}>
      <div className="sim__stage">
        <svg ref={svg} viewBox={`0 0 ${W} ${H}`} className="sim__svg" role="img"
             aria-label="A close-up from above of the front of the XRP over a strip of black tape, with its two line sensors marked. Slide the robot sideways. Over white, both sensors read about 0.2. When the tape is under one sensor, that sensor reads about 0.8 and the other stays low. A graph beside the picture draws both readings over time."
             onPointerMove={(e) => { if (drag.current !== null) setX(toX(e.clientX) - drag.current); }}
             onPointerUp={() => { drag.current = null; }}
             onPointerLeave={() => { drag.current = null; }}>
          <rect x="0" y="0" width={W} height={H} fill="#fbfbf8" />
          <rect x={tapeX - half * ZOOM} y="0" width={LS.tapeCm * ZOOM} height={H} fill="#151515" />
          <g transform={`translate(${x} ${axleY}) scale(${scale})`} style={{cursor: 'grab'}}
             onPointerDown={(e) => { drag.current = toX(e.clientX) - x; e.currentTarget.ownerSVGElement.setPointerCapture?.(e.pointerId); }}>
            <g opacity="0.55"><XrpTop showSensors={false} /></g>
          </g>
          <circle cx={lx} cy={sy} r="9" fill={PURPLE} stroke="#fff" strokeWidth="3" />
          <circle cx={rx} cy={sy} r="9" fill={CYAN} stroke="#fff" strokeWidth="3" />
          <g className="lfSim__tag">
            <rect x={lx - 64} y={sy - 13} width="46" height="26" rx="6" fill={PURPLE} />
            <text x={lx - 41} y={sy + 5} textAnchor="middle">{left.toFixed(2)}</text>
          </g>
          <g className="lfSim__tag">
            <rect x={rx + 18} y={sy - 13} width="46" height="26" rx="6" fill={CYAN} />
            <text x={rx + 41} y={sy + 5} textAnchor="middle">{right.toFixed(2)}</text>
          </g>
          <text x={lx - 41} y={sy - 24} className="sim__small" textAnchor="middle">left</text>
          <text x={rx + 41} y={sy - 24} className="sim__small" textAnchor="middle">right</text>
          <text x={x} y={H - 14} className="sim__small" textAnchor="middle" style={{pointerEvents: 'none', paintOrder: 'stroke', stroke: '#fff', strokeWidth: 4}}>drag the robot</text>
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">The two readings</div>
          <div className="lfSim__rows">
            <span className="sim__dashKey" style={{color: PURPLE}}>Left</span>
            <ReadingBar value={left} color={PURPLE} />
            <span className="lfSim__num">{left.toFixed(2)}</span>
            <span className="sim__dashKey" style={{color: CYAN}}>Right</span>
            <ReadingBar value={right} color={CYAN} />
            <span className="lfSim__num">{right.toFixed(2)}</span>
          </div>
          <Sparkline series={[hist.l, hist.r]} min={0} max={1} colors={[PURPLE, CYAN]} />
          <div className="sim__stat">Graph: the last few seconds, 0 at the bottom, 1 at the top</div>
        </div>
        <div className="sim__controls">
          <label className="sim__slider">
            Slide the robot
            <input type="range" min={tapeX - 190} max={tapeX + 190} value={Math.round(x)}
                   onChange={(e) => setX(Number(e.target.value))} />
          </label>
          <div className="sim__buttons">
            {presets.map((p) => (
              <button key={p.label} type="button" className="sim__btn sim__btn--quiet" onClick={() => setX(p.x)}>{p.label}</button>
            ))}
          </div>
        </div>
      </div>
    </figure>
  );
}

/* ---------- The follower on a taped circle ---------- */

const TH = 340;
const K = 3.9; // px per cm
const P = (x, y) => [W / 2 + (x - TRACK_SIZE.w / 2) * K, TH / 2 + (y - TRACK_SIZE.h / 2) * K];

// KP slider: 0..100 maps to 0.05..about 3, evenly by ratio.
const toGain = (s) => 0.05 * 10 ** ((s / 100) * 1.8);
const toSlider = (g) => Math.round((Math.log10(g / 0.05) / 1.8) * 100);
const gainText = (g) => (g < 1 ? g.toFixed(2) : g.toFixed(1));

export function LineFollowSim({sensors = 1, gains, startGain, startStraight = 0.3}) {
  const two = sensors === 2;
  const mode = two ? 'two' : 'one';
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const presets = gains || (two ? [0.1, 0.25, 0.5] : [0.2, 0.5, 1.0]);
  const [kp, setKp] = React.useState(startGain || presets[1]);
  const [straight, setStraight] = React.useState(startStraight);
  const [running, setRunning] = React.useState(false);
  const [fast, setFast] = React.useState(false);
  const world = React.useRef(null);
  const [, force] = React.useReducer((n) => n + 1, 0);

  const fresh = () => {
    const w = newRobot();
    w.trail = [];
    w.hist = [];
    w.acc = 0;
    w.flips = [];
    w.lastSign = 0;
    return w;
  };
  if (!world.current) world.current = fresh();

  const reset = () => { world.current = fresh(); setRunning(false); force(); };
  // A new KP or speed starts the robot over, so each run shows one setting
  // from start to finish. It keeps running if it was.
  const restart = () => { world.current = fresh(); force(); };
  const changeKp = (g) => { setKp(g); restart(); };
  const changeStraight = (v) => { setStraight(v); restart(); };

  useFrame(visible && running, (dt) => {
    const w = world.current;
    const sub = Math.max(1, Math.ceil(dt * 240));
    const n = sub * (fast ? 4 : 1);
    const h = dt / sub;
    for (let k = 0; k < n && !w.lost; k++) {
      step(w, h, {mode, kp, straight});
      const sp = sensorPoints(w);
      const nx = (sp.left.x + sp.right.x) / 2;
      const ny = (sp.left.y + sp.right.y) / 2;
      const last = w.trail[w.trail.length - 1];
      if (!last || Math.hypot(nx - last[0], ny - last[1]) > 0.5) {
        w.trail.push([nx, ny]);
        if (w.trail.length > 1400) w.trail.shift();
      }
      const sg = Math.abs(w.error) > 0.05 ? Math.sign(w.error) : 0;
      if (sg && sg !== w.lastSign) {
        if (w.lastSign) w.flips.push(w.t);
        w.lastSign = sg;
      }
      w.acc += h;
      if (w.acc >= 0.05) {
        w.acc = 0;
        w.hist.push(w.error);
        if (w.hist.length > 200) w.hist.shift();
      }
    }
    while (w.flips.length && w.flips[0] < w.t - 3) w.flips.shift();
    if (w.lost) setRunning(false);
    force();
  });

  const w = world.current;
  const deg = 90 - (w.h * 180) / Math.PI;
  const [px, py] = P(w.x, w.y);
  const sp = sensorPoints(w);
  const [lpx, lpy] = P(sp.left.x, sp.left.y);
  const [rpx, rpy] = P(sp.right.x, sp.right.y);
  const maxErr = two ? 0.6 : 0.3;
  const laps = w.dist / TRACK_LENGTH;
  const weaving = w.flips.length >= 5;
  let verdict = null;
  if (w.lost) verdict = {ok: false, text: 'Lost the line.'};
  else if (w.t > 3 && weaving) verdict = {ok: false, text: 'Following, but weaving side to side.'};
  else if (w.t > 3) verdict = {ok: true, text: 'Following smoothly.'};
  const [ccx, ccy] = P(CIRCLE.cx, CIRCLE.cy);

  return (
    <figure className="sim lfSim" ref={wrap}>
      <div className="sim__stage">
        <svg viewBox={`0 0 ${W} ${TH}`} className="sim__svg" role="img"
             aria-label={`A circle of black tape seen from above. The XRP drives around it clockwise with ${two ? 'the line running between its two sensors' : 'its left sensor on the outside edge of the tape'}, running the lesson's program. Pick a KP and run: with too small a KP the robot can't turn enough and drifts off the outside of the circle; with a middle KP it follows smoothly; with a big KP it weaves from side to side. A blue trail shows where the sensors went.`}>
          <rect x="0" y="0" width={W} height={TH} className="sim__bg" />
          <rect x={W / 2 - 200} y="6" width="400" height={TH - 12} rx="12" fill="#fbfbf8" stroke="#d6d8db" />
          <circle cx={ccx} cy={ccy} r={CIRCLE.r * K} fill="none" stroke="#151515" strokeWidth={LS.tapeCm * K} />
          {w.trail.length > 1 && (
            <polyline points={w.trail.map((p) => P(p[0], p[1]).map((v) => v.toFixed(1)).join(',')).join(' ')}
                      fill="none" stroke="#2563eb" strokeWidth="2" opacity="0.75" strokeLinejoin="round" />
          )}
          <g transform={`translate(${px} ${py}) rotate(${deg}) scale(${K * XRP_UNIT_CM})`}>
            <XrpTop showSensors={false} />
          </g>
          <circle cx={lpx} cy={lpy} r="3.5" fill={PURPLE} stroke="#fff" strokeWidth="1.2" />
          {two && <circle cx={rpx} cy={rpy} r="3.5" fill={CYAN} stroke="#fff" strokeWidth="1.2" />}
          {!running && w.t === 0 && (
            <text x={ccx} y={ccy + 6} className="sim__label" textAnchor="middle">Pick a KP, then press Run</text>
          )}
          {w.lost && (
            <text x={ccx} y={ccy + 6} className="sim__label" textAnchor="middle" fill="#d1182c">Lost the line. Press Reset.</text>
          )}
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">The program's numbers</div>
          <div className="lfSim__rows">
            <span className="sim__dashKey" style={{color: PURPLE}}>Left</span>
            <ReadingBar value={w.reading.left} color={PURPLE} setpoint={two ? undefined : SETPOINT} />
            <span className="lfSim__num">{w.reading.left.toFixed(2)}</span>
            {two && (
              <>
                <span className="sim__dashKey" style={{color: CYAN}}>Right</span>
                <ReadingBar value={w.reading.right} color={CYAN} />
                <span className="lfSim__num">{w.reading.right.toFixed(2)}</span>
              </>
            )}
            <span className="sim__dashKey">Error</span>
            <span />
            <span className="lfSim__num">{fmt(w.error)}</span>
            <span className="sim__dashKey">Turn</span>
            <span />
            <span className="lfSim__num" style={{color: Math.abs(w.turn) < 0.02 ? STRAIGHT_COL : w.turn > 0 ? '#93b4ff' : RIGHT_COL}}>{fmt(w.turn)}</span>
          </div>
          <Sparkline series={[w.hist]} min={-maxErr} max={maxErr} threshold={0} colors={['#e8edf2']} />
          <div className="sim__stat">Error over time · laps: <strong>{laps.toFixed(1)}</strong></div>
          {verdict && <div className={'shapeSim__verdict' + (verdict.ok ? ' is-ok' : '')}>{verdict.text}</div>}
        </div>
        <div className="sim__controls">
          <pre className="lfSim__code">{
            `KP = ${gainText(kp)}\nBASE_EFFORT = ${straight.toFixed(2)}\n\nwhile True:\n` +
            (two ? '    error = get_left() - get_right()\n' : '    error = SETPOINT - get_left()\n') +
            '    correction = error * KP\n' +
            (two ? '    drivetrain.arcade(BASE_EFFORT, correction)' : '    drivetrain.arcade(BASE_EFFORT, -correction)')
          }</pre>
          <label className="sim__slider">
            KP: {gainText(kp)}
            <input type="range" min="0" max="100" value={toSlider(kp)} onChange={(e) => changeKp(toGain(Number(e.target.value)))} />
          </label>
          <div className="sim__buttons">
            {presets.map((g) => (
              <button key={g} type="button" className={'sim__btn sim__btn--quiet' + (Math.abs(g - kp) < 1e-6 ? ' is-active' : '')}
                      onClick={() => changeKp(g)}>KP {gainText(g)}</button>
            ))}
          </div>
          <label className="sim__slider">
            BASE_EFFORT: {straight.toFixed(2)}
            <input type="range" min="0.2" max="0.6" step="0.05" value={straight} onChange={(e) => changeStraight(Number(e.target.value))} />
          </label>
          <div className="sim__buttons">
            <button type="button" className={'sim__btn' + (running ? ' is-active' : '')} disabled={w.lost}
                    onClick={() => setRunning((r) => !r)}>{running ? '❚❚ Pause' : '▶ Run'}</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={() => reset()}>Reset</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={() => setFast((f) => !f)}>
              {fast ? 'Normal speed' : 'Fast forward ×4'}
            </button>
          </div>
        </div>
      </div>
    </figure>
  );
}

export default LineFollowSim;
