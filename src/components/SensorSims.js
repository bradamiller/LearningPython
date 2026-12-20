import React from 'react';
import {LS, CIRCLE, XRP_UNIT_CM, clamp, readSensors} from './lineFollowCore';
import {useVisible, useFrame, Sparkline, XrpTop} from './LineFollowSims';

/**
 * Sensor animations, adapted from the XRP Nano course (Brad's
 * LearningTheNano site) for the XRP and this course's code.
 *
 *   <RandomBounceSim />   the 2-4 bounce program inside a taped circle:
 *                         turn(180) or one of three randint() ranges,
 *                         with how much of the floor each one covers
 *                         (Lesson 2-4)
 *   <RangefinderSim />    drag a box in front of the robot and watch
 *                         ahead_cm, the OBSTACLE_CM check and what the
 *                         program prints (Lesson 5-5)
 *
 * Numbers are estimates chosen to look like a real XRP; a real robot's
 * will differ a little.
 */

const rad = (d) => (d * Math.PI) / 180;
const randint = (a, b) => a + Math.floor(Math.random() * (b - a + 1));

/* ---------- Lesson 2-4: random bounces inside a taped circle ---------- */

const BW = 680;
const BH = 400;
const K = 5; // px per cm
const BP = (x, y) => [BW / 2 + (x - CIRCLE.cx) * K, BH / 2 + (y - CIRCLE.cy) * K];
const SPEED = 16; // cm per second at effort 0.3 (an estimate)
const TURN_RATE = 180; // degrees per second for drivetrain.turn()
const CELL = 3; // cm, for measuring how much floor has been covered
const SWEEP = 7; // cm, half the robot's width
const THRESHOLD = 0.5;

const MODES = [
  {key: '180', label: 'turn(180)', pick: () => 180},
  {key: '170', label: 'randint(170, 190)', pick: () => randint(170, 190)},
  {key: '90', label: 'randint(90, 270)', pick: () => randint(90, 270)},
  {key: '45', label: 'randint(45, 315)', pick: () => randint(45, 315)},
];

// The floor cells inside the tape, for the "floor covered" measure.
const INSIDE = (() => {
  const s = new Set();
  for (let i = 0; i * CELL < 2 * CIRCLE.cx; i++) {
    for (let j = 0; j * CELL < 2 * CIRCLE.cy; j++) {
      const x = (i + 0.5) * CELL;
      const y = (j + 0.5) * CELL;
      if (Math.hypot(x - CIRCLE.cx, y - CIRCLE.cy) < CIRCLE.r - 3) s.add(`${i},${j}`);
    }
  }
  return s;
})();

function newBounceWorld() {
  return {
    x: CIRCLE.cx, y: CIRCLE.cy, h: 0.4, phase: 'idle', turnLeft: 0,
    trail: [[CIRCLE.cx, CIRCLE.cy]], cells: new Set(), bounces: 0, log: [],
  };
}

function sweep(w) {
  const i0 = Math.floor((w.x - SWEEP) / CELL);
  const j0 = Math.floor((w.y - SWEEP) / CELL);
  for (let i = i0; i * CELL <= w.x + SWEEP; i++) {
    for (let j = j0; j * CELL <= w.y + SWEEP; j++) {
      const key = `${i},${j}`;
      if (INSIDE.has(key) && Math.hypot((i + 0.5) * CELL - w.x, (j + 0.5) * CELL - w.y) <= SWEEP) w.cells.add(key);
    }
  }
}

function bounceStep(w, dt, mode) {
  if (w.phase === 'turn') {
    const d = Math.min(w.turnLeft, TURN_RATE * dt);
    w.h += rad(d); // a positive turn is to the left
    w.turnLeft -= d;
    if (w.turnLeft <= 0) w.phase = 'drive';
    return;
  }
  if (w.phase !== 'drive') return;
  const r = readSensors(w);
  if (r.left > THRESHOLD || r.right > THRESHOLD) {
    const angle = mode.pick();
    w.bounces += 1;
    w.log = [...w.log.slice(-3), angle];
    w.turnLeft = angle;
    w.phase = 'turn';
    return;
  }
  w.x += SPEED * Math.cos(w.h) * dt;
  w.y -= SPEED * Math.sin(w.h) * dt;
  const [lx, ly] = w.trail[w.trail.length - 1];
  if (Math.hypot(w.x - lx, w.y - ly) > 1) {
    w.trail.push([w.x, w.y]);
    if (w.trail.length > 5000) w.trail.shift();
    sweep(w);
  }
  if (Math.hypot(w.x - CIRCLE.cx, w.y - CIRCLE.cy) > CIRCLE.r + 14) w.phase = 'out';
}

