/**
 * The programs behind <CodeRunSim /> (CodeRunSims.js): short Python programs
 * that run one line at a time beside a robot. Plain JavaScript with no React,
 * so it can be tested on its own.
 *
 * Each program has
 *   options   the choices the student can make, with their starting values
 *   lines(o)  the Python shown on screen, for those choices
 *   run(o)    a generator that does what that Python does. Every step names the
 *             line that is running and, if there is any, the new value of a
 *             variable, a move for the robot, text printed, and a short note.
 *
 * A step: {line, vars?, move?: {cm} | {deg}, print?, note}
 * The robot starts at (0, 0) facing right; degrees are counterclockwise, as in
 * drivetrain.turn(). To add a program, add an entry here; the component and the
 * tests need no change.
 */

const straight = (line, cm) => ({line, move: {cm}, note: cm === 0 ? 'drives 0 cm, so nothing moves' : `drives ${cm} cm`});
const turn = (line, deg) => ({line, move: {deg}, note: `turns ${deg} degrees`});

// Python's for line. It runs once per pass, and once more to find nothing left.
function* forRange(line, name, n, body) {
  for (let i = 0; i < n; i++) {
    yield {line, vars: {[name]: i}, note: `${name} is ${i}`};
    yield* body(i);
  }
  yield {line, note: 'no numbers left, so the loop is over'};
}

export const PROGRAMS = {
  // How many times, and how far to turn.
  loop: {
    options: {
      count: {label: 'range', min: 1, max: 8, start: 4, kind: 'slider'},
      deg: {label: 'turn', choices: [60, 72, 90, 120], start: 90},
    },
    lines: (o) => [`for side in range(${o.count}):`, '    drivetrain.straight(20)', `    drivetrain.turn(${o.deg})`],
    *run(o) {
      yield* forRange(0, 'side', o.count, function* () { yield straight(1, 20); yield turn(2, o.deg); });
    },
  },

  // What indentation decides: the first 1, 2 or 3 lines are inside the loop.
  indent: {
    options: {
      inside: {label: 'Indent', choices: [1, 2, 3], names: ['1 line', '2 lines', '3 lines'], start: 3},
    },
    lines: (o) => ['for side in range(4):', ...['drivetrain.straight(20)', 'drivetrain.turn(90)', 'print("beep")']
      .map((l, n) => (n < o.inside ? '    ' : '') + l)],
    *run(o) {
      const body = [straight(1, 20), turn(2, 90), {line: 3, print: 'beep', note: 'prints beep'}];
      yield* forRange(0, 'side', 4, function* () { yield* body.slice(0, o.inside); });
      yield* body.slice(o.inside);
    },
  },

  // The counter, and three ways to print it.
  counter: {
    options: {
      say: {
        label: 'The print line',
        choices: ['i', 'comma', 'f'],
        names: ['print(i)', 'with a comma', 'f-string'],
        start: 'i',
      },
    },
    lines: (o) => [
      'for i in range(4):',
      {i: '    print(i)', comma: '    print("Side", i + 1, "of 4")', f: '    print(f"Side {i + 1} of 4")'}[o.say],
      '    drivetrain.straight(20)',
      '    drivetrain.turn(90)',
    ],
    *run(o) {
      yield* forRange(0, 'i', 4, function* (i) {
        const text = o.say === 'i' ? `${i}` : `Side ${i + 1} of 4`;
        yield {line: 1, print: text, note: `prints ${text}`};
        yield straight(2, 20);
        yield turn(3, 90);
      });
    },
  },

  // The counter changes the move.
  grow: {
    options: {
      cm: {
        label: 'straight',
        choices: ['20', 'i * 10', '10 + i * 5'],
        names: ['20', 'i * 10', '10 + i * 5'],
        start: '20',
      },
    },
    lines: (o) => ['for i in range(8):', `    drivetrain.straight(${o.cm})`, '    drivetrain.turn(90)'],
    *run(o) {
      const far = {'20': () => 20, 'i * 10': (i) => i * 10, '10 + i * 5': (i) => 10 + i * 5}[o.cm];
      yield* forRange(0, 'i', 8, function* (i) { yield straight(1, far(i)); yield turn(2, 90); });
    },
  },

  // A loop inside a loop.
  nested: {
    options: {
      count: {label: 'squares', min: 1, max: 8, start: 2, kind: 'slider'},
    },
    lines: (o) => [
      `for square in range(${o.count}):`,
      '    for side in range(4):',
      '        drivetrain.straight(20)',
      '        drivetrain.turn(90)',
      '    drivetrain.turn(45)',
    ],
    *run(o) {
      yield* forRange(0, 'square', o.count, function* () {
        yield* forRange(1, 'side', 4, function* () { yield straight(2, 20); yield turn(3, 90); });
        yield turn(4, 45);
      });
    },
  },
};

export const startOptions = (name) => Object.fromEntries(Object.entries(PROGRAMS[name].options).map(([k, v]) => [k, v.start]));

// Run a program to the end without drawing it: the path, for fitting the view,
// and everything printed.
export function wholeRun(name, o) {
  let [x, y, h] = [0, 0, 0];
  const points = [[0, 0]];
  const printed = [];
  let steps = 0;
  for (const s of PROGRAMS[name].run(o)) {
    steps += 1;
    if (s.print !== undefined) printed.push(s.print);
    if (s.move && s.move.cm) {
      x += s.move.cm * Math.cos((h * Math.PI) / 180);
      y -= s.move.cm * Math.sin((h * Math.PI) / 180);
      points.push([x, y]);
    }
    if (s.move && s.move.deg) h += s.move.deg;
  }
  return {points, printed, steps, heading: h};
}

/* ---------- Running it on screen ---------- */

export const PACE = {line: 0.55, cmPerS: 32, degPerS: 150, fast: 5};

export const freshRun = (name, o) => ({
  gen: PROGRAMS[name].run(o), step: null, left: 0, wait: 0,
  x: 0, y: 0, h: 0, trail: [[0, 0]], vars: {}, printed: [], line: -1, note: '', done: false,
});

// Start the next line. Returns false when the program is over.
export function nextLine(w) {
  if (w.done) return false;
  const {value: s, done} = w.gen.next();
  if (done) { w.done = true; w.step = null; w.line = -1; w.note = 'the program is over'; return false; }
  w.step = s;
  w.line = s.line;
  w.note = s.note;
  w.wait = PACE.line;
  if (s.vars) Object.assign(w.vars, s.vars);
  if (s.print !== undefined) w.printed.push(s.print);
  w.left = s.move ? (s.move.cm ?? s.move.deg) : 0;
  if (s.move && s.move.cm) w.trail.push([w.x, w.y]);
  return true;
}

// Carry on with the line that is running for dt seconds. Returns true once it's finished.
export function advance(w, dt) {
  const s = w.step;
  if (!s) return true;
  w.wait -= dt;
  if (w.left !== 0) {
    const isCm = s.move.cm !== undefined;
    const most = (isCm ? PACE.cmPerS : PACE.degPerS) * dt;
    const d = Math.sign(w.left) * Math.min(Math.abs(w.left), most);
    w.left -= d;
    if (isCm) {
      w.x += d * Math.cos((w.h * Math.PI) / 180);
      w.y -= d * Math.sin((w.h * Math.PI) / 180);
      w.trail[w.trail.length - 1] = [w.x, w.y];
    } else w.h += d;
  }
  if (w.left === 0 && w.wait <= 0) { w.step = null; return true; }
  return false;
}
