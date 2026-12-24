import React from 'react';
import {useFrame, ease} from './TurnSims';
import {Btn, Shell, useSim} from './GridSims';
import {same, fmtList} from './gridCore';
import {has, detectRun} from './waveCore';
import {grid, GridBoard} from './WaveSims';

/**
 * <DetectSim mode="once" />   5-5: look before each block; plan again once, then stop
 * <DetectSim mode="until" />  5-6: keep planning until it arrives, then run again
 *                             with what it found
 * <DetectSim mode="stops" />  5-7: the capstone's four stops
 *
 * The student puts the boxes down. The robot doesn't know about them until its
 * rangefinder sees one. The lines beside the board are what the lesson's program
 * prints, in order, and detectRun() in waveCore.js works them out.
 */

const G = grid(4);
const MODES = {
  once: {boxes: [[2, 0]], stops: [[3, 3]]},
  until: {boxes: [[2, 0], [2, 2], [3, 1]], stops: [[3, 3]]},
  stops: {boxes: [[1, 0], [2, 2], [3, 1]], stops: [[1, 3], [3, 3], [3, 0], [0, 0]]},
};
const START = [0, 0];
const TIME = {plan: 0.8, look: 0.55, mark: 0.8, drive: 0.75, done: 0.25};
const timeFor = (e) => (e.doing === 'face' ? 0.12 + 0.4 * e.turns : TIME[e.doing]);
const PARTS = [['plan', 'Plan a path'], ['face', 'Face the next intersection'], ['look', 'Look'], ['mark', 'Blocked: add it to the list'], ['drive', 'Clear: drive there']];

export function DetectSim({mode = 'until'}) {
  const M = MODES[mode];
  const fresh = (o) => ({known: [], i: -1, run: false, busy: false, t: 0, ...o});
  const [s, redraw] = useSim(() => ({boxes: M.boxes, runs: [], ...fresh()}));
  const log = React.useRef(null);
  const events = detectRun({mode, boxes: s.boxes, known: s.known, stops: M.stops});
  const over = s.i >= events.length - 1 && !s.busy;
  const e = s.i >= 0 ? events[s.i] : null;

  const next = () => { if (s.i < events.length - 1) { s.i += 1; s.t = 0; s.busy = true; } };
  useFrame((dt) => {
    if (!s.busy) return;
    s.t += dt;
    if (s.t >= timeFor(events[s.i])) {
      s.busy = false;
      if (s.run) next();
      if (!s.busy) s.run = false;
      if (s.i >= events.length - 1 && !s.busy && mode !== 'once') {
        const z = events[events.length - 1];
        s.runs = [...s.runs, {knew: s.known.length, steps: z.steps, reroutes: z.reroutes, lost: z.lost}];
      }
    }
    redraw();
  });
  React.useEffect(() => { if (log.current) log.current.scrollTop = log.current.scrollHeight; }, [s.i]);

  const set = (o) => { Object.assign(s, o); redraw(); };
  const pick = (p) => set({boxes: has(s.boxes, p) ? s.boxes.filter((q) => !same(p, q)) : [...s.boxes, p]});
  const blocked = e ? e.blocked : s.known;

  const k = e && s.busy ? ease(Math.min(1, s.t / timeFor(e))) : 1;
  let at = G.px(e ? e.pos : START);
  if (e && e.from) {
    const [ax, ay] = G.px(e.from);
    at = [ax + (at[0] - ax) * k, ay + (at[1] - ay) * k];
  }
  const angle = e ? e.h * 90 - (e.turns || 0) * 90 * (1 - k) : 0;
  const seen = events.slice(0, s.i + 1);
  const leg = e ? e.leg : 0;
  const trail = [START, ...seen.filter((q) => q.from).map((q) => q.pos)];
  if (e && e.from && s.busy) trail.pop();
  const rest = e && e.doing !== 'done' ? e.path.slice(e.path.findIndex((p) => same(p, e.pos)) + 1) : [];
  const lines = seen.filter((q) => q.text);
  const [rx, ry] = at;
  const beam = e && e.doing === 'look' ? G.px(e.next) : null;
  const picks = s.i < 0 ? Array.from({length: 16}, (_, n) => [n % 4, Math.floor(n / 4)]).filter((p) => !same(p, START) && !has(M.stops, p)) : [];

  return (
    <Shell
      board={<GridBoard g={G} blocked={blocked} boxes={s.boxes.filter((p) => !has(blocked, p))}
        dest={mode === 'stops' ? null : M.stops[0]} tags={mode === 'stops' ? M.stops.map((p, i) => [p, `${i + 1}`, i === leg && e ? 'dest' : 'stop']) : []}
        path={trail} plan={rest.length ? [e.pos, ...rest] : []} robot={at} angle={angle}
        label={`A 4 by 4 grid with the robot and ${s.boxes.length} boxes, on ${fmtList(s.boxes)}. The robot's list of blocked intersections: ${blocked.length ? fmtList(blocked) : 'empty'}.`}
        picks={picks} onPick={pick} pickName="Put down or take away a box at">
        {beam && <line x1={rx} y1={ry} x2={rx + (beam[0] - rx) * (e.sees ? 0.72 : 1)} y2={ry + (beam[1] - ry) * (e.sees ? 0.72 : 1)} className={'waveSim__beam' + (e.sees ? ' is-hit' : '')} />}
      </GridBoard>}
      buttons={<>
        <div className="sim__buttons">
          <Btn onClick={() => { s.run = !s.run; if (s.run && !s.busy) next(); redraw(); }} disabled={over}>{s.run ? 'Pause' : 'Run'}</Btn>
          <Btn quiet onClick={() => { s.run = false; if (!s.busy) next(); redraw(); }} disabled={over}>One step</Btn>
          {mode !== 'once' && <Btn onClick={() => set(fresh({known: e.blocked}))} disabled={!over}>Run again with this list</Btn>}
          <Btn quiet onClick={() => set({...fresh(), runs: []})}>{mode === 'once' ? 'Start over' : 'Start over, empty list'}</Btn>
        </div>
        {s.i < 0 && <p className="sim__note">Click the grid to put down boxes or take them away. The robot can't see this map.</p>}
      </>}>
      <ol className="gridSim__rules waveSim__parts">
        {PARTS.map(([name, t]) => <li key={name} className={e && e.doing === name ? 'is-on' : ''}>{t}</li>)}
      </ol>
      <pre className="codeSim__shell gridSim__log waveSim__log" ref={log} tabIndex={0} aria-label="What the program prints">
        {lines.map((q, i) => <span key={i} className={q === e ? 'is-on' : ''}>{`${q.text}\n`}</span>)}
      </pre>
      <div className="codeSim__vars">
        <span className="codeSim__var"><span>BLOCKED</span><strong>{fmtList(blocked)}</strong></span>
        {mode !== 'once' && <span className="codeSim__var"><span>steps</span><strong>{e ? e.steps : 0}</strong></span>}
        {mode !== 'once' && <span className="codeSim__var"><span>reroutes</span><strong>{e ? e.reroutes : 0}</strong></span>}
      </div>
      {s.runs.length > 0 && (
        <ol className="waveSim__runs">
          {s.runs.map((q, i) => <li key={i}>{`Run ${i + 1}: knew ${q.knew}, ${q.steps} steps, ${q.reroutes} ${q.reroutes === 1 ? 'reroute' : 'reroutes'}${q.lost ? ', no path' : ''}`}</li>)}
        </ol>
      )}
    </Shell>
  );
}

