import React from 'react';
import {XRP_INNER, useFrame, ease} from './TurnSims';
import {Btn, Shell, tight, useSim} from './GridSims';
import {same, fmtPos, fmtList, headingTo} from './gridCore';
import {key, has, lookAround, neighborsOf, waveSteps, numbersFrom, badProperties, weightOf} from './waveCore';

/**
 * Module 5's grid animations (Module 6 uses StepSim and GridBoard too).
 *
 *   <WalkSim />              5-1: every number is there; walk from S to D
 *   <NumberSim />            5-1: write the numbers, out from D
 *   <WaveSim />              5-1: a bigger grid, with walls the student draws
 *   <StepSim />              5-1: the worksheet's steps, one press at a time
 *   <StepSim choose="end" /> 5-3: the same, taking from the front or the end
 *   <StepSim choose="cost" /> 6-3: BFS's two rules and Dijkstra's, on slow roads
 *   <NeighborsSim blocks />  5-2: which of the four sides are neighbors?
 *   <PathCheckSim />         5-4: draw a path and check the five properties
 *
 * No Python in any of them: students write that code. The arithmetic is in
 * waveCore.js.
 */

const W = 360;
const LEFT = 39;

export function grid(cols, rows = cols) {
  const sp = cols > 5 ? 39 : cols > 3 ? 78 : 104;
  const pad = cols > 5 ? 20 : 27;
  const x0 = LEFT + pad + (W - LEFT - 2 * pad - (cols - 1) * sp) / 2 - (cols > 5 ? 0 : 6);
  const y0 = 7 + pad;
  const lx = (cols - 1) * sp;
  const ly = (rows - 1) * sp;
  return {cols, rows, sp, pad, x0, y0, lx, ly, h: y0 + ly + pad + 42, px: ([x, y]) => [x0 + x * sp, y0 + (rows - 1 - y) * sp]};
}
const all = ({cols, rows}) => Array.from({length: cols * rows}, (_, i) => [i % cols, Math.floor(i / cols)]);

// The slow road between two intersections: tape that winds back and forth.
export const WIGGLE = 5;
export function winding(g, a, b, t) { // a point t of the way along it, 0 to 1
  const [ax, ay] = g.px(a);
  const [bx, by] = g.px(b);
  const off = Math.sin(t * Math.PI * WIGGLE) * g.sp * (g.cols > 5 ? 0.24 : 0.2);
  const len = Math.hypot(bx - ax, by - ay);
  return [ax + (bx - ax) * t + ((by - ay) / len) * off, ay + (by - ay) * t - ((bx - ax) / len) * off];
}

