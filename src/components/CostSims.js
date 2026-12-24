import React from 'react';
import {useFrame} from './TurnSims';
import {Btn, Shell, tight, useSim} from './GridSims';
import {same, fmtPos, fmtList, headingTo} from './gridCore';
import {key, neighborsOf, weightOf, pathCost, numbersFrom} from './waveCore';
import {grid, GridBoard, winding} from './WaveSims';

/**
 * Module 6's own animations. The cost wave itself is <StepSim choose="cost" />.
 *
 *   <RaceSim />                 6-0: two robots, two routes, one slow road
 *   <RaceSim slider />          6-1: how slow does the road have to be?
 *   <RaceSim planners slider /> 6-4: the same race, named after the planners
 *   <CostSim />                 6-2: click out a route and add up its cost
 */

const G = grid(4);
const D = [0, 3];
const START = [0, 0];
const ROUTES = [
  [[0, 1], [0, 2], [0, 3]],
  [[1, 0], [1, 1], [1, 2], [0, 2], [0, 3]],
];
const slowRoad = (w) => [[[0, 1], [0, 2], w]];
const BLOCK = 0.7; // seconds on screen for one ordinary block

// Where is the robot on its route after `t` blocks' worth of time?
function along(route, slow, t) {
  let at = START;
  let left = t;
  const done = [START];
  for (const p of route) {
    const w = weightOf(at, p, slow);
    if (left < w) {
      const f = left / w;
      const [ax, ay] = G.px(at);
      const [bx, by] = G.px(p);
      const isSlow = pathIsSlow(at, p);
      return {xy: isSlow ? winding(G, at, p, f) : [ax + (bx - ax) * f, ay + (by - ay) * f], h: headingTo(at, p), done};
    }
    left -= w;
    at = p;
    done.push(p);
  }
  return {xy: G.px(at), h: headingTo(route[route.length - 2], at), done, home: true};
}
const pathIsSlow = (a, b) => (key(a) === '0,1' && key(b) === '0,2') || (key(a) === '0,2' && key(b) === '0,1');

export function RaceSim({slider = false, planners = false}) {
  const [s, redraw] = useSim(() => ({w: 5, t: 0, run: false}));
  const slow = slowRoad(s.w);
  const costs = ROUTES.map((r) => pathCost(START, r, slow));
  const most = Math.max(...costs);
  const over = s.t >= most;
  useFrame((dt) => {
    if (!s.run) return;
    s.t = Math.min(most, s.t + dt / BLOCK);
    if (s.t >= most) s.run = false;
    redraw();
  });
  const set = (o) => { Object.assign(s, {t: 0, run: false}, o); redraw(); };
  const names = planners ? ['BFS', 'Dijkstra'] : ['Robot A', 'Robot B'];
  const bots = ROUTES.map((r) => along(r, slow, s.t));
  let say = 'Which robot gets to D first? Decide, then press Go.';
  if (s.t > 0) say = 'Watch what happens on the winding road.';
  if (over) say = costs[0] === costs[1] ? 'A tie.' : `${names[costs[0] < costs[1] ? 0 : 1]} got there first.`;
  return (
    <Shell
      board={<GridBoard g={G} start={START} dest={D} slow={slow}
        label={`A 4 by 4 grid. The road from (0, 1) to (0, 2) winds back and forth and takes as long as ${s.w} ordinary blocks. ${names[0]} drives straight up the left side. ${names[1]} goes around through x = 1.`}>
        {bots.map(({xy, done}, i) => (
          <polyline key={i} points={[...done.map(G.px), xy].map((p) => p.join(',')).join(' ')} className={`waveSim__race is-${i}`} />
        ))}
        {bots.map(({xy}, i) => (
          <g key={i} transform={`translate(${xy[0] + (i ? 9 : -9)} ${xy[1]})`}>
            <circle r="15" className={`waveSim__bot is-${i}`} />
            <text y="5.5" textAnchor="middle" className="waveSim__botText">{planners ? names[i][0] : 'AB'[i]}</text>
          </g>
        ))}
      </GridBoard>}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { if (over) s.t = 0; s.run = !s.run; redraw(); }}>{s.run ? 'Pause' : over ? 'Go again' : 'Go'}</Btn>
          <Btn quiet onClick={() => set({})}>Start over</Btn>
        </div>
        {slider && (
          <label className="sim__slider">
            <span>{'The winding road takes as long as '}<strong>{s.w}</strong>{s.w === 1 ? ' block' : ' blocks'}</span>
            <input type="range" min="1" max="8" value={s.w} onChange={(ev) => set({w: Number(ev.target.value)})} />
          </label>
        )}
      </>}>
      {names.map((n, i) => (
        <div key={n} className="gridSim__from">
          <div><span className="codeSim__head">{`${n}: steps`}</span><strong>{ROUTES[i].length}</strong></div>
          <div><span className="codeSim__head">{`time, in blocks${s.t >= costs[i] ? ', arrived' : ''}`}</span><strong>{Math.min(s.t, costs[i]).toFixed(1)}</strong></div>
        </div>
      ))}
      <p className="gridSim__say" aria-live="polite">{tight(say)}</p>
    </Shell>
  );
}

