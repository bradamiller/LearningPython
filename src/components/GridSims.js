import React from 'react';
import {XRP_INNER, useFrame, ease} from './TurnSims';
import {
  N, LETTERS, NAMES, STOPS, same, fmtPos, fmtList, neighbors, headingTo, change,
  loopsFor, planSteps, planPath, deliveryLines,
} from './gridCore';

/**
 * Module 4's grid animations. Each one is a board beside a dark panel, and
 * nothing moves until the student presses something.
 *
 *   <PlanSim />                 4-0: click out a whole route, then drive it
 *   <PlannerSim loops={2} />    4-2: the planner growing its list, east and
 *                               north only, so a trip back goes wrong
 *   <PlannerSim loops={4} />    4-3: the same with all four directions
 *   <HeadingSim />              4-4: which heading takes you to that spot?
 *   <DeliverySim />             4-5, 4-6: the whole delivery, the printed
 *                               lines beside the robot
 *   <DeliverySim stub />        4-4: the same with the turning still pretend
 *
 * No Python in the first one, and the planner's rules are in English in the
 * second: students write that code. The arithmetic is in gridCore.js.
 */

const SP = 78;
const X0 = 66;
const Y0 = 34;
const PAD = 27;
const L = (N - 1) * SP;
const VIEW = {w: 360, h: 342};
const px = ([x, y]) => [X0 + x * SP, Y0 + (N - 1 - y) * SP];

const spots = [];
for (let y = N - 1; y >= 0; y--) for (let x = 0; x < N; x++) spots.push([x, y]);

function Board({label, robot, angle = 0, trail = [], plan = [], marks = [], picks = [], onPick, pickName, next}) {
  const id = React.useId().replace(/:/g, '');
  return (
    <svg viewBox={`0 0 ${VIEW.w} ${VIEW.h}`} className="sim__svg gridSim__svg" role="group" aria-label={label}>
      <defs><g id={id} strokeLinejoin="round" dangerouslySetInnerHTML={{__html: XRP_INNER}} /></defs>
      <rect x={X0 - PAD} y={Y0 - PAD} width={L + 2 * PAD} height={L + 2 * PAD} rx="8" className="turnSim__board" />
      {Array.from({length: N}, (_, i) => (
        <g key={i}>
          <rect x={X0 + i * SP - 4} y={Y0 - PAD} width="8" height={L + 2 * PAD} className="turnSim__tape" />
          <rect x={X0 - PAD} y={Y0 + i * SP - 4} width={L + 2 * PAD} height="8" className="turnSim__tape" />
          <text x={X0 + i * SP} y={Y0 + L + PAD + 17} textAnchor="middle" className="gridSim__ax">{i}</text>
          <text x={X0 - PAD - 9} y={Y0 + (N - 1 - i) * SP + 5} textAnchor="end" className="gridSim__ax">{i}</text>
        </g>
      ))}
      <text x={X0 + L / 2} y={Y0 + L + PAD + 35} textAnchor="middle" className="gridSim__ax turnSim__axName">x &#8594;</text>
      <text x="14" y={Y0 + L / 2} textAnchor="middle" className="gridSim__ax turnSim__axName"
            transform={`rotate(-90 14 ${Y0 + L / 2})`}>y &#8594;</text>

      {plan.length > 1 && <polyline points={plan.map((p) => px(p).join(',')).join(' ')} className="gridSim__plan" />}
      {trail.length > 1 && <polyline points={trail.map((p) => px(p).join(',')).join(' ')} className="turnSim__trail" />}

      {marks.map(({at, text, kind}) => {
        const [mx, my] = px(at);
        return (
          <g key={kind + text + at.join()}>
            <circle cx={mx} cy={my} r="16" className={`gridSim__mark is-${kind}`} />
            <text x={mx} y={my + 5} textAnchor="middle" className={`gridSim__markText is-${kind}`}>{text}</text>
          </g>
        );
      })}
      {next && <circle cx={px(next)[0]} cy={px(next)[1]} r="20" className="gridSim__next" />}

      {robot && (
        <g transform={`translate(${robot[0]} ${robot[1]}) rotate(${angle}) scale(0.36)`}>
          <use href={`#${id}`} />
        </g>
      )}

      {picks.map((p) => {
        const [cx, cy] = px(p);
        return (
          <g key={p.join()} className="turnSim__pick" role="button" tabIndex={0} aria-label={`${pickName} ${fmtPos(p)}`}
             onClick={() => onPick(p)}
             onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onPick(p); } }}>
            <circle cx={cx} cy={cy} r="28" className="turnSim__hit" />
            <circle cx={cx} cy={cy} r="12" className="turnSim__ring" />
          </g>
        );
      })}
    </svg>
  );
}