export function GridBoard({
  g, label, blocked = [], boxes = [], numbers = {}, hot = {}, current, start, dest, tags = [], path = [], plan = [],
  slow = [], robot, angle = 0, picks = [], onPick, pickName = 'Choose', children,
}) {
  const id = React.useId().replace(/:/g, '');
  const {px, sp, pad, x0, y0, lx, ly, cols, rows} = g;
  const big = cols <= 5;
  const r = big ? 17 : 13.5;
  const line = (pts) => pts.map((p) => px(p).join(',')).join(' ');
  return (
    <svg viewBox={`0 0 ${W} ${g.h}`} className={'sim__svg gridSim__svg' + (big ? '' : ' waveSim__big')} role="group" aria-label={label}>
      <defs><g id={id} strokeLinejoin="round" dangerouslySetInnerHTML={{__html: XRP_INNER}} /></defs>
      <rect x={x0 - pad} y={y0 - pad} width={lx + 2 * pad} height={ly + 2 * pad} rx="8" className="turnSim__board" />
      {Array.from({length: cols}, (_, i) => (
        <g key={`x${i}`}>
          <rect x={x0 + i * sp - (big ? 4 : 2.5)} y={y0 - pad} width={big ? 8 : 5} height={ly + 2 * pad} className="turnSim__tape" />
          <text x={x0 + i * sp} y={y0 + ly + pad + 17} textAnchor="middle" className="gridSim__ax">{i}</text>
        </g>
      ))}
      {Array.from({length: rows}, (_, i) => (
        <g key={`y${i}`}>
          <rect x={x0 - pad} y={y0 + i * sp - (big ? 4 : 2.5)} width={lx + 2 * pad} height={big ? 8 : 5} className="turnSim__tape" />
          <text x={x0 - pad - 8} y={y0 + (rows - 1 - i) * sp + 5} textAnchor="end" className="gridSim__ax">{i}</text>
        </g>
      ))}
      <text x={x0 + lx / 2} y={y0 + ly + pad + 35} textAnchor="middle" className="gridSim__ax turnSim__axName">x &#8594;</text>
      <text x="12" y={y0 + ly / 2} textAnchor="middle" className="gridSim__ax turnSim__axName" transform={`rotate(-90 12 ${y0 + ly / 2})`}>y &#8594;</text>

      {slow.map(([a, b]) => {
        const [ax, ay] = px(a);
        const [bx, by] = px(b);
        const pts = Array.from({length: 41}, (_, i) => winding(g, a, b, i / 40).join(',')).join(' ');
        return (
          <g key={key(a) + key(b)}>
            <line x1={ax} y1={ay} x2={bx} y2={by} className="waveSim__erase" strokeWidth={big ? 12 : 8} />
            <polyline points={pts} className="waveSim__slow" strokeWidth={big ? 7 : 4.5} />
          </g>
        );
      })}
      {blocked.map((p) => {
        const [cx, cy] = px(p);
        const s = big ? 21 : 13;
        const c = big ? 9 : 6;
        return (
          <g key={`b${key(p)}`}>
            <rect x={cx - s} y={cy - s} width={2 * s} height={2 * s} rx="5" className="waveSim__block" />
            <path d={`M${cx - c} ${cy - c}L${cx + c} ${cy + c}M${cx + c} ${cy - c}L${cx - c} ${cy + c}`} className="waveSim__x" />
          </g>
        );
      })}
      {boxes.map((p) => {
        const [cx, cy] = px(p);
        return (
          <g key={`o${key(p)}`}>
            <rect x={cx - 21} y={cy - 21} width="42" height="42" rx="4" className="waveSim__box" />
            <path d={`M${cx - 21} ${cy}H${cx + 21}`} className="waveSim__boxTape" />
          </g>
        );
      })}
      {plan.length > 1 && <polyline points={line(plan)} className="gridSim__plan" />}
      {path.length > 1 && <polyline points={line(path)} className="turnSim__trail" />}

      {Object.entries(numbers).map(([k, n]) => {
        const p = k.split(',').map(Number);
        const [cx, cy] = px(p);
        const cls = current && same(current, p) ? ' is-current' : hot[k] ? ` is-${hot[k]}` : '';
        return (
          <g key={k}>
            <circle cx={cx} cy={cy} r={r} className={'waveSim__num' + cls} />
            <text x={cx} y={cy + (big ? 7 : 5.5)} textAnchor="middle" className={'waveSim__numText' + cls} style={{fontSize: big ? 20 : 15}}>{n}</text>
          </g>
        );
      })}
      {[[start, 'S', 'start'], [dest, 'D', 'dest'], ...tags].map(([p, t, kind]) => {
        if (!p) return null;
        const [cx, cy] = px(p);
        const side = big && numbers[key(p)] !== undefined;
        const [tx, ty] = side ? [cx + 24, cy - 21] : big ? [cx, cy] : [cx + 12, cy - 13];
        return (
          <g key={t}>
            <circle cx={tx} cy={ty} r={big ? (side ? 11 : 16) : 8} className={`gridSim__mark is-${kind}`} />
            <text x={tx} y={ty + (side ? 4.5 : big ? 5 : 4)} textAnchor="middle" className={`gridSim__markText is-${kind}`} style={side || !big ? {fontSize: big ? 13 : 11} : undefined}>{t}</text>
          </g>
        );
      })}
      {robot && (
        <g transform={`translate(${robot[0]} ${robot[1]}) rotate(${angle}) scale(0.36)`}><use href={`#${id}`} /></g>
      )}
      {children}
      {picks.map((p) => {
        const [cx, cy] = px(p);
        return (
          <g key={`p${key(p)}`} className="turnSim__pick" role="button" tabIndex={0} aria-label={`${pickName} ${fmtPos(p)}`}
             onClick={() => onPick(p)}
             onKeyDown={(e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onPick(p); } }}>
            <circle cx={cx} cy={cy} r={big ? 30 : 19} className="turnSim__hit" />
            <circle cx={cx} cy={cy} r={big ? 21 : 15} className="waveSim__ring" />
          </g>
        );
      })}
    </svg>
  );
}

