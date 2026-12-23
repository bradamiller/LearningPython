import React from 'react';
import {XrpTop, useVisible, useFrame} from './LineFollowSims';
import {XRP_UNIT_CM} from './lineFollowCore';
import {PROGRAMS, startOptions, wholeRun, freshRun, nextLine, advance, PACE} from './codeRunCore';

/**
 * <CodeRunSim program="loop" />: a short Python program running one line at a
 * time beside the robot it drives. The line that is running is highlighted, and
 * the variables and the shell show what Python has at that moment. Run plays it,
 * One line steps it, and the choices under the code change the program.
 *
 * The programs are in codeRunCore.js: loop, indent, counter, grow, nested
 * (Lesson 1-10). `caption` is the line under the figure.
 *
 * The drawing's viewBox is 360 wide, about a phone's width, and the code and
 * the drawing wrap under each other, so text is close to full size on a phone.
 */

const W = 360;
const H = 270;
const PAD = 13; // cm around the path: room for the robot

// Fit the whole path, so the drawing never moves while the robot does.
function layout(points) {
  const xs = points.map((p) => p[0]);
  const ys = points.map((p) => p[1]);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const k = Math.min(4.2, W / (x1 - x0 + 2 * PAD), H / (y1 - y0 + 2 * PAD));
  return {k, cx: (x0 + x1) / 2, cy: (y0 + y1) / 2};
}

function Choice({opt, value, onChange}) {
  if (opt.kind === 'slider') {
    return (
      <label className="sim__slider">
        <span>{opt.label}: <strong>{value}</strong></span>
        <input type="range" min={opt.min} max={opt.max} step="1" value={value} onChange={(e) => onChange(Number(e.target.value))} />
      </label>
    );
  }
  return (
    <div className="codeSim__choice" role="group" aria-label={opt.label}>
      <span className="codeSim__choiceLabel">{opt.label}:</span>
      {opt.choices.map((c, n) => (
        <button key={String(c)} type="button" aria-pressed={c === value}
                className={'sim__btn sim__btn--quiet codeSim__pick' + (c === value ? ' is-active' : '')}
                onClick={() => onChange(c)}>{opt.names ? opt.names[n] : c}</button>
      ))}
    </div>
  );
}