const Btn = ({quiet, on, children, ...rest}) => (
  <button type="button" className={'sim__btn' + (quiet ? ' sim__btn--quiet' : '') + (on ? ' is-active' : '')}
          aria-pressed={on === undefined ? undefined : on} {...rest}>{children}</button>
);

// Keeps "(2, 1)" on one line in a sentence.
const tight = (text) => text.replace(/\((\d), (\d)\)/g, '($1,\u00a0$2)');

function Shell({board, children, buttons}) {
  return (
    <figure className="sim gridSim">
      <div className="codeSim__top">
        <div className="gridSim__stage">{board}</div>
        <div className="gridSim__side">{children}</div>
      </div>
      <div className="sim__panel gridSim__panel">{buttons}</div>
    </figure>
  );
}

// Drives a drawn robot along a list of intersections: turn the short way,
// then go. Shared by the plan (4-0) and the heading question (4-4).
const TURN = 0.45;
const GO = 0.75;
function startLeg(s, to) {
  s.leg = {from: s.pos, to, a0: s.angle, da: ((headingTo(s.pos, to) * 90 - s.angle) % 360 + 540) % 360 - 180};
  s.t = 0;
}
function legFrame(s, dt) { // true when the leg is finished
  s.t += dt;
  const turn = s.leg.da ? TURN : 0;
  if (s.t < turn) s.angle = s.leg.a0 + s.leg.da * ease(s.t / turn);
  else s.angle = s.leg.a0 + s.leg.da;
  if (s.t < turn + GO) return false;
  s.pos = s.leg.to;
  s.angle = ((s.angle % 360) + 360) % 360;
  s.leg = null;
  return true;
}
function drawn(s) {
  if (!s.leg) return px(s.pos);
  const k = ease(Math.max(0, Math.min(1, (s.t - (s.leg.da ? TURN : 0)) / GO)));
  const [ax, ay] = px(s.leg.from);
  const [bx, by] = px(s.leg.to);
  return [ax + (bx - ax) * k, ay + (by - ay) * k];
}

function useSim(make) {
  const ref = React.useRef(null);
  if (ref.current === null) ref.current = make();
  const [, setN] = React.useState(0);
  return [ref.current, () => setN((n) => n + 1)];
}

/* ---------- 4-0: be the planner ---------- */

const TRIPS = [[[0, 0], [2, 3]], [[3, 3], [1, 0]], [[0, 2], [3, 0]]];
const freshTrip = (trip) => ({trip, pos: TRIPS[trip][0], angle: 0, plan: [], at: -1, leg: null, t: 0, phase: 'plan'});

export function PlanSim() {
  const [s, redraw] = useSim(() => freshTrip(0));
  const [start, dest] = TRIPS[s.trip];
  const end = s.plan.length ? s.plan[s.plan.length - 1] : start;

  useFrame((dt) => {
    if (s.phase !== 'drive') return;
    if (!s.leg) {
      s.at += 1;
      if (s.at >= s.plan.length) { s.phase = 'done'; redraw(); return; }
      startLeg(s, s.plan[s.at]);
    }
    legFrame(s, dt);
    redraw();
  });

  const reset = (trip) => { Object.assign(s, freshTrip(trip)); redraw(); };
  const again = () => { Object.assign(s, {pos: start, angle: 0, at: -1, leg: null, t: 0, phase: 'plan'}); redraw(); };
  const pick = (p) => { s.plan = [...s.plan, p]; redraw(); };
  const undo = () => { s.plan = s.plan.slice(0, -1); redraw(); };
  const drive = () => { s.at = -1; s.phase = 'drive'; redraw(); };

  const arrived = same(end, dest) && s.plan.length > 0;
  const rule = planPath(start, dest);
  const byRule = fmtList(s.plan) === fmtList(rule);
  let say = 'Click the first intersection on the way to D.';
  if (s.phase === 'plan' && s.plan.length) say = arrived ? 'The plan is ready. Check it before you drive.' : 'Keep going, one intersection at a time.';
  if (s.phase === 'drive') say = 'Now the robot just follows the list.';
  if (s.phase === 'done') {
    if (!arrived) say = `The list ran out at ${fmtPos(end)}, so the robot stopped there.`;
    else if (byRule) say = `It reached D in ${s.plan.length} blocks, and the route follows the rule.`;
    else say = `It reached D in ${s.plan.length} blocks, but the rule goes across first, then up or down.`;
  }

  return (
    <Shell
      board={<Board
        label={`A 4 by 4 grid. The robot is at S, ${fmtPos(start)}, and the destination D is ${fmtPos(dest)}. Click intersections one at a time to write the plan.`}
        robot={drawn(s)} angle={s.angle}
        plan={[start, ...s.plan]} trail={[start, ...s.plan.slice(0, Math.max(0, s.at))]}
        marks={[{at: start, text: 'S', kind: 'start'}, {at: dest, text: 'D', kind: 'dest'}]}
        picks={s.phase === 'plan' ? neighbors(end) : []} onPick={pick} pickName="Add" />}
      buttons={<div className="sim__buttons">
        {s.phase === 'plan' && <Btn onClick={drive} disabled={!s.plan.length}>Drive the plan</Btn>}
        {s.phase === 'plan' && <Btn quiet onClick={undo} disabled={!s.plan.length}>Undo</Btn>}
        {s.phase === 'done' && <Btn onClick={again}>Change the plan</Btn>}
        <Btn quiet onClick={() => reset(s.trip)}>Start over</Btn>
        <Btn quiet onClick={() => reset((s.trip + 1) % TRIPS.length)}>Another trip</Btn>
      </div>}>
      <div className="codeSim__head">{`S is ${fmtPos(start)}, D is ${fmtPos(dest)}. The plan:`}</div>
      <ol className="gridSim__plan-list">
        {s.plan.map((p, i) => <li key={i} className={i === s.at && s.phase === 'drive' ? 'is-on' : ''}>{fmtPos(p)}</li>)}
      </ol>
      <p className="gridSim__say" aria-live="polite">{tight(say)}</p>
    </Shell>
  );
}

