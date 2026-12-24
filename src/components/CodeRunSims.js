import React from 'react';
import {XrpTop, useVisible, useFrame} from './LineFollowSims';
import {XRP_UNIT_CM} from './lineFollowCore';
import {PROGRAMS, startOptions, wholeRun, freshRun, nextLine, advance, pressButton, PACE} from './codeRunCore';

/**
 * <CodeRunSim program="loop" />: a short Python program running one line at a
 * time beside the robot it drives. The line that is running is highlighted, and
 * the variables and the shell show what Python has at that moment. Run plays it,
 * One line steps it, and the choices under the code change the program.
 *
 * The programs are in codeRunCore.js: first (Lesson 1-1), callblock (1-3),
 * pairs and syntax (1-8), store, count and order (1-9), loop, indent, counter,
 * grow and nested (1-10), call, answer, local and default (1-11), spiral,
 * compare and edge (2-2), branch, either and bounce (2-3), every (2-5), track
 * (2-7), spin (2-8), arrive and several (3-1), route and around (3-2), square
 * (3-3), keep and stops (4-1), append and samelist (4-2), check (4-3), pick (4-4),
 * wrap (4-5), lookup (5-2), queue and setlist (5-3), handover (5-4), addlist
 * (5-5), biggest (6-3) and shape (6-5). Some show Blockly blocks, some show memory boxes in place of the robot, and a program
 * that waits for the robot's button gets a button to press. `caption` is the
 * line under the figure.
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

function Vars({vars}) {
  return Object.entries(vars).map(([name, v]) => (
    <span key={name} className="codeSim__var"><span>{name}</span><strong>{v}</strong></span>
  ));
}

const on = (w, n) => (w.line === n ? ' is-on' : w.waiting.includes(n) ? ' is-waiting' : '');

// A Blockly program, one row for each line. With `lines`, each block sits beside its Python.
function BlockRows({rows, lines, w}) {
  return (
    <div className={'codeSim__blocks' + (lines ? ' is-pairs' : '')} aria-label={lines ? 'The program in blocks and in Python' : 'The program in blocks'}>
      {lines && <><span className="codeSim__head">Blocks</span><span className="codeSim__head">Python</span></>}
      {rows.map((b, n) => (b && !b.hidden) && (
        <React.Fragment key={n}>
          {b.head && <span className="codeSim__head">{b.head}</span>}
          <span className={`codeSim__blk is-${b.kind}` + on(w, n)} style={{marginLeft: `${b.depth * 1.1}rem`}}>{b.text}</span>
          {lines && <code className={'codeSim__line' + on(w, n)}>{lines[n]}</code>}
        </React.Fragment>
      ))}
    </div>
  );
}

// Memory as post office boxes: an address, a value and, once a program claims it, a name.
const ADDRESSES = [2040, 2044, 2048, 2052];
function Memory({w}) {
  const names = Object.keys(w.vars);
  return (
    <div className="memSim">
      <div className="memSim__cpu">
        <span className="codeSim__head">Processor</span>
        <span className="memSim__calc">
          {w.calc ? w.calc.stages.slice(0, w.calc.shown).map((c, n) => <span key={n}>{n > 0 && <i aria-hidden="true">→</i>}{c}</span>) : <span>&nbsp;</span>}
        </span>
      </div>
      <div className="memSim__boxes">
        {ADDRESSES.map((a, n) => {
          const name = names[n];
          const cls = !name ? ' is-empty' : w.stored === name ? ' is-stored' : w.calc && !w.calc.settled && w.calc.reads.includes(name) ? ' is-read' : '';
          return (
            <div key={a} className={'memSim__box' + cls}>
              <span className="memSim__plate">{a}</span>
              <span className="memSim__value">{name ? w.vars[name] : ''}</span>
              <span className="memSim__name">{name || 'no name yet'}</span>
            </div>
          );
        })}
      </div>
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
      if (advance(m, d) && mode === 'one' && !m.more) { stop(); break; }
    }
    force();
  });

  const press = () => { pressButton(world.current); force(); };

  const lines = P.lines(opts);
  const rows = P.blocks && P.blocks(opts);
  const high = P.high || H;
  const {k, cx, cy} = React.useMemo(() => {
    if (!P.box) return layout(wholeRun(program, opts).points);
    const [x0, x1, y0, y1] = P.box;
    return {k: Math.min(W / (x1 - x0), high / (y1 - y0)), cx: (x0 + x1) / 2, cy: (y0 + y1) / 2};
  }, [program, opts]);
  const tape = P.tape ? P.tape(opts) : [];
  const X = (x) => W / 2 + (x - cx) * k;
  const Y = (y) => high / 2 + (y - cy) * k;
  const grid = 10 * k;
  const marks = (mid, len) => {
    const n = Math.ceil(len / grid) + 1;
    return Array.from({length: 2 * n + 1}, (_, i) => mid + (i - n) * grid).filter((v) => v >= 0 && v <= len);
  };
  const noVars = Object.keys(w.vars).length === 0 && w.frames.length === 0;
  const prints = P.prints || lines.some((l) => l.includes('print('));
  const shell = (
    <pre className="codeSim__shell" aria-label="The shell">
      {w.printed.length || w.error ? w.printed.join('\n') + (w.printed.length && w.error ? '\n' : '') : ' '}
      {w.error && <span className="codeSim__error">{w.error}</span>}
    </pre>
  );

  return (
    <figure className="sim codeSim" ref={wrap}>
      <div className="codeSim__top">
        <div className={'codeSim__left' + (P.view === 'pairs' ? ' is-wide' : '')}>
          {rows ? <BlockRows rows={rows} lines={P.view === 'pairs' ? lines : null} w={w} /> : (
            <pre className="codeSim__code" aria-label="The program">
              {lines.map((l, n) => <span key={n} className={'codeSim__line' + on(w, n)}>{(l || ' ') + '\n'}</span>)}
            </pre>
          )}
          <div className="codeSim__state">
            {!rows && P.view !== 'memory' && (P.view !== 'shell' || P.showVars) && (
              <div className="codeSim__vars">
                {noVars && !P.plain && <span className="codeSim__none">no variables yet</span>}
                <Vars vars={w.vars} />
                {w.frames.map((f, n) => (
                  <span key={n} className="codeSim__frame"><em>inside {f.name}</em><Vars vars={f.vars} /></span>
                ))}
              </div>
            )}
            {P.tape && !P.plain && (
              <div className="codeSim__sense">
                {['left', 'right'].filter((n) => (w.sense ? n in w.sense : n === 'left')).map((n) => (
                  <span key={n} className="codeSim__var is-sensor"><span>{n} sensor</span><strong>{w.sense ? w.sense[n].toFixed(2) : '\u2013'}</strong></span>
                ))}
              </div>
            )}
            <div className="codeSim__note" aria-live="polite">{w.line >= 0 || w.done ? w.note : `Press Run or ${P.counted || 'One line'}`}</div>
          </div>
          {prints && P.view !== 'shell' && shell}
        </div>
        {P.view === 'shell' && <div className="codeSim__right"><span className="codeSim__head">Shell</span>{shell}</div>}
        {P.view === 'memory' && <div className="codeSim__right"><Memory w={w} /></div>}
        {P.view !== 'shell' && P.view !== 'memory' && (
        <div className="sim__stage codeSim__stage">
          <svg viewBox={`0 0 ${W} ${high}`} className="sim__svg" role="img"
               aria-label="The XRP seen from above on a grid floor, drawing a line as it drives. It moves only while a line of the program that drives it is running.">
            <rect x="0" y="0" width={W} height={high} className="shapeSim__floor" />
            <g className="shapeSim__grid">
              {marks(X(0), W).map((x) => <line key={`x${x.toFixed(1)}`} x1={x} x2={x} y1="0" y2={high} />)}
              {marks(Y(0), high).map((y) => <line key={`y${y.toFixed(1)}`} y1={y} y2={y} x1="0" x2={W} />)}
            </g>
            {tape.map(([x0, y0, x1, y1]) => (
              <line key={`${x0},${y0}`} x1={X(x0)} y1={Y(-y0)} x2={X(x1)} y2={Y(-y1)} stroke="#151515" strokeWidth={1.9 * k} />
            ))}
            {(P.marks || []).map((m) => (
              <g key={m.name}>
                <circle cx={X(m.x + 9)} cy={Y(-m.y - 9)} r="12" fill="#1f5f9e" />
                <text x={X(m.x + 9)} y={Y(-m.y - 9) + 5} textAnchor="middle" fontSize="15" fontWeight="700" fill="#fff">{m.name}</text>
              </g>
            ))}
            {w.trail.length > 1 && (
              <polyline className="shapeSim__path" points={w.trail.map((p) => `${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ')} />
            )}
            {!P.tape && <circle cx={X(0)} cy={Y(0)} r="5" fill="#0b8f63" />}
            <g transform={`translate(${X(w.x).toFixed(2)} ${Y(w.y).toFixed(2)}) rotate(${(-w.h).toFixed(2)}) scale(${(XRP_UNIT_CM * k).toFixed(4)}) rotate(90)`} opacity="0.9">
              <XrpTop showSensors={!!P.tape} />
            </g>
          </svg>
        </div>
        )}
      </div>
      <div className="sim__panel codeSim__panel">
        <div className="sim__buttons">
          <button type="button" className="sim__btn" onClick={run}>{mode === 'run' ? '❚❚ Pause' : '▶ Run'}</button>
          <button type="button" className="sim__btn" onClick={one} disabled={mode !== 'idle'}>{P.counted || 'One line'}</button>
          {lines.some((l) => l.includes('wait_for_button')) && (
            <button type="button" className="sim__btn codeSim__press" onClick={press} disabled={!w.hold}>Press the robot's button</button>
          )}
          <button type="button" className="sim__btn sim__btn--quiet" onClick={() => restart(opts)}>Start over</button>
          <button type="button" aria-pressed={fast} className={'sim__btn sim__btn--quiet' + (fast ? ' is-active' : '')} onClick={() => setFast(!fast)}>Fast</button>
        </div>
        <div className="codeSim__choices">
          {Object.entries(P.options).filter(([, opt]) => !opt.only || opt.only(opts)).map(([key, opt]) => (
            <Choice key={key} opt={opt} value={opts[key]} onChange={(v) => change(key, v)} />
          ))}
        </div>
      </div>
      {caption && <figcaption className="codeSim__caption">{caption}</figcaption>}
    </figure>
  );
}

export default CodeRunSim;