export function CodeRunSim({program = 'loop', caption}) {
  const wrap = React.useRef(null);
  const visible = useVisible(wrap);
  const P = PROGRAMS[program];
  const [opts, setOpts] = React.useState(() => startOptions(program));
  const [mode, setMode] = React.useState('idle'); // idle | run | one
  const [fast, setFast] = React.useState(false);
  const [, force] = React.useReducer((n) => n + 1, 0);
  const world = React.useRef(null);
  if (!world.current) world.current = freshRun(program, opts);
  const w = world.current;

  const restart = (o) => { world.current = freshRun(program, o); setMode('idle'); force(); };
  const change = (key, v) => { const o = {...opts, [key]: v}; setOpts(o); restart(o); };

  const run = () => {
    if (mode === 'run') { setMode('idle'); return; }
    if (w.done) world.current = freshRun(program, opts);
    world.current.halt = false;
    setMode('run');
  };
  const one = () => {
    if (w.done) world.current = freshRun(program, opts);
    const m = world.current;
    m.halt = false;
    if (!m.step) nextLine(m);
    setMode(m.step ? 'one' : 'idle');
    force();
  };

  useFrame(visible && mode !== 'idle', (dt) => {
    const m = world.current;
    // halt stops the clock at once; setMode only takes effect on the next render
    if (m.halt) return;
    const stop = () => { m.halt = true; setMode('idle'); };
    let left = dt * (fast && mode === 'run' ? PACE.fast : 1);
    while (left > 0) {
      const d = Math.min(left, 0.02);
      left -= d;
      if (!m.step && !nextLine(m)) { stop(); break; }
      if (advance(m, d) && mode === 'one') { stop(); break; }
    }
    force();
  });

  const lines = P.lines(opts);
  const {k, cx, cy} = React.useMemo(() => layout(wholeRun(program, opts).points), [program, opts]);
  const X = (x) => W / 2 + (x - cx) * k;
  const Y = (y) => H / 2 + (y - cy) * k;
  const grid = 10 * k;
  const marks = (mid, len) => {
    const n = Math.ceil(len / grid) + 1;
    return Array.from({length: 2 * n + 1}, (_, i) => mid + (i - n) * grid).filter((v) => v >= 0 && v <= len);
  };
  const vars = Object.entries(w.vars);

  return (
    <figure className="sim codeSim" ref={wrap}>
      <div className="codeSim__top">
        <div className="codeSim__left">
          <pre className="codeSim__code" aria-label="The program">
            {lines.map((l, n) => (
              <span key={n} className={'codeSim__line' + (w.line === n ? ' is-on' : '')}>{l + '\n'}</span>
            ))}
          </pre>
          <div className="codeSim__state">
            <div className="codeSim__vars">
              {vars.length === 0 && <span className="codeSim__none">no variables yet</span>}
              {vars.map(([name, v]) => (
                <span key={name} className="codeSim__var"><span>{name}</span><strong>{v}</strong></span>
              ))}
            </div>
            <div className="codeSim__note" aria-live="polite">{w.line >= 0 || w.done ? w.note : 'Press Run or One line'}</div>
          </div>
          {lines.some((l) => l.includes('print(')) && (
            <pre className="codeSim__shell" aria-label="The shell">{w.printed.length ? w.printed.join('\n') : ' '}</pre>
          )}
        </div>
        <div className="sim__stage codeSim__stage">
          <svg viewBox={`0 0 ${W} ${H}`} className="sim__svg" role="img"
               aria-label="The XRP seen from above on a grid floor, drawing a line as it drives. It moves only while a line of the program that drives it is running.">
            <rect x="0" y="0" width={W} height={H} className="shapeSim__floor" />
            <g className="shapeSim__grid">
              {marks(X(0), W).map((x) => <line key={`x${x.toFixed(1)}`} x1={x} x2={x} y1="0" y2={H} />)}
              {marks(Y(0), H).map((y) => <line key={`y${y.toFixed(1)}`} y1={y} y2={y} x1="0" x2={W} />)}
            </g>
            {w.trail.length > 1 && (
              <polyline className="shapeSim__path" points={w.trail.map((p) => `${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ')} />
            )}
            <circle cx={X(0)} cy={Y(0)} r="5" fill="#0b8f63" />
            <g transform={`translate(${X(w.x).toFixed(2)} ${Y(w.y).toFixed(2)}) rotate(${(-w.h).toFixed(2)}) scale(${(XRP_UNIT_CM * k).toFixed(4)}) rotate(90)`} opacity="0.9">
              <XrpTop showSensors={false} />
            </g>
          </svg>
        </div>
      </div>
      <div className="sim__panel codeSim__panel">
        <div className="sim__buttons">
          <button type="button" className="sim__btn" onClick={run}>{mode === 'run' ? '❚❚ Pause' : '▶ Run'}</button>
          <button type="button" className="sim__btn" onClick={one} disabled={mode !== 'idle'}>One line</button>
          <button type="button" className="sim__btn sim__btn--quiet" onClick={() => restart(opts)}>Start over</button>
          <button type="button" aria-pressed={fast} className={'sim__btn sim__btn--quiet' + (fast ? ' is-active' : '')} onClick={() => setFast(!fast)}>Fast</button>
        </div>
        <div className="codeSim__choices">
          {Object.entries(P.options).map(([key, opt]) => (
            <Choice key={key} opt={opt} value={opts[key]} onChange={(v) => change(key, v)} />
          ))}
        </div>
      </div>
      {caption && <figcaption className="codeSim__caption">{caption}</figcaption>}
    </figure>
  );
}

export default CodeRunSim;