/* ---------- 4-2 and 4-3: the planner growing its list ---------- */

const PRESETS = {
  2: [['Leg 1', [0, 0], [2, 3]], ['Leg 2', [2, 3], [1, 0]]],
  4: [['Leg 1', [0, 0], [2, 3]], ['Leg 2', [2, 3], [1, 0]], ['Same column', [2, 0], [2, 3]], ['Same spot', [1, 1], [1, 1]]],
};
const PLAN_PACE = 0.7;
const words = {
  east: ['x', 'less than', 'step east'], west: ['x', 'greater than', 'step west'],
  north: ['y', 'less than', 'step north'], south: ['y', 'greater than', 'step south'],
};

export function PlannerSim({loops = 4}) {
  const [s, redraw] = useSim(() => ({start: [0, 0], dest: [2, 3], move: 'dest', done: 0, run: false, t: 0}));
  const which = loops === 2 ? ['east', 'north'] : ['east', 'west', 'north', 'south'];
  const steps = planSteps(s.start, s.dest, which);
  const last = s.done ? steps[s.done - 1] : null;
  const over = s.done >= steps.length;
  const path = last ? last.path : [];
  const at = last ? last.at : s.start;

  const one = () => { if (s.done < steps.length) s.done += 1; if (s.done >= steps.length) s.run = false; redraw(); };
  useFrame((dt) => {
    if (!s.run) return;
    s.t += dt;
    if (s.t >= PLAN_PACE) { s.t = 0; one(); }
  });
  const set = (start, dest) => { Object.assign(s, {start, dest, done: 0, run: false, t: 0}); redraw(); };
  const pick = (p) => (s.move === 'start' ? set(p, s.dest) : set(s.start, p));

  let say = 'Press One step.';
  if (last) {
    const l = loopsFor(which)[last.loop];
    const [v, cmp, act] = words[l.name];
    const d = s.dest[l.axis];
    say = last.took
      ? `${v} was ${last.was}, ${cmp} ${d}, so ${act} and add ${fmtPos(last.at)}.`
      : `${v} is ${last.was}, not ${cmp} ${d}, so this rule is finished.`;
  }
  const good = same(at, s.dest);

  return (
    <Shell
      board={<Board
        label={`A 4 by 4 grid seen from above. The trip goes from S at ${fmtPos(s.start)} to D at ${fmtPos(s.dest)}. The planner's list so far is ${fmtList(path)}. No robot moves.`}
        plan={[s.start, ...path]}
        marks={[...(same(s.start, s.dest) ? [] : [{at: s.dest, text: 'D', kind: 'dest'}]), {at: s.start, text: same(s.start, s.dest) ? 'SD' : 'S', kind: 'start'}]}
        next={last ? at : null}
        picks={s.done ? [] : spots.filter((p) => !same(p, s.start) && !same(p, s.dest))} onPick={pick}
        pickName={s.move === 'start' ? 'Start at' : 'Go to'} />}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { s.run = false; one(); }} disabled={over}>One step</Btn>
          <Btn quiet onClick={() => { s.run = !s.run; s.t = PLAN_PACE; redraw(); }} disabled={over}>{s.run ? 'Pause' : 'Run'}</Btn>
          <Btn quiet onClick={() => set(s.start, s.dest)}>Start over</Btn>
        </div>
        <div className="codeSim__choice">
          <span className="codeSim__choiceLabel">Trip:</span>
          {PRESETS[loops].map(([name, a, b]) => (
            <Btn quiet key={name} on={same(a, s.start) && same(b, s.dest)} onClick={() => set(a, b)}>{name}</Btn>
          ))}
        </div>
        <div className="codeSim__choice">
          <span className="codeSim__choiceLabel">A click on the grid moves:</span>
          <Btn quiet on={s.move === 'start'} onClick={() => { s.move = 'start'; set(s.start, s.dest); }}>S</Btn>
          <Btn quiet on={s.move === 'dest'} onClick={() => { s.move = 'dest'; set(s.start, s.dest); }}>D</Btn>
        </div>
      </>}>
      <ol className="gridSim__rules">
        {loopsFor(which).map((l, i) => {
          const v = words[l.name][0];
          const n = steps.slice(0, s.done).filter((q) => q.loop === i && q.took).length;
          return (
            <li key={l.name} className={last && last.loop === i ? 'is-on' : ''}>
              <span>{`${l.name[0].toUpperCase()}${l.name.slice(1)} until ${v} is ${s.dest[l.axis]}`}</span>
              <strong>{s.done && last.loop >= i ? `${n}\u00a0${n === 1 ? 'time' : 'times'}` : ''}</strong>
            </li>
          );
        })}
      </ol>
      <div className="codeSim__vars">
        <span className="codeSim__var"><span>x</span><strong>{at[0]}</strong></span>
        <span className="codeSim__var"><span>y</span><strong>{at[1]}</strong></span>
      </div>
      <pre className="codeSim__shell gridSim__path">{`path = ${fmtList(path)}`}</pre>
      <p className="gridSim__say" aria-live="polite">{tight(say)}</p>
      {over && (
        <p className={'shapeSim__verdict' + (good ? ' is-ok' : '')}>
          {good ? (path.length ? `The list ends on D, ${fmtPos(s.dest)}.` : 'Already there, so the list is empty.')
            : `Every rule has finished, but the list never reached D, ${fmtPos(s.dest)}.`}
        </p>
      )}
    </Shell>
  );
}