export function RandomBounceSim() {
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const world = React.useRef(newBounceWorld());
  const [modeKey, setModeKey] = React.useState(null);
  const [fast, setFast] = React.useState(false);
  const [, setTick] = React.useState(0);
  const mode = MODES.find((m) => m.key === modeKey);

  useFrame(visible && mode && world.current.phase !== 'out', (dt) => {
    let t = dt * (fast ? 4 : 1);
    while (t > 0) {
      const d = Math.min(0.02, t);
      bounceStep(world.current, d, mode);
      t -= d;
    }
    setTick((n) => n + 1);
  });

  const run = (key) => {
    world.current = newBounceWorld();
    world.current.phase = 'drive';
    setModeKey(key);
  };
  const reset = () => {
    world.current = newBounceWorld();
    setModeKey(null);
    setTick((n) => n + 1);
  };

  const w = world.current;
  const [px, py] = BP(w.x, w.y);
  const covered = Math.round((100 * w.cells.size) / INSIDE.size);
  const trail = w.trail.map(([x, y]) => BP(x, y).map((v) => v.toFixed(1)).join(',')).join(' ');
  const scale = K * XRP_UNIT_CM;
  const active = w.phase === 'turn' ? 2 : w.phase === 'drive' ? 4 : -1;
  const lines = [
    ['Repeat forever:', 0],
    ['if either sensor is on the line:', 1],
    ['stop, pick an angle, print it, turn by it', 2],
    ['else:', 1],
    ['drive forward', 2],
  ];

  return (
    <figure className="sim lfSim" ref={wrap}>
      <div className="sim__stage">
        <svg viewBox={`0 0 ${BW} ${BH}`} className="sim__svg" role="img"
             aria-label="The XRP seen from above inside a circle of black tape. Pick a program: the robot drives until a line sensor reads the tape, stops, turns by the angle the program picks and drives on. A red trail shows where it has been. With turn(180) it goes back and forth along one line. With randint(90, 270) the trail fans out across the whole circle. With randint(45, 315) a small angle can leave it pointing out of the circle, and it drives away.">
          <rect x="0" y="0" width={BW} height={BH} fill="#fbfbf8" />
          <circle cx={BW / 2} cy={BH / 2} r={CIRCLE.r * K} fill="none" stroke="#151515" strokeWidth={LS.tapeCm * K} />
          <polyline points={trail} className="sim__trail" />
          <g transform={`translate(${px} ${py}) rotate(${90 - (w.h * 180) / Math.PI}) scale(${scale})`}>
            <XrpTop />
          </g>
          {w.phase === 'idle' && (
            <text x={BW / 2} y={BH - 16} className="sim__label" textAnchor="middle">Pick a program below to run it</text>
          )}
          {w.phase === 'out' && (
            <text x={BW / 2} y={BH - 16} className="sim__label" textAnchor="middle">After that turn it faced outward, so it drove out of the circle</text>
          )}
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">Floor covered</div>
          <div className="sim__dashValue">
            <span className="sim__dashNum">{covered}</span>
            <span className="sim__dashUnit">%</span>
          </div>
          <div className="sim__dashKey">Bounces: {w.bounces}</div>
          <pre className="lfSim__code sensorSim__shell">
            {w.log.length ? w.log.map((a) => `Turning ${a} degrees`).join('\n') : ' '}
          </pre>
        </div>
        <div className="sim__controls">
          <ol className="sim__steps sim__steps--plain">
            {lines.map(([text, indent], i) => (
              <li key={text} className={i === active ? 'is-on' : ''} style={{marginLeft: `${indent * 1.2}rem`}}>{text}</li>
            ))}
          </ol>
          <div className="sim__buttons">
            {MODES.map((m) => (
              <button key={m.key} type="button" className={`sim__btn sim__btn--quiet${m.key === modeKey ? ' is-active' : ''}`} onClick={() => run(m.key)}>{m.label}</button>
            ))}
          </div>
          <div className="sim__buttons">
            <button type="button" className={`sim__btn sim__btn--quiet${fast ? ' is-active' : ''}`} onClick={() => setFast((f) => !f)}>Fast forward ×4</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={reset}>Reset</button>
          </div>
        </div>
      </div>
    </figure>
  );
}