/* ---------- 6-2: add up a route ---------- */

const TRIPS = {
  'One slow road': {start: [0, 0], dest: [0, 3], slow: slowRoad(5)},
  'The way back': {start: [0, 3], dest: [0, 0], slow: slowRoad(5)},
  'Two slow roads': {start: [0, 0], dest: [3, 0], slow: [[[1, 0], [2, 0], 5], [[2, 0], [2, 1], 4]]},
};

export function CostSim() {
  const [s, redraw] = useSim(() => ({name: 'One slow road', path: []}));
  const {start, dest, slow} = TRIPS[s.name];
  const end = s.path.length ? s.path[s.path.length - 1] : start;
  const set = (o) => { Object.assign(s, o); redraw(); };
  const costs = s.path.map((p, i) => weightOf(i ? s.path[i - 1] : start, p, slow));
  const total = costs.reduce((a, b) => a + b, 0);
  const best = numbersFrom({dest, slow, costs: true})[key(start)];
  const there = same(end, dest);
  let say = 'Click the next intersection on your route.';
  if (there) say = total === best ? 'No route is cheaper than this one.' : 'There is a cheaper route.';
  const tags = slow.map(([a, b, w]) => {
    const [ax, ay] = G.px(a);
    const [bx, by] = G.px(b);
    return [(ax + bx) / 2, (ay + by) / 2, w];
  });
  return (
    <Shell
      board={<GridBoard g={G} start={start} dest={dest} slow={slow} plan={[start, ...s.path]}
        label={`A 4 by 4 grid with S at ${fmtPos(start)} and D at ${fmtPos(dest)}. ${slow.map(([a, b, w]) => `The road between ${fmtPos(a)} and ${fmtPos(b)} costs ${w}`).join('. ')}. Every other road costs 1.`}
        picks={there ? [] : neighborsOf(end, 4, 4, [])} onPick={(p) => set({path: [...s.path, p]})} pickName="Go to">
        {tags.map(([x, y, w]) => (
          <g key={`${x},${y}`}><circle cx={x} cy={y} r="13" className="waveSim__weight" /><text x={x} y={y + 5.5} textAnchor="middle" className="waveSim__weightText">{w}</text></g>
        ))}
      </GridBoard>}
      buttons={<>
        <div className="sim__buttons">
          <Btn quiet onClick={() => set({path: s.path.slice(0, -1)})} disabled={!s.path.length}>Undo</Btn>
          <Btn quiet onClick={() => set({path: []})}>Start over</Btn>
        </div>
        <div className="codeSim__choice">
          <span className="codeSim__choiceLabel">Trip:</span>
          {Object.keys(TRIPS).map((n) => <Btn quiet key={n} on={n === s.name} onClick={() => set({name: n, path: []})}>{n}</Btn>)}
        </div>
      </>}>
      <pre className="codeSim__shell waveSim__short">{fmtList(s.path)}</pre>
      <div className="gridSim__from">
        <div><span className="codeSim__head">steps</span><strong>{s.path.length}</strong></div>
        <div><span className="codeSim__head">cost</span><strong>{total}</strong></div>
      </div>
      <div className="waveSim__sum">{costs.length ? `${costs.join(' + ')} = ${total}` : '\u00a0'}</div>
      <p className="gridSim__say" aria-live="polite">{tight(say)}</p>
    </Shell>
  );
}