/* ---------- 4-4: which heading? ---------- */

export function HeadingSim() {
  const [s, redraw] = useSim(() => ({pos: [1, 1], angle: 270, target: null, wrong: null, right: false, leg: null, t: 0, wait: 0}));

  useFrame((dt) => {
    if (!s.right) return;
    if (!s.leg) startLeg(s, s.target);
    if (legFrame(s, dt)) { s.right = false; s.target = null; }
    redraw();
  });
  const pick = (p) => { Object.assign(s, {target: p, wrong: null, said: null}); redraw(); };
  const answer = (h) => {
    if (h === headingTo(s.pos, s.target)) {
      s.said = `Yes. From ${fmtPos(s.pos)} to ${fmtPos(s.target)}, ${change(s.pos, s.target)}: ${NAMES[h]}, ${h}.`;
      s.wrong = null;
      s.right = true;
    } else s.wrong = h;
    redraw();
  };

  const facing = Math.round(s.angle / 90) % 4;
  let say = s.said || 'Click an intersection next to the robot.';
  if (s.target && !s.right) {
    say = s.wrong === null ? 'Which heading takes the robot there?'
      : `Not ${NAMES[s.wrong]}. Which number changes, and does it go up or down?`;
  }
  return (
    <Shell
      board={<Board
        label={`A 4 by 4 grid with the robot at ${fmtPos(s.pos)}, facing ${NAMES[facing]}. Click a neighboring intersection, then choose the heading that points at it.`}
        robot={drawn(s)} angle={s.angle} next={s.target}
        picks={s.target ? [] : neighbors(s.pos)} onPick={pick} pickName="Next is" />}
      buttons={<div className="sim__buttons">
        {[0, 1, 2, 3].map((h) => (
          <Btn key={h} onClick={() => answer(h)} disabled={!s.target || s.right}>{`${h} ${NAMES[h]}`}</Btn>
        ))}
      </div>}>
      <div className="gridSim__from">
        <div><span className="codeSim__head">position</span><strong>{fmtPos(s.pos)}</strong></div>
        <div><span className="codeSim__head">next_pos</span><strong>{s.target ? fmtPos(s.target) : '?'}</strong></div>
      </div>
      <p className="gridSim__say" aria-live="polite">{tight(say)}</p>
    </Shell>
  );
}