const G4 = grid(4);
const G3 = grid(3);
const G8 = grid(8, 6);
const WALL = {blocked: [[1, 0], [1, 1]], start: [0, 0], dest: [3, 0]};
const Choice = ({label, children}) => (
  <div className="codeSim__choice"><span className="codeSim__choiceLabel">{label}</span>{children}</div>
);
const Say = ({children}) => <p className="gridSim__say" aria-live="polite">{typeof children === 'string' ? tight(children) : children}</p>;
const steps = (n) => `${n} step${n === 1 ? '' : 's'}`;

/* ---------- 5-1: walk from S when every number is there ---------- */

const WALK_GRIDS = {
  'A wall': {...WALL},
  'Two walls': {blocked: [[1, 0], [1, 1], [2, 1], [2, 2]], start: [0, 0], dest: [2, 0]},
};
const GO = 0.55;

export function WalkSim() {
  const fresh = (name, start) => ({name, start: start || WALK_GRIDS[name].start, path: [], leg: null, t: 0, move: false, angle: 0});
  const [s, redraw] = useSim(() => fresh('A wall'));
  const {blocked, dest} = WALK_GRIDS[s.name];
  const numbers = numbersFrom({blocked, dest});
  const at = s.path.length ? s.path[s.path.length - 1] : s.start;
  const need = numbers[key(s.start)];
  const over = same(at, dest) && !s.leg;

  useFrame((dt) => {
    if (!s.leg) return;
    s.t += dt;
    if (s.t >= GO) { s.leg = null; }
    redraw();
  });
  const pick = (p) => {
    if (s.move) { Object.assign(s, fresh(s.name, p)); redraw(); return; }
    s.leg = [at, p];
    s.t = 0;
    s.angle = headingTo(at, p) * 90;
    s.path = [...s.path, p];
    redraw();
  };
  const set = (o) => { Object.assign(s, o); redraw(); };
  let robot = G4.px(at);
  if (s.leg) {
    const [a, b] = s.leg.map(G4.px);
    const k = ease(Math.min(1, s.t / GO));
    robot = [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
  }
  let say = `You're on S, a ${need}. Click the neighbor you want to step to.`;
  if (s.move) say = 'Click where the robot should start.';
  else if (over) say = s.path.length === need ? `${steps(need)}, the same as the number on S.` : `${steps(s.path.length)}. S is a ${need}, so it can be done in ${need}. Try again.`;
  else if (s.path.length) say = `You're on ${fmtPos(at)}, a ${numbers[key(at)]}.`;
  return (
    <Shell
      board={<GridBoard g={G4} blocked={blocked} numbers={numbers} start={s.start} dest={dest}
        label={`A 4 by 4 grid. Blocked: ${fmtList(blocked)}. Every open intersection shows its steps to D, ${fmtPos(dest)}. The robot is at ${fmtPos(at)}.`}
        path={[s.start, ...s.path.slice(0, s.leg ? -1 : undefined)]} robot={robot} angle={s.angle}
        picks={s.leg ? [] : s.move ? all(G4).filter((p) => numbers[key(p)]) : over ? [] : neighborsOf(at, 4, 4, blocked)}
        onPick={pick} pickName={s.move ? 'Start at' : 'Step to'} />}
      buttons={<>
        <div className="sim__buttons">
          <Btn quiet onClick={() => set({path: s.path.slice(0, -1), leg: null})} disabled={!s.path.length || s.move}>Undo</Btn>
          <Btn quiet onClick={() => set(fresh(s.name, s.start))}>Start over</Btn>
          <Btn quiet on={s.move} onClick={() => set({...fresh(s.name, s.start), move: !s.move})}>Another start</Btn>
        </div>
        <Choice label="Grid:">{Object.keys(WALK_GRIDS).map((n) => <Btn quiet key={n} on={n === s.name} onClick={() => set(fresh(n))}>{n}</Btn>)}</Choice>
      </>}>
      <div className="codeSim__head">The intersections you drove to</div>
      <pre className="codeSim__shell gridSim__path">{fmtList(s.path)}</pre>
      <div className="codeSim__vars"><span className="codeSim__var"><span>steps</span><strong>{s.path.length}</strong></span></div>
      <Say>{say}</Say>
    </Shell>
  );
}

/* ---------- 5-1: write the numbers, out from D ---------- */

const NUMBER_GRIDS = {
  'No walls': {blocked: [], start: [0, 0], dest: [3, 3]},
  'A wall': WALL,
  'Walled in': {blocked: [[1, 0], [1, 1], [0, 2]], start: [0, 0], dest: [3, 2]},
};

export function NumberSim() {
  const fresh = (name) => ({name, got: {[key(NUMBER_GRIDS[name].dest)]: 0}, n: 1, miss: null, auto: false, t: 0});
  const [s, redraw] = useSim(() => fresh('No walls'));
  const {blocked, start, dest} = NUMBER_GRIDS[s.name];
  const truth = numbersFrom({blocked, dest});
  const left = (n) => Object.entries(truth).filter(([k, v]) => v === n && s.got[k] === undefined);
  const over = left(s.n).length === 0;

  const write = (k) => {
    s.got = {...s.got, [k]: s.n};
    s.miss = null;
    if (!left(s.n).length && left(s.n + 1).length) s.n += 1;
  };
  useFrame((dt) => {
    if (!s.auto) return;
    s.t += dt;
    if (s.t < 0.35) return;
    s.t = 0;
    const rest = left(s.n);
    if (rest.length) write(rest[0][0]); else s.auto = false;
    redraw();
  });
  const pick = (p) => {
    if (truth[key(p)] === s.n) write(key(p)); else s.miss = p;
    redraw();
  };
  const set = (o) => { Object.assign(s, o); redraw(); };
  const hot = Object.fromEntries(Object.entries(s.got).filter(([, v]) => v === s.n).map(([k]) => [k, 'fresh']));
  let say = `Click every intersection that is exactly ${steps(s.n)} from D.`;
  if (s.miss) say = `Not ${fmtPos(s.miss)}. Count the steps from D to it, around the blocked ones.`;
  if (over) say = truth[key(start)] === undefined ? "Nothing else can get a number, and S doesn't have one." : `Every intersection has its number. S is a ${truth[key(start)]}.`;
  return (
    <Shell
      board={<GridBoard g={G4} blocked={blocked} numbers={s.got} hot={over ? {} : hot} start={start} dest={dest}
        label={`A 4 by 4 grid with S at ${fmtPos(start)} and D at ${fmtPos(dest)}. Blocked: ${blocked.length ? fmtList(blocked) : 'nothing'}. Click the intersections that are ${steps(s.n)} from D.`}
        picks={over || s.auto ? [] : all(G4).filter((p) => s.got[key(p)] === undefined && !has(blocked, p))} onPick={pick} pickName={`Write ${s.n} on`} />}
      buttons={<>
        <div className="sim__buttons">
          <Btn quiet onClick={() => set({auto: true, miss: null})} disabled={over || s.auto || s.n < 4}>Fill in the rest</Btn>
          <Btn quiet onClick={() => set(fresh(s.name))}>Start over</Btn>
        </div>
        <Choice label="Grid:">{Object.keys(NUMBER_GRIDS).map((n) => <Btn quiet key={n} on={n === s.name} onClick={() => set(fresh(n))}>{n}</Btn>)}</Choice>
      </>}>
      <div className="gridSim__from">
        <div><span className="codeSim__head">You are writing</span><strong>{over ? 'done' : s.n}</strong></div>
        <div><span className="codeSim__head">Numbered so far</span><strong>{Object.keys(s.got).length}</strong></div>
      </div>
      <Say>{say}</Say>
    </Shell>
  );
}

/* ---------- 5-1: the wave on a bigger grid ---------- */

const BIG = {blocked: [[3, 1], [3, 2], [3, 3], [3, 4]], start: [0, 4], dest: [7, 4]};
const WAVE_PACE = 0.55;

export function WaveSim() {
  const [s, redraw] = useSim(() => ({blocked: BIG.blocked, n: 0, run: false, t: 0}));
  const {start, dest} = BIG;
  const truth = numbersFrom({cols: 8, rows: 6, blocked: s.blocked, dest});
  const most = Math.max(...Object.values(truth));
  const over = s.n >= most;
  const shown = Object.fromEntries(Object.entries(truth).filter(([, v]) => v <= s.n));
  const hot = Object.fromEntries(Object.entries(shown).filter(([, v]) => v === s.n).map(([k]) => [k, 'fresh']));
  const path = [start];
  if (over && truth[key(start)] !== undefined) {
    while (!same(path[path.length - 1], dest)) {
      const at = path[path.length - 1];
      path.push(neighborsOf(at, 8, 6, s.blocked).find((p) => truth[key(p)] === truth[key(at)] - 1));
    }
  }
  const one = () => { if (s.n < most) s.n += 1; if (s.n >= most) s.run = false; redraw(); };
  useFrame((dt) => {
    if (!s.run) return;
    s.t += dt;
    if (s.t >= WAVE_PACE) { s.t = 0; one(); }
  });
  const pick = (p) => {
    s.blocked = has(s.blocked, p) ? s.blocked.filter((q) => !same(p, q)) : [...s.blocked, p];
    s.n = 0;
    redraw();
  };
  const set = (o) => { Object.assign(s, {n: 0, run: false, t: 0}, o); redraw(); };
  let say = 'Click the grid to add or remove walls. Then press Run.';
  if (s.n) say = `The wave is ${steps(s.n)} from D.`;
  if (over) say = truth[key(start)] === undefined ? "The wave never reached S. There's no way through." : `S is a ${truth[key(start)]}, so the shortest way is ${steps(truth[key(start)])}.`;
  return (
    <Shell
      board={<GridBoard g={G8} blocked={s.blocked} numbers={shown} hot={over ? {} : hot} start={start} dest={dest} path={path}
        label={`A grid of 8 by 6 intersections with S at (0, 4) and D at (7, 4). ${s.blocked.length} intersections are blocked. The numbers have spread ${steps(s.n)} out from D.`}
        picks={s.n ? [] : all(G8).filter((p) => !same(p, start) && !same(p, dest))} onPick={pick} pickName="Add or remove a wall at" />}
      buttons={<div className="sim__buttons">
        <Btn onClick={() => { s.run = !s.run; s.t = WAVE_PACE; redraw(); }} disabled={over}>{s.run ? 'Pause' : 'Run'}</Btn>
        <Btn quiet onClick={() => { s.run = false; one(); }} disabled={over}>One step</Btn>
        <Btn quiet onClick={() => set({})}>Start over</Btn>
        <Btn quiet onClick={() => set({blocked: []})}>No walls</Btn>
        <Btn quiet onClick={() => set({blocked: BIG.blocked})}>The first wall</Btn>
      </div>}>
      <div className="gridSim__from">
        <div><span className="codeSim__head">Steps from D</span><strong>{s.n}</strong></div>
        <div><span className="codeSim__head">Numbered</span><strong>{`${Object.keys(shown).length} of ${48 - s.blocked.length}`}</strong></div>
      </div>
      <Say>{say}</Say>
    </Shell>
  );
}

/* ---------- the method, one step at a time ---------- */

const STEP_GRIDS = {
  plain: {
    '3 by 3': {g: G3, blocked: [[1, 1]], start: [0, 0], dest: [2, 2]},
    '4 by 4': {g: G4, blocked: [], start: [0, 0], dest: [3, 3]},
  },
  end: {
    'A wall': {g: G4, ...WALL},
    'No walls': {g: G4, blocked: [], start: [0, 0], dest: [3, 3]},
  },
  cost: {
    'One slow road': {g: G4, blocked: [], start: [0, 0], dest: [0, 3], slow: [[[0, 1], [0, 2], 5]]},
    'Two slow roads': {g: G4, blocked: [], start: [0, 0], dest: [3, 0], slow: [[[1, 0], [2, 0], 5], [[2, 0], [2, 1], 4]]},
  },
};
const RULES = {
  plain: ['Write 0 on D, and put D on the list.', 'Cross out the first one on the list. It is now the current intersection.', 'For each neighbor, skipping blocked or numbered ones: write one more, and add it to the end of the list.', 'Walk downhill from S.'],
};

export function StepSim({choose = ''}) {
  const grids = STEP_GRIDS[choose || 'plain'];
  const [s, redraw] = useSim(() => {
    const name = Object.keys(grids)[0];
    return {name, blocked: grids[name].blocked, take: 'front', costs: false, i: -1, run: false, t: 0};
  });
  const {g, start, dest, slow = []} = grids[s.name];
  const list = waveSteps({cols: g.cols, rows: g.rows, blocked: s.blocked, start, dest, take: s.take, costs: s.costs, slow, stop: choose === 'cost'})
    .filter((e) => e.kind !== 'end' || e.none);
  const over = s.i >= list.length - 1;
  const e = s.i >= 0 ? list[s.i] : null;
  const one = () => { if (s.i < list.length - 1) s.i += 1; if (s.i >= list.length - 1) s.run = false; redraw(); };
  useFrame((dt) => {
    if (!s.run) return;
    s.t += dt;
    if (s.t >= (e && e.kind === 'walk' ? 0.4 : 0.9)) { s.t = 0; one(); }
  });
  const set = (o) => { Object.assign(s, {i: -1, run: false, t: 0}, o); redraw(); };
  const pick = (p) => set({blocked: has(s.blocked, p) ? s.blocked.filter((q) => !same(p, q)) : [...s.blocked, p]});

  const rules = [...RULES.plain];
  if (s.take === 'end') rules[1] = 'Cross out the last one on the list. It is now the current intersection.';
  if (s.take === 'closest') rules[1] = 'Cross out the one with the smallest number. It is now the current intersection.';
  if (s.costs) {
    rules[2] = "For each open neighbor: work out current's number plus the cost of the road. If it has no number, or this is smaller, write it.";
    rules[3] = 'Walk from S: each road takes its own cost off the number.';
  } else if (choose === 'cost') rules[2] = 'For each neighbor, skipping blocked or numbered ones: write one more, and add it to the list.';
  const on = !e ? -1 : {ready: 0, take: 1, look: 2, walk: 3, stuck: 3}[e.kind] ?? -1;

  let say = choose ? 'Choose the rules. Then press One step or Run.' : 'Press One step. Before every press after that, say what comes next.';
  if (e) {
    const cur = e.current && fmtPos(e.current);
    const n = e.current && e.numbers[key(e.current)];
    if (e.kind === 'ready') say = `D, ${fmtPos(dest)}, is 0. It's the only one on the list.`;
    if (e.kind === 'take') say = choose === 'cost' && same(e.current, start) ? `S is crossed out with ${n}, so the wave can stop.` : `${cur} is the current intersection. It's a ${n}.`;
    if (e.kind === 'look') {
      const parts = [];
      const group = (ps) => ps.map((p) => `${fmtPos(p)} gets ${e.numbers[key(p)]}`).join(', ');
      if (e.fresh.length) parts.push(`${group(e.fresh)}.`);
      if (e.better.length) parts.push(`A cheaper way: ${group(e.better)}.`);
      say = parts.length ? parts.join(' ') : `${cur} has no neighbor that needs a number.`;
    }
    if (e.kind === 'end') say = "The list is all crossed out and S has no number. There's no path.";
    if (e.kind === 'walk') say = same(e.at, dest) ? `The path has ${steps(e.path.length)}.` : `Step to ${fmtPos(e.at)}, a ${e.numbers[key(e.at)]}.`;
    if (e.kind === 'stuck') say = `Stuck at ${fmtPos(e.at)}. It's a ${e.numbers[key(e.at)]}, and no road from it takes off the right amount.`;
  }
  const hot = {};
  if (e) { e.fresh.forEach((p) => { hot[key(p)] = 'fresh'; }); e.better.forEach((p) => { hot[key(p)] = 'better'; }); }
  const walked = e && (e.kind === 'walk' || e.kind === 'stuck') ? [start, ...e.path] : [];
  let verdict = null;
  if (over && e && e.kind === 'walk') {
    const best = numbersFrom({blocked: s.blocked, dest, cols: g.cols, rows: g.rows, slow, costs: choose === 'cost'})[key(start)];
    if (choose === 'cost') {
      const cost = e.path.reduce(([c, at], p) => [c + weightOf(at, p, slow), p], [0, start])[0];
      verdict = [cost === best, cost === best ? `Cost ${cost}, and no route is cheaper.` : `Cost ${cost}, but there is a route that costs ${best}.`];
    } else if (choose) verdict = [e.path.length === best, e.path.length === best ? `${best} is the fewest steps possible.` : `But it can be done in ${best}.`];
  }
  return (
    <Shell
      board={<GridBoard g={g} blocked={s.blocked} numbers={e ? e.numbers : {}} hot={hot} current={e && e.current} start={start} dest={dest} slow={slow} path={walked}
        label={`A ${g.cols} by ${g.rows} grid with S at ${fmtPos(start)} and D at ${fmtPos(dest)}. Blocked: ${s.blocked.length ? fmtList(s.blocked) : 'nothing'}. The numbers written so far spread out from D.`}
        picks={s.i < 0 ? all(g).filter((p) => !same(p, start) && !same(p, dest)) : []} onPick={pick} pickName="Block or unblock" />}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { s.run = false; one(); }} disabled={over}>One step</Btn>
          <Btn quiet onClick={() => { s.run = !s.run; s.t = 1; redraw(); }} disabled={over}>{s.run ? 'Pause' : 'Run'}</Btn>
          <Btn quiet onClick={() => set({})}>Start over</Btn>
        </div>
        {choose === 'end' && <Choice label="Take from:">
          <Btn quiet on={s.take === 'front'} onClick={() => set({take: 'front'})}>the front</Btn>
          <Btn quiet on={s.take === 'end'} onClick={() => set({take: 'end'})}>the end</Btn>
        </Choice>}
        {choose === 'cost' && <>
          <Choice label="Take:">
            <Btn quiet on={s.take === 'front'} onClick={() => set({take: 'front'})}>the oldest</Btn>
            <Btn quiet on={s.take === 'closest'} onClick={() => set({take: 'closest'})}>the closest</Btn>
          </Choice>
          <Choice label="Count:">
            <Btn quiet on={!s.costs} onClick={() => set({costs: false})}>steps</Btn>
            <Btn quiet on={s.costs} onClick={() => set({costs: true})}>costs, and keep the cheaper</Btn>
          </Choice>
        </>}
        <Choice label="Grid:">{Object.keys(grids).map((n) => <Btn quiet key={n} on={n === s.name} onClick={() => set({name: n, blocked: grids[n].blocked})}>{n}</Btn>)}</Choice>
        {s.i < 0 && <p className="sim__note">Click the grid to block or unblock an intersection.</p>}
      </>}>
      <ol className="gridSim__rules waveSim__rules">
        {rules.map((r, i) => <li key={i} className={on === i ? 'is-on' : ''}><strong>{['Get ready.', '1.', '2.', 'Then'][i]}</strong>{` ${i === 3 ? r[0].toLowerCase() + r.slice(1) : r}`}</li>)}
      </ol>
      <div className="codeSim__head">To-visit list</div>
      <ol className="waveSim__list" aria-label="The to-visit list">
        {(e ? e.list : []).map((b, i) => <li key={i} className={b.out ? 'is-out' : ''}>{fmtPos(b.at)}</li>)}
      </ol>
      <Say>{say}</Say>
      {verdict && <p className={'shapeSim__verdict' + (verdict[0] ? ' is-ok' : '')}>{verdict[1]}</p>}
    </Shell>
  );
}

