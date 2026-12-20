import React from 'react';
import {useVisible, useFrame, Sparkline} from './LineFollowSims';
import {WS, freshWall, runLine, verdict} from './wallStopCore';

/**
 * <WallStopSim />: proportional stopping at a wall, with the program beside
 * the robot. The line that is running is highlighted, and each line shows the
 * value it just worked out. Students change KP (slider or three presets):
 * too small stops short, about right slows down and stops, too big rocks back
 * and forth. Slow motion runs one line at a time so each line can be seen
 * moving the robot; One line steps by hand. Adapted from the XRP Nano
 * course's proportional-stop animation. The model is in wallStopCore.js.
 */

const K = 5; // px per cm
const WALL_X = 640;
const FLOOR_Y = 200;
const xOf = (cm) => WALL_X - cm * K; // screen x of a point cm from the wall
const GO = '#10b981';
const BACK = '#f59e0b';
const AMBER = '#d97706';
const SLOW_LINE = 0.35; // seconds of real time per line in slow motion

// KP slider: 0..100 maps to 0.003..0.5, evenly by ratio.
const toKp = (s) => 0.003 * 10 ** ((s / 100) * Math.log10(0.5 / 0.003));
const toSlider = (k) => Math.round((Math.log10(k / 0.003) / Math.log10(0.5 / 0.003)) * 100);
const kpText = (k) => (k < 0.01 ? k.toFixed(4) : k < 0.1 ? k.toFixed(3) : k.toFixed(2)).replace(/0+$/, '').replace(/\.$/, '');
const num = (v, d) => (v === null ? '' : v.toFixed(d));

// The XRP from the side, facing right, with the rangefinder's front at x = 0.
function XrpSide() {
  return (
    <g strokeLinejoin="round" transform="translate(-151 0)">
      <rect x="52" y="-50" width="96" height="32" rx="7" fill="#D3D7DB" stroke="#5F666D" strokeWidth="2" />
      <rect x="76" y="-63" width="44" height="13" rx="2" fill="#D1182C" />
      <circle cx="84" cy="-13" r="18" fill="#2B2B2B" />
      <circle cx="84" cy="-13" r="6" fill="#AEB4BA" />
      <circle cx="134" cy="-3" r="8" fill="#2B2B2B" />
      <rect x="142" y="-50" width="9" height="32" rx="2" fill="#B5172A" />
      <circle cx="155" cy="-41" r="6" fill="#E4E7EA" stroke="#868E96" strokeWidth="1.5" />
      <circle cx="155" cy="-27" r="6" fill="#E4E7EA" stroke="#868E96" strokeWidth="1.5" />
    </g>
  );
}

