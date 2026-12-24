/**
 * The arithmetic behind the Module 4 grid animations (GridSims.js), kept out
 * of the drawing so it can be checked against the lessons' own code.
 *
 * Course conventions: (x, y), (0, 0) bottom-left, North up the page, headings
 * 0 N, 1 E, 2 S, 3 W. A path leaves out the start and ends on the destination.
 */

export const N = 4;
export const LETTERS = ['N', 'E', 'S', 'W'];
export const NAMES = ['North', 'East', 'South', 'West'];
export const STOPS = [[2, 3], [1, 0], [3, 1], [2, 2], [0, 0]]; // DELIVERY_STOPS

export const same = (a, b) => a[0] === b[0] && a[1] === b[1];
export const fmtPos = ([x, y]) => `(${x}, ${y})`;
export const fmtList = (path) => `[${path.map(fmtPos).join(', ')}]`;

export const neighbors = ([x, y]) => [[x, y + 1], [x + 1, y], [x, y - 1], [x - 1, y]]
  .filter(([a, b]) => a >= 0 && b >= 0 && a < N && b < N);

// get_desired_heading(), four plain comparisons as in Lesson 4-4
export function headingTo([x, y], [nx, ny]) {
  if (ny > y) return 0;
  if (nx > x) return 1;
  if (ny < y) return 2;
  return 3;
}

export const change = ([x, y], [nx, ny]) => (
  ny > y ? 'y went up' : nx > x ? 'x went up' : ny < y ? 'y went down' : 'x went down');

// The planner's loops, one entry per look at the rule: either the step it
// takes, or the look that finds nothing left to do.
const LOOPS = [
  {name: 'east', axis: 0, by: 1},
  {name: 'west', axis: 0, by: -1},
  {name: 'north', axis: 1, by: 1},
  {name: 'south', axis: 1, by: -1},
];
export const loopsFor = (which) => LOOPS.filter((l) => which.includes(l.name));

export function planSteps(start, destination, which) {
  const at = [...start];
  const path = [];
  const out = [];
  loopsFor(which).forEach((l, i) => {
    const more = () => (l.by > 0 ? at[l.axis] < destination[l.axis] : at[l.axis] > destination[l.axis]);
    while (more()) {
      const was = at[l.axis];
      at[l.axis] += l.by;
      path.push([...at]);
      out.push({loop: i, took: true, was, at: [...at], path: [...path]});
    }
    out.push({loop: i, took: false, was: at[l.axis], at: [...at], path: [...path]});
  });
  return out;
}

export function planPath(start, destination, which = ['east', 'west', 'north', 'south']) {
  const s = planSteps(start, destination, which);
  return s[s.length - 1].path;
}

/**
 * Every line test_delivery() prints, with what the robot does for it.
 * stub: Lesson 4-4's turn_to(), which prints one "turning: from" line.
 */
export function deliveryLines(stops, {stub = false, start = [0, 0], heading = 0} = {}) {
  let pos = start;
  let h = heading;
  const out = [];
  const add = (text, leg, more = {}) => out.push({text, leg, pos, h, ...more});
  stops.forEach((stop, leg) => {
    const path = planPath(pos, stop);
    add(`computing path from: ${fmtPos(pos)} to: ${fmtPos(stop)}`, leg);
    add(fmtList(path), leg, {path});
    path.forEach((next) => {
      const want = headingTo(pos, next);
      add(`moving: from ${fmtPos(pos)} to: ${fmtPos(next)} heading: ${LETTERS[want]}`, leg, {next});
      if (stub) {
        const from = h;
        const turns = (want - h + 4) % 4;
        h = want;
        add(`turning: from ${LETTERS[from]} to: ${LETTERS[want]}`, leg, {next, turns});
      }
      while (h !== want) {
        h = (h + 1) % 4;
        add('turning clockwise', leg, {next, turns: 1});
      }
      const from = pos;
      pos = next;
      add('tracking to intersection', leg, {from});
    });
    add(`new position: ${fmtPos(pos)} heading: ${LETTERS[h]}`, leg);
  });
  return out;
}