/* ---------- 5-2: which of the four sides are neighbors? ---------- */

export function NeighborsSim({blocks = false}) {
  const [s, redraw] = useSim(() => ({pos: [0, 0], blocked: blocks ? [[1, 1]] : [], n: 0, run: false, t: 0, mode: 'pos'}));
  const sides = lookAround(s.pos, 4, 4, s.blocked);
  const shown = sides.slice(0, s.n);
  useFrame((dt) => {
    if (!s.run) return;
    s.t += dt;
    if (s.t < 0.6) return;
    s.t = 0;
    s.n += 1;
    if (s.n >= 4) s.run = false;
    redraw();
  });
  const pick = (p) => {
    if (s.mode === 'block') s.blocked = has(s.blocked, p) ? s.blocked.filter((q) => !same(p, q)) : [...s.blocked, p];
    else s.pos = p;
    s.n = 0;
    s.run = false;
    redraw();
  };
  const [cx, cy] = G4.px(s.pos);
  const good = shown.filter((d) => !d.why).map((d) => d.at);
  const say = s.n < 4 ? (s.run ? 'Checking...' : `Which neighbors does ${fmtPos(s.pos)} have? Say them, then check.`)
    : `${fmtPos(s.pos)} has ${good.length} ${good.length === 1 ? 'neighbor' : 'neighbors'}.`;
  return (
    <Shell
      board={<GridBoard g={G4} blocked={s.blocked}
        label={`A 4 by 4 grid. The current intersection is ${fmtPos(s.pos)}. Blocked: ${s.blocked.length ? fmtList(s.blocked) : 'nothing'}.`}
        tags={[]} picks={all(G4).filter((p) => !same(p, s.pos) && (s.mode === 'block' || !has(s.blocked, p)))} onPick={pick}
        pickName={s.mode === 'block' ? 'Block or unblock' : 'Go to'}>
        {shown.map((d) => {
          const [tx, ty] = [cx + (d.at[0] - s.pos[0]) * 46, cy - (d.at[1] - s.pos[1]) * 46];
          return (
            <g key={d.side}>
              <line x1={cx} y1={cy} x2={tx} y2={ty} className={'waveSim__arm' + (d.why ? ' is-no' : '')} />
              <circle cx={tx} cy={ty} r="8" className={'waveSim__armEnd' + (d.why ? ' is-no' : '')} />
            </g>
          );
        })}
        <circle cx={cx} cy={cy} r="17" className="waveSim__num is-current" />
      </GridBoard>}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { Object.assign(s, {n: 0, run: true, t: 0.4}); redraw(); }} disabled={s.run}>Check the four sides</Btn>
        </div>
        {blocks && <Choice label="A click on the grid:">
          <Btn quiet on={s.mode === 'pos'} onClick={() => { s.mode = 'pos'; redraw(); }}>moves there</Btn>
          <Btn quiet on={s.mode === 'block'} onClick={() => { s.mode = 'block'; redraw(); }}>blocks or unblocks it</Btn>
        </Choice>}
      </>}>
      <div className="codeSim__head">{`Current intersection: ${fmtPos(s.pos)}`}</div>
      <ol className="gridSim__rules">
        {sides.map((d, i) => (
          <li key={d.side} className={i === s.n - 1 && s.run ? 'is-on' : ''}>
            <span>{`${d.side} ${i < s.n ? fmtPos(d.at) : ''}`}</span>
            <strong>{i < s.n ? {off: 'off the grid', blocked: 'blocked', '': 'neighbor'}[d.why] : ''}</strong>
          </li>
        ))}
      </ol>
      <div className="codeSim__head">Its neighbors</div>
      <pre className="codeSim__shell waveSim__short">{fmtList(good)}</pre>
      <Say>{say}</Say>
    </Shell>
  );
}

