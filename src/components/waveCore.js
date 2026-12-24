/**
 * The arithmetic behind the Module 5 and 6 animations (WaveSims.js,
 * ObstacleSims.js, CostSims.js), kept out of the drawing so it can be checked
 * against the lessons' own Python.
 *
 * Course conventions: (x, y), (0, 0) bottom-left, neighbors in the order left,
 * right, down, up, numbers written out from the destination, and a path that
 * leaves out the start.
 */
import {fmtPos, fmtList, headingTo, LETTERS} from './gridCore.js';

export const key = (p) => p.join();
export const has = (list, p) => list.some((q) => key(q) === key(p));

const SIDES = [['left', -1, 0], ['right', 1, 0], ['down', 0, -1], ['up', 0, 1]];

// The four places next to p, each with what is there.
export const lookAround = ([x, y], cols, rows, blocked = []) => SIDES.map(([side, dx, dy]) => {
  const at = [x + dx, y + dy];
  const off = at[0] < 0 || at[1] < 0 || at[0] >= cols || at[1] >= rows;
  return {side, at, why: off ? 'off' : has(blocked, at) ? 'blocked' : ''};
});

export const neighborsOf = (p, cols, rows, blocked) => lookAround(p, cols, rows, blocked).filter((s) => !s.why).map((s) => s.at);

export function weightOf(a, b, slow = []) {
  for (const [p, q, cost] of slow) {
    if ((key(a) === key(p) && key(b) === key(q)) || (key(a) === key(q) && key(b) === key(p))) return cost;
  }
  return 1;
}

export const pathCost = (start, path, slow) => path.reduce(([sum, at], p) => [sum + weightOf(at, p, slow), p], [0, start])[0];

/**
 * The method, one step at a time, as a list of snapshots.
 *   take   'front' (BFS), 'end' (pop() with no index) or 'closest' (Dijkstra)
 *   costs  false: a neighbor gets one more, once. true: it gets the weight more,
 *          and a cheaper number replaces the one it had.
 *   stop   true to stop when the start comes off the list
 * Every snapshot has numbers {key: n}, list (every intersection ever written on
 * it, with `out` for the ones crossed off), current, and what it is:
 *   ready, take, look (fresh and better: what got a number), end, walk, stuck
 */
export function waveSteps({cols = 4, rows = 4, blocked = [], start, dest, take = 'front', costs = false, slow = [], stop = false}) {
  const out = [];
  const numbers = {};
  const boxes = [];
  let current = null;
  const snap = (kind, more = {}) => out.push({
    kind, current, numbers: {...numbers}, list: boxes.map((b) => ({...b})), fresh: [], better: [], path: [], ...more,
  });
  const waiting = () => boxes.filter((b) => !b.out);
  if (!has(blocked, dest)) {
    numbers[key(dest)] = 0;
    boxes.push({at: dest, out: false});
  }
  snap('ready');
  while (waiting().length) {
    const w = waiting();
    let pick = take === 'end' ? w[w.length - 1] : w[0];
    if (take === 'closest') for (const b of w) if (numbers[key(b.at)] < numbers[key(pick.at)]) pick = b;
    pick.out = true;
    current = pick.at;
    snap('take');
    if (stop && key(current) === key(start)) break;
    const fresh = [];
    const better = [];
    for (const n of neighborsOf(current, cols, rows, blocked)) {
      const v = numbers[key(current)] + (costs ? weightOf(current, n, slow) : 1);
      const old = numbers[key(n)];
      if (old === undefined) fresh.push(n);
      else if (costs && v < old) better.push(n);
      else continue;
      numbers[key(n)] = v;
      if (!has(waiting().map((b) => b.at), n)) boxes.push({at: n, out: false});
    }
    snap('look', {fresh, better});
  }
  current = null;
  if (numbers[key(start)] === undefined) { snap('end', {none: true}); return out; }
  snap('end');
  const path = [];
  let at = start;
  while (key(at) !== key(dest)) {
    const next = neighborsOf(at, cols, rows, blocked).find((n) => numbers[key(n)] !== undefined
      && numbers[key(n)] === numbers[key(at)] - (costs ? weightOf(at, n, slow) : 1));
    if (!next) { snap('stuck', {path: [...path], at}); return out; }
    at = next;
    path.push(at);
    snap('walk', {path: [...path], at});
  }
  return out;
}

const lastOf = (steps) => steps[steps.length - 1];

// bfs_distances() and compute_bfs_path(), or with `costs` the Dijkstra pair.
export const numbersFrom = (o) => lastOf(waveSteps({...o, start: [-1, -1]})).numbers;
export const pathFor = (o) => {
  const s = lastOf(waveSteps({stop: true, ...o}));
  return s.none || s.kind === 'stuck' ? [] : s.path;
};