export function WallStopSim({presets = [0.01, 0.03, 0.2], startKp = 0.03}) {
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const [kp, setKp] = React.useState(startKp);
  const [running, setRunning] = React.useState(false);
  const [slow, setSlow] = React.useState(true);
  const world = React.useRef(null);
  const acc = React.useRef(0);
  const [, force] = React.useReducer((n) => n + 1, 0);
  if (!world.current) world.current = freshWall();

  const reset = () => { world.current = freshWall(); acc.current = 0; setRunning(false); force(); };
  // A new KP starts the robot over, so each run shows one KP from start to stop.
  const changeKp = (k) => { setKp(k); world.current = freshWall(); acc.current = 0; force(); };
  const oneLine = () => { setRunning(false); if (!world.current.done) runLine(world.current, kp); force(); };

  useFrame(visible && running, (dt) => {
    const w = world.current;
    const perLine = slow ? SLOW_LINE : WS.loop / 4;
    acc.current += dt;
    while (acc.current >= perLine && !w.done) {
      acc.current -= perLine;
      runLine(w, kp);
    }
    if (w.done) setRunning(false);
    force();
  });

  const w = world.current;
  const front = xOf(w.d);
  const sp = xOf(WS.setpoint);
  const motor = w.effort === null ? 0 : Math.max(-1, Math.min(1, w.effort));
  const moving = Math.abs(w.v) > 0.5;
  const arrow = Math.abs(w.v) / WS.top * 80;
  const v = verdict(w);
  const fastRun = running && !slow;
  const lineClass = (n) => (fastRun || w.line === n ? ' is-on' : '');

  const vals = [
    w.distance === null ? '' : `distance = ${num(w.distance, 1)}`,
    w.error === null ? '' : `error = ${num(w.error, 1)}`,
    w.effort === null ? '' : `effort = ${num(w.effort, 2)}`,
    w.effort === null ? '' : (Math.abs(w.effort) > 1 ? `capped at ${motor > 0 ? '1' : '-1'}` : Math.abs(motor) < WS.dead ? 'too small to move' : `motors at ${num(motor, 2)}`),
  ];

  return (
    <figure className="sim wallSim" ref={wrap}>
      <div className="sim__stage">
        <svg viewBox="0 0 680 250" className="sim__svg" role="img"
             aria-label="A side view of the XRP driving toward a wall on the right. A dashed line marks the setpoint, 20 centimeters from the wall. Beside the picture, the program's loop runs one line at a time: read the distance, work out the error, multiply by KP to get the effort, and set both motors to it. As the robot gets closer the error and the effort shrink and it slows down. A small KP stops short, a middle KP stops at the setpoint, and a big KP rushes past and rocks back and forth.">
          <rect x="0" y="0" width="680" height="250" className="sim__bg" />
          <rect x="0" y={FLOOR_Y} width="680" height="50" className="sim__floor" />
          <rect x={WALL_X} y="40" width="22" height={FLOOR_Y - 40} fill="#8a6f55" />
          <rect x={WALL_X} y="40" width="5" height={FLOOR_Y - 40} fill="#6d5642" />
          <text x={WALL_X + 11} y="32" textAnchor="middle" className="sim__small">wall</text>
          {[0, 20, 40, 60, 80, 100].map((c) => (
            <g key={c}>
              <line x1={xOf(c)} x2={xOf(c)} y1={FLOOR_Y + 4} y2={FLOOR_Y + 14} className="sim__tick" />
              <text x={xOf(c)} y={FLOOR_Y + 32} textAnchor="middle" className="sim__small">{c}</text>
            </g>
          ))}
          <text x="14" y={FLOOR_Y + 32} className="sim__small">cm from the wall</text>
          <line x1={sp} x2={sp} y1="56" y2={FLOOR_Y} stroke={AMBER} strokeWidth="3" strokeDasharray="8 6" />
          <text x={sp} y="50" textAnchor="middle" className="sim__small" style={{fill: AMBER, fontWeight: 700}}>SETPOINT = {WS.setpoint}</text>
          {/* error: from the robot's front to the setpoint */}
          {w.error !== null && Math.abs(front - sp) > 6 && (
            <g>
              <line x1={front} x2={sp} y1="110" y2="110" stroke="#2563eb" strokeWidth="3" />
              <line x1={front} x2={front} y1="103" y2="117" stroke="#2563eb" strokeWidth="2" />
              <line x1={sp} x2={sp} y1="103" y2="117" stroke="#2563eb" strokeWidth="2" />
              <text x={(front + sp) / 2} y="100" textAnchor="middle" className="sim__small" style={{fill: '#2563eb', fontWeight: 700}}>error</text>
            </g>
          )}
          <g transform={`translate(${front} ${FLOOR_Y})`}><XrpSide /></g>
          {moving && (
            <g fill={w.v > 0 ? GO : BACK} stroke={w.v > 0 ? GO : BACK}>
              {w.v > 0 ? (
                <g><line x1={front - 60} x2={front - 60 + arrow} y1="128" y2="128" strokeWidth="5" />
                  <path d={`M ${front - 52 + arrow} 128 l -10 -7 v 14 Z`} /></g>
              ) : (
                <g><line x1={front - 40} x2={front - 40 - arrow} y1="128" y2="128" strokeWidth="5" />
                  <path d={`M ${front - 48 - arrow} 128 l 10 -7 v 14 Z`} /></g>
              )}
            </g>
          )}
          {!running && w.passes === 0 && w.line === 0 && (
            <text x="300" y="30" className="sim__label" textAnchor="middle">Pick a KP, then press Run</text>
          )}
        </svg>
      </div>
      <div className="sim__panel wallSim__panel">
        <div className="sim__dash">
          <div className="sim__dashTitle">The program</div>
          <pre className="wallSim__code">
            <span className="wallSim__line wallSim__set">SETPOINT = {WS.setpoint}</span>
            <span className="wallSim__line wallSim__set">KP = {kpText(kp)}</span>
            <span className="wallSim__line">{' '}</span>
            <span className="wallSim__line">while True:</span>
            {[
              'distance = rangefinder.distance()',
              'error = distance - SETPOINT',
              'effort = KP * error',
              'drivetrain.set_effort(effort, effort)',
            ].map((code, i) => (
              <span key={i} className={'wallSim__line wallSim__body' + lineClass(i + 1)}>
                <span className="wallSim__src">{'    ' + code}</span>
                <span className="wallSim__val">{vals[i]}</span>
              </span>
            ))}
          </pre>
          <Sparkline series={[w.hist]} min={0} max={WS.start} threshold={WS.setpoint} colors={['#c4b5fd']} width={300} height={60} />
          <div className="sim__stat">Distance over time · dashed line: SETPOINT</div>
          {v && <div className={'shapeSim__verdict' + (v.ok ? ' is-ok' : '')}>{v.text}</div>}
        </div>
        <div className="sim__controls">
          <label className="sim__slider">
            KP = {kpText(kp)}
            <input type="range" min="0" max="100" value={toSlider(kp)} onChange={(e) => changeKp(toKp(Number(e.target.value)))} />
          </label>
          <div className="sim__buttons">
            {presets.map((k) => (
              <button key={k} type="button" className={'sim__btn sim__btn--quiet' + (Math.abs(k - kp) < 1e-9 ? ' is-active' : '')}
                      onClick={() => changeKp(k)}>KP = {kpText(k)}</button>
            ))}
          </div>
          <div className="sim__buttons">
            <button type="button" className={'sim__btn' + (running ? ' is-active' : '')} disabled={w.done}
                    onClick={() => setRunning((r) => !r)}>{running ? '❚❚ Pause' : '▶ Run'}</button>
            <button type="button" className="sim__btn sim__btn--quiet" disabled={w.done} onClick={oneLine}>One line</button>
            <button type="button" className="sim__btn sim__btn--quiet" onClick={reset}>Reset</button>
          </div>
          <div className="sim__buttons">
            <button type="button" className={'sim__btn sim__btn--quiet' + (slow ? ' is-active' : '')} onClick={() => setSlow(true)}>Slow motion</button>
            <button type="button" className={'sim__btn sim__btn--quiet' + (!slow ? ' is-active' : '')} onClick={() => setSlow(false)}>Real speed</button>
          </div>
          <p className="sim__note">
            {slow ? 'Slow motion: one line at a time.' : 'Real speed: the loop runs about 20 times a second, too fast to follow line by line.'}
          </p>
        </div>
      </div>
    </figure>
  );
}

export default WallStopSim;