/* ---------- 5-4: does this path pass? ---------- */

const PROPS = ['The first step is next to S.', 'The last step is D.', 'Every step is next to the one before it.', 'No step is blocked.', 'It has the number of steps you expect.'];
const CHECK_GRIDS = {
  'A wall': {...WALL, expect: 7},
  'No walls': {blocked: [], start: [0, 0], dest: [2, 2], expect: 4},
};

export function PathCheckSim() {
  const [s, redraw] = useSim(() => ({name: 'A wall', path: [], checked: false}));
  const {blocked, start, dest, expect} = CHECK_GRIDS[s.name];
  const set = (o) => { Object.assign(s, {checked: false}, o); redraw(); };
  const bad = badProperties(s.path, start, dest, blocked, expect);
  const fails = bad.map(([n]) => n);
  const tags = s.path.map((p, i) => [p, `${i + 1}`, 'stop']);
  let say = 'Click intersections in order. Any of them, even a blocked one.';
  if (s.path.length && !s.checked) say = 'Which properties will it fail? Decide, then check it.';
  return (
    <Shell
      board={<GridBoard g={G4} blocked={blocked} start={start} dest={dest} plan={[start, ...s.path]} tags={tags}
        label={`A 4 by 4 grid with S at ${fmtPos(start)} and D at ${fmtPos(dest)}. Blocked: ${blocked.length ? fmtList(blocked) : 'nothing'}. Your path: ${fmtList(s.path)}.`}
        picks={s.path.length < 9 ? all(G4).filter((p) => !same(p, start) && !has(s.path, p)) : []} onPick={(p) => set({path: [...s.path, p]})} pickName="Add" />}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { s.checked = true; redraw(); }} disabled={!s.path.length || s.checked}>Check it</Btn>
          <Btn quiet onClick={() => set({path: s.path.slice(0, -1)})} disabled={!s.path.length}>Undo</Btn>
          <Btn quiet onClick={() => set({path: []})}>Start over</Btn>
        </div>
        <Choice label="Grid:">{Object.keys(CHECK_GRIDS).map((n) => <Btn quiet key={n} on={n === s.name} onClick={() => set({name: n, path: []})}>{n}</Btn>)}</Choice>
      </>}>
      <pre className="codeSim__shell waveSim__short">{fmtList(s.path)}</pre>
      <ol className="gridSim__rules waveSim__props">
        {PROPS.map((t, i) => (
          <li key={t} className={!s.checked ? '' : fails.includes(i + 1) ? 'is-bad' : 'is-good'}>
            <span>{`${i + 1}. ${i === 4 ? `It has ${expect} steps, the number you expect.` : t}`}</span>
            <strong>{s.checked ? (fails.includes(i + 1) ? 'FAIL' : 'ok') : ''}</strong>
          </li>
        ))}
      </ol>
      {s.checked
        ? <p className={'shapeSim__verdict' + (bad.length ? '' : ' is-ok')}>{tight(bad.length ? `FAIL. ${bad.map(([, t]) => t).join(' ')}` : 'PASS. All five are true.')}</p>
        : <Say>{say}</Say>}
    </Shell>
  );
}