// check_path() from Lesson 5-4, plus the step count: which of the five fail?
export function badProperties(path, start, dest, blocked, expected) {
  const next = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) === 1;
  const bad = [];
  if (path.length) {
    if (!next(start, path[0])) bad.push([1, `The first step, ${fmtPos(path[0])}, is not next to S.`]);
    if (key(lastOf(path)) !== key(dest)) bad.push([2, `The last step is ${fmtPos(lastOf(path))}, not D.`]);
    const gap = path.findIndex((p, i) => i > 0 && !next(path[i - 1], p));
    if (gap > 0) bad.push([3, `${fmtPos(path[gap])} is not next to ${fmtPos(path[gap - 1])}.`]);
    const hit = path.find((p) => has(blocked, p));
    if (hit) bad.push([4, `It drives through ${fmtPos(hit)}, which is blocked.`]);
  }
  if (path.length !== expected) bad.push([5, `Expected ${expected} steps, got ${path.length}.`]);
  return bad;
}

/**
 * Lesson 5-5's test_detect_once() (mode 'once'), 5-6's test_navigate() ('until')
 * and 5-7's test_capstone() ('stops'), as a list of what the robot does and
 * what is printed. `boxes` are really there; `known` is what BLOCKED starts as.
 */
export function detectRun({mode = 'until', boxes = [], known = [], stops = [[3, 3]], start = [0, 0], cols = 4, rows = 4}) {
  const blocked = known.map((p) => [...p]);
  const out = [];
  let pos = start;
  let h = 0;
  let steps = 0;
  let reroutes = 0;
  let leg = 0;
  let path = [];
  const add = (doing, text, more = {}) => out.push({doing, text, pos, h, leg, steps, reroutes, blocked: blocked.map((p) => [...p]), path, ...more});
  const plan = (to) => pathFor({cols, rows, blocked, start: pos, dest: to});
  const sees = (p) => has(boxes, p);
  const face = (next) => {
    const want = headingTo(pos, next);
    const turns = (want - h + 4) % 4;
    h = want;
    add('face', null, {turns, next});
  };
  if (mode === 'once') {
    const dest = stops[0];
    path = plan(dest);
    add('plan', `Planned path: ${fmtList(path)}`);
    for (const next of path) {
      face(next);
      add('look', `At ${fmtPos(pos)} facing ${LETTERS[h]} - ahead: ${sees(next) ? '8.0' : '50.0'} cm`, {next, sees: sees(next)});
      if (sees(next)) {
        if (!has(blocked, next)) blocked.push(next);
        reroutes += 1;
        add('mark', `Obstacle at ${fmtPos(next)} ! Rerouting...`, {next});
        path = plan(dest);
        add('plan', `New path: ${fmtList(path)}`);
        break;
      }
      const from = pos;
      pos = next;
      steps += 1;
      add('drive', `Drove to ${fmtPos(pos)}`, {from});
    }
    add('done', `All known obstacles: ${fmtList(blocked)}`);
    return out;
  }
  path = plan(stops[0]);
  add('plan', `${mode === 'stops' ? 'Planned path for leg 1' : 'Planned path'}: ${fmtList(path)}`);
  let lost = false;
  stops.forEach((dest, i) => {
    leg = i;
    if (mode === 'stops') add('plan', `--- Leg ${i + 1} : Heading to ${fmtPos(dest)} ---`);
    for (let arrived = false; !arrived;) {
      path = plan(dest);
      add('plan', `  Path from ${fmtPos(pos)} : ${fmtList(path)}`);
      if (!path.length && key(pos) !== key(dest)) { add('plan', `No path to ${fmtPos(dest)} !`); lost = true; break; }
      arrived = true;
      for (const next of path) {
        face(next);
        add('look', null, {next, sees: sees(next)});
        if (sees(next)) {
          blocked.push(next);
          reroutes += 1;
          add('mark', `  OBSTACLE at ${fmtPos(next)} ! Rerouting...`, {next});
          arrived = false;
          break;
        }
        const from = pos;
        pos = next;
        steps += 1;
        add('drive', null, {from});
      }
    }
    if (mode === 'stops') add('plan', `  Now at ${fmtPos(pos)}`);
  });
  if (mode === 'stops') {
    add('done', '=== FINAL REPORT ===');
    add('done', `Total steps: ${steps}`);
    add('done', `Total reroutes: ${reroutes}`);
    add('done', `Obstacles discovered: ${fmtList(blocked)}`, {lost});
  } else {
    add('done', `Now at: ${fmtPos(pos)} facing ${LETTERS[h]}`);
    add('done', `Steps: ${steps}  Reroutes: ${reroutes}`);
    add('done', `All known obstacles: ${fmtList(blocked)}`, {lost});
  }
  return out;
}