/* ---------- 4-4 to 4-6: the whole delivery ---------- */

const LINE_TIME = {turn: 0.6, track: 0.8, other: 0.35};
const timeFor = (l) => (l.from ? LINE_TIME.track : l.turns ? LINE_TIME.turn : LINE_TIME.other);
const freshRun = (stops) => ({stops, edit: false, done: 0, run: false, t: 0, busy: false});

export function DeliverySim({stub = false}) {
  const [s, redraw] = useSim(() => freshRun(STOPS));
  const log = React.useRef(null);
  const lines = deliveryLines(s.stops, {stub});
  const over = s.done >= lines.length;
  const cur = s.done ? lines[s.done - 1] : null;

  // s.done counts the lines on the screen; the newest one plays while s.busy
  const print = () => { if (s.done < lines.length) { s.done += 1; s.t = 0; s.busy = true; } };
  useFrame((dt) => {
    if (!s.busy) return;
    s.t += dt;
    if (s.t >= timeFor(lines[s.done - 1])) {
      s.busy = false;
      if (s.run) print();
      if (!s.busy) s.run = false;
    }
    redraw();
  });
  React.useEffect(() => { if (log.current) log.current.scrollTop = log.current.scrollHeight; }, [s.done]);

  const restart = (stops) => { Object.assign(s, freshRun(stops)); redraw(); };
  const edit = () => { Object.assign(s, freshRun([]), {edit: true}); redraw(); };
  const pick = (p) => { s.stops = [...s.stops, p]; redraw(); };

  const k = cur && s.busy ? ease(Math.min(1, s.t / timeFor(cur))) : 1;
  let at = [X0, Y0 + L];
  let angle = 0;
  if (cur) {
    const [bx, by] = px(cur.pos);
    const [ax, ay] = cur.from ? px(cur.from) : [bx, by];
    at = [ax + (bx - ax) * k, ay + (by - ay) * k];
    angle = cur.h * 90 - (cur.turns || 0) * 90 * (1 - k);
  }
  const shown = lines.slice(0, s.done);
  const trail = [[0, 0], ...shown.filter((l) => l.from).map((l) => l.pos)];
  if (cur && cur.from && s.busy) trail.pop();
  const turns = shown.reduce((n, l) => n + (l.turns || 0), 0);
  const blocks = shown.filter((l) => l.from).length;
  const flags = [];
  s.stops.forEach((p, i) => {
    const f = flags.find((q) => same(q.at, p));
    if (f) f.text = `${f.text},${i + 1}`;
    else flags.push({at: p, text: `${i + 1}`, kind: cur && cur.leg === i ? 'dest' : 'stop'});
  });

  return (
    <Shell
      board={<Board
        label={`A 4 by 4 grid with the robot and ${s.stops.length} numbered stops: ${s.stops.map(fmtPos).join(', ')}. The robot does what each printed line says.`}
        robot={at} angle={angle} trail={trail} marks={flags}
        plan={cur ? [cur.path ? cur.pos : null, ...(cur.path || [])].filter(Boolean) : []}
        picks={s.edit && !s.done && s.stops.length < 8 ? spots : []} onPick={pick} pickName="Add a stop at" />}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { s.run = !s.run; if (s.run && !s.busy) print(); redraw(); }} disabled={over || !lines.length}>{s.run ? 'Pause' : 'Run'}</Btn>
          <Btn quiet onClick={() => { s.run = false; s.busy = false; print(); redraw(); }} disabled={over}>One line</Btn>
          <Btn quiet onClick={() => restart(s.stops)}>Start over</Btn>
          {s.edit ? <Btn quiet onClick={() => restart(STOPS)}>The five stops</Btn> : <Btn quiet onClick={edit}>My own stops</Btn>}
        </div>
        {s.edit && !s.done && <p className="sim__note">Click the grid to add stops in order, then press Run.</p>}
      </>}>
      <pre className="codeSim__shell gridSim__log" ref={log} tabIndex={0} aria-label="What the program prints">
        {shown.map((l, i) => <span key={i} className={i === s.done - 1 ? 'is-on' : ''}>{`${l.text}\n`}</span>)}
      </pre>
      <div className="codeSim__vars">
        <span className="codeSim__var"><span>quarter turns</span><strong>{turns}</strong></span>
        <span className="codeSim__var"><span>blocks</span><strong>{blocks}</strong></span>
      </div>
    </Shell>
  );
}

// Shared with the Module 5 and 6 animations (WaveSims.js, ObstacleSims.js, CostSims.js).
export {Btn, Shell, tight, useSim};