/* ---------- Lesson 5-5: the rangefinder ---------- */

const RF = {
  scale: 4.6, // px per cm
  sensorX: 158,
  floorY: 205,
  sensorY: 166,
  min: 3,
  max: 100,
  obstacleCm: 15,
};
const NO_ECHO = 65535;

export function RangefinderSim() {
  const wrap = React.useRef(null);
  const svg = React.useRef(null);
  const visible = useVisible(wrap);
  const [cm, setCm] = React.useState(50);
  const [present, setPresent] = React.useState(true);
  const [t, setT] = React.useState(0);
  const hist = React.useRef([]);
  const acc = React.useRef(0);
  const drag = React.useRef(false);

  const reading = present ? cm + 0.4 * Math.sin(t * 7.3) + 0.25 * Math.sin(t * 13.1) : NO_ECHO;
  const blocked = reading < RF.obstacleCm;

  useFrame(visible, (dt) => {
    setT((v) => v + dt);
    acc.current += dt;
    if (acc.current >= 0.05) {
      acc.current = 0;
      hist.current.push(present ? reading : 120);
      if (hist.current.length > 200) hist.current.shift();
    }
  });

  const boxX = RF.sensorX + cm * RF.scale;
  const thX = RF.sensorX + RF.obstacleCm * RF.scale;
  const toCm = (clientX) => {
    const r = svg.current.getBoundingClientRect();
    const x = ((clientX - r.left) / r.width) * 680;
    return clamp(Math.round((x - RF.sensorX) / RF.scale), RF.min, RF.max);
  };

  // Sound pulses, slowed way down: out to the box and back.
  const period = 1.2;
  const pulses = [];
  for (let k = 0; k < 2; k++) {
    const ph = ((t + k * period * 0.5) % period) / period;
    const span = present ? boxX - RF.sensorX - 4 : 540;
    const goOut = present ? ph < 0.5 : true;
    const f = present ? (goOut ? ph / 0.5 : 1 - (ph - 0.5) / 0.5) : ph;
    const x = RF.sensorX + 6 + f * span;
    if (x < 676) pulses.push({x, back: !goOut, op: present ? 0.9 : 1 - ph});
  }

  return (
    <figure className="sim lfSim" ref={wrap}>
      <div className="sim__stage">
        <svg ref={svg} viewBox="0 0 680 270" className="sim__svg" role="img"
             onPointerMove={(e) => { if (drag.current && present) setCm(toCm(e.clientX)); }}
             onPointerUp={() => { drag.current = false; }}
             onPointerLeave={() => { drag.current = false; }}
             aria-label="A side view of the XRP with a box in front of it. Sound pulses travel from the rangefinder to the box and back. Drag the box or use the slider: the reading follows the distance and wobbles a little. A dashed line marks OBSTACLE_CM, 15 cm; when the box is closer than that, the program prints OBSTACLE DETECTED. With the box taken away nothing echoes back and the reading is 65535.">
          <rect x="0" y="0" width="680" height="270" className="sim__bg" />
          <rect x="0" y={RF.floorY} width="680" height="65" className="sim__floor" />
          {Array.from({length: 11}, (_, i) => i * 10).map((c) => (
            <g key={c}>
              <line x1={RF.sensorX + c * RF.scale} x2={RF.sensorX + c * RF.scale} y1={RF.floorY + 6} y2={RF.floorY + (c % 50 === 0 ? 20 : 14)} className="sim__tick" />
              {c % 20 === 0 && <text x={RF.sensorX + c * RF.scale} y={RF.floorY + 34} className="sim__small" textAnchor="middle">{c} cm</text>}
            </g>
          ))}
          <line x1={thX} x2={thX} y1="70" y2={RF.floorY} className="sensorSim__threshold" />
          <text x={thX + 4} y="64" className="sim__small" style={{fill: '#b5172a'}}>OBSTACLE_CM = {RF.obstacleCm}</text>

          {/* the XRP, side view, facing right */}
          <g strokeLinejoin="round">
            <rect x="52" y="150" width="96" height="32" rx="7" fill="#D3D7DB" stroke="#5F666D" strokeWidth="2" />
            <rect x="76" y="137" width="44" height="13" rx="2" fill="#D1182C" />
            <circle cx="84" cy="187" r="18" fill="#2B2B2B" />
            <circle cx="84" cy="187" r="6" fill="#AEB4BA" />
            <circle cx="134" cy="197" r="8" fill="#2B2B2B" />
            <rect x="142" y="150" width="9" height="32" rx="2" fill="#B5172A" />
            <circle cx={RF.sensorX - 3} cy={RF.sensorY - 7} r="6" fill="#E4E7EA" stroke="#868E96" strokeWidth="1.5" />
            <circle cx={RF.sensorX - 3} cy={RF.sensorY + 7} r="6" fill="#E4E7EA" stroke="#868E96" strokeWidth="1.5" />
            <text x="100" y="126" className="sim__small" textAnchor="middle">rangefinder →</text>
          </g>

          {pulses.map((p, i) => (
            <path key={i} d={p.back
              ? `M ${p.x + 6} ${RF.sensorY - 16} Q ${p.x - 6} ${RF.sensorY} ${p.x + 6} ${RF.sensorY + 16}`
              : `M ${p.x - 6} ${RF.sensorY - 16} Q ${p.x + 6} ${RF.sensorY} ${p.x - 6} ${RF.sensorY + 16}`}
              className={p.back ? 'sim__echo' : 'sim__ping'} opacity={p.op} />
          ))}

          {present ? (
            <g style={{cursor: 'ew-resize'}} onPointerDown={(e) => { drag.current = true; e.currentTarget.ownerSVGElement.setPointerCapture?.(e.pointerId); }}>
              <rect x={boxX} y="110" width="46" height={RF.floorY - 110} rx="3" fill="#c8a06a" stroke="#8b6b3e" strokeWidth="2" />
              <path d={`M ${boxX} 140 h 46`} stroke="#8b6b3e" strokeWidth="2" />
              <text x={boxX + 23} y="100" className="sim__small" textAnchor="middle">drag me</text>
              <line x1={RF.sensorX} x2={boxX} y1="120" y2="120" className="sim__dim" />
            </g>
          ) : (
            <text x="460" y="150" className="sim__label" textAnchor="middle">No box: the sound never comes back</text>
          )}
        </svg>
      </div>
      <div className="sim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">ahead_cm</div>
          <div className="sim__dashValue">
            <span className="sim__dashNum">{present ? reading.toFixed(1) : NO_ECHO}</span>
          </div>
          <Sparkline series={[hist.current]} min={0} max={120} threshold={RF.obstacleCm} colors={['#10b981']} />
          <div className="sim__stat">ahead_cm &lt; OBSTACLE_CM is <b className={blocked ? 'sensorSim__true' : ''}>{blocked ? 'True' : 'False'}</b></div>
          <pre className="lfSim__code sensorSim__shell">{blocked ? 'OBSTACLE DETECTED' : 'Path is clear'}</pre>
        </div>
        <div className="sim__controls">
          <label className="sim__slider">
            Move the box
            <input type="range" min={RF.min} max={RF.max} value={cm} disabled={!present}
                   onChange={(e) => setCm(Number(e.target.value))} />
          </label>
          <div className="sim__buttons">
            <button type="button" className="sim__btn sim__btn--quiet" onClick={() => setCm(12)} disabled={!present}>Blocked: 12 cm</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={() => setCm(50)} disabled={!present}>Clear: 50 cm</button>
            <button type="button" className="sim__btn" onClick={() => setPresent((p) => !p)}>
              {present ? 'Take the box away' : 'Put the box back'}
            </button>
          </div>
          <p className="sim__note">
            {present
              ? 'Each ping goes out to the box and echoes back. Farther box, longer trip, bigger number. Watch the last digit: it never sits still.'
              : 'Nothing to bounce off, so no echo comes back. distance() gives up and returns 65535, which is not less than OBSTACLE_CM, so the path reads as clear.'}
          </p>
        </div>
      </div>
    </figure>
  );
}
