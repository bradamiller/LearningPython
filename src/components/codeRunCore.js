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
 * A step: {line, vars?, move?: {cm} | {deg}, print?, note} and, when needed,
 *   hold      true while the program waits for the robot's button
 *   waiting   the lines whose function call hasn't finished yet
 *   enter     {name, vars}: a function starts, with its own variables
 *   local     new values for the variables of the function that is running
 *   leave     the function is over, so its variables are gone
 *   calc      what the processor works out first, one stage at a time
 *   reads     the variables it looks up to do that
 *   error     the message Python stops with
 *
 * A program can also have
 *   blocks(o)  the same program in Blockly: one row for each line, or null
 *   view       'pairs' (blocks beside Python), 'blocks' (blocks only), 'memory'
 *              (boxes in place of the robot), or 'shell' (the shell only)
 *
 * The robot starts at (0, 0) facing right; degrees are counterclockwise, as in
 * drivetrain.turn(). To add a program, add an entry here; the component and the
 * tests need no change.
 */

const straight = (line, cm) => ({line, move: {cm}, note: cm === 0 ? 'drives 0 cm, so nothing moves' : `drives ${cm} cm`});
const turn = (line, deg) => ({line, move: {deg}, note: `turns ${deg} degrees`});

const say = (line, text) => ({line, print: text, note: `prints ${text}`});
const button = (line) => ({line, hold: true, note: "waiting for the robot's button"});

// A block in a Blockly program: what it says, its color, and how far it's nested.
const blk = (kind, text, depth = 0, head) => ({kind, text, depth, head});

// Python's for line. It runs once per pass, and once more to find nothing left.
// Inside a function the counter is one of the function's own variables: key 'local'.
function* forRange(line, name, n, body, key = 'vars') {
  for (let i = 0; i < n; i++) {
    yield {line, [key]: {[name]: i}, note: `${name} is ${i}`};
    yield* body(i);
  }
  yield {line, note: 'no numbers left, so the loop is over'};
}

// Call a function from `line`: that line waits until the function is over.
function* call(line, name, vars, body, back) {
  yield {line, waiting: [], enter: {name, vars}, note: `calls ${name}`};
  for (const s of body) yield {...s, waiting: [line, ...(s.waiting || [])]};
  yield {line, leave: true, note: back || `${name} is finished, so the program carries on`};
}

// The body of square, from its for line on.
const drawSquare = (at, cm, name = 'side') => forRange(at, name, 4, function* () { yield straight(at + 1, cm); yield turn(at + 2, 90); }, 'local');

// Arithmetic, worked out one operator at a time as Python does it.
const EXPRESSIONS = {
  '20 + 2 * 5': ['20 + 10', '30'],
  '(20 + 2) * 5': ['22 * 5', '110'],
  '20 - 8 / 4': ['20 - 2.0', '18.0'],
  '360 / 6': ['60.0'],
};

export const PROGRAMS = {
  /* ---------- Blocks (Lessons 1-1 and 1-3) ---------- */

  // The first program: out and back.
  first: {
    view: 'blocks',
    options: {
      back: {label: 'Second Straight, cm', choices: [20, -20], start: 20},
    },
    lines: (o) => ['board.wait_for_button()', 'drivetrain.straight(20)', `drivetrain.straight(${o.back})`],
    blocks: (o) => [blk('start', 'Wait for button press'), blk('drive', 'Straight cm: 20'), blk('drive', `Straight cm: ${o.back}`)],
    *run(o) { yield button(0); yield straight(1, 20); yield straight(2, o.back); },
  },

  // One call block runs everything in the definition.
  callblock: {
    view: 'blocks',
    options: {
      look: {label: 'Inside square', choices: ['hide', 'show'], names: ['Hide it', 'Show it'], start: 'hide'},
      cm: {label: 'Straight inside square', choices: [10, 15, 20], names: ['10 cm', '15 cm', '20 cm'], start: 20, only: (o) => o.look === 'show'},
    },
    lines: (o) => [
      'def square():', '    for side in range(4):', `        drivetrain.straight(${o.cm})`, '        drivetrain.turn(90)',
      'board.wait_for_button()', 'square()', 'drivetrain.straight(30)', 'square()', 'drivetrain.straight(30)', 'square()',
    ],
    blocks: (o) => [
      ...[blk('func', 'to square', 0, 'The function'), blk('loop', 'Repeat 4 times', 1), blk('drive', `Straight cm: ${o.cm}`, 2), blk('drive', 'Turn Deg: 90', 2)]
        .map((b) => ({...b, hidden: o.look === 'hide'})),
      blk('start', 'Wait for button press', 0, 'The main program'),
      blk('func', 'square'), blk('drive', 'Straight cm: 30'), blk('func', 'square'), blk('drive', 'Straight cm: 30'), blk('func', 'square'),
    ],
    *run(o) {
      const draw = function* () {
        for (let i = 0; i < 4; i++) {
          yield {line: 1, note: `side ${i + 1} of 4`};
          yield straight(2, o.cm);
          yield turn(3, 90);
        }
      };
      yield button(4);
      yield* call(5, 'square', {}, draw());
      yield straight(6, 30);
      yield* call(7, 'square', {}, draw());
      yield straight(8, 30);
      yield* call(9, 'square', {}, draw());
    },
  },

  /* ---------- Blocks beside Python, and the first errors (Lesson 1-8) ---------- */

  pairs: {
    view: 'pairs',
    options: {
      cm: {label: 'First Straight, cm', choices: [30, -30], start: 30},
      deg: {label: 'Turn, Deg', choices: [90, -90, 180], start: 90},
    },
    lines: (o) => ['board.wait_for_button()', `drivetrain.straight(${o.cm})`, `drivetrain.turn(${o.deg})`, 'drivetrain.straight(20)'],
    blocks: (o) => [blk('start', 'Wait for button press'), blk('drive', `Straight cm: ${o.cm}`), blk('drive', `Turn Deg: ${o.deg}`), blk('drive', 'Straight cm: 20')],
    *run(o) { yield button(0); yield straight(1, o.cm); yield turn(2, o.deg); yield straight(3, 20); },
  },

  // Four ways to write one line. Three of them stop the program.
  syntax: {
    view: 'shell',
    options: {
      say: {
        label: 'Line 2',
        choices: ['print("Driving")', 'Print("Driving")', 'print "Driving"', 'print(Driving)'],
        start: 'print("Driving")',
      },
    },
    lines: (o) => ['print("Ready")', o.say, 'print("Done")'],
    *run(o) {
      if (o.say === 'print "Driving"') {
        yield {line: 1, error: 'SyntaxError: invalid syntax', note: "Python can't read line 2, so it runs nothing"};
        return;
      }
      yield say(0, 'Ready');
      const name = {'Print("Driving")': 'Print', 'print(Driving)': 'Driving'}[o.say];
      if (name) {
        yield {line: 1, error: `NameError: name '${name}' isn't defined`, note: `Python doesn't know the name ${name}, so it stops`};
        return;
      }
      yield say(1, 'Driving');
      yield say(2, 'Done');
    },
  },

  /* ---------- Variables (Lesson 1-9) ---------- */

  store: {
    view: 'memory',
    options: {
      last: {
        label: 'Line 3',
        choices: ['side_length = 45', 'side_length = 20 + 5', 'robot_name = "Dash"', 'threshold = 0.5'],
        start: 'side_length = 45',
      },
    },
    lines: (o) => ['side_length = 30', 'robot_name = "Bolt"', o.last],
    *run(o) {
      yield {line: 0, calc: ['30'], vars: {side_length: 30}, note: 'stores 30 in side_length'};
      yield {line: 1, calc: ['"Bolt"'], vars: {robot_name: '"Bolt"'}, note: 'stores "Bolt" in robot_name'};
      const [name, right] = o.last.split(' = ');
      const value = {'45': 45, '20 + 5': 25, '"Dash"': '"Dash"', '0.5': 0.5}[right];
      yield {line: 2, calc: right === '20 + 5' ? ['20 + 5', '25'] : [right], vars: {[name]: value}, note: `stores ${value} in ${name}`};
    },
  },

  // A variable on both sides of the =.
  count: {
    view: 'memory',
    options: {
      last: {label: 'Line 3', choices: ['count = count + 1', 'count = count * 10', 'count = 7'], start: 'count = count + 1'},
    },
    lines: (o) => ['count = 0', 'count = count + 1', o.last, 'print(count)'],
    *run(o) {
      yield {line: 0, calc: ['0'], vars: {count: 0}, note: 'stores 0 in count'};
      yield {line: 1, reads: ['count'], calc: ['count + 1', '0 + 1', '1'], vars: {count: 1}, note: 'stores 1 in count'};
      const [calc, v] = {
        'count = count + 1': [['count + 1', '1 + 1', '2'], 2],
        'count = count * 10': [['count * 10', '1 * 10', '10'], 10],
        'count = 7': [['7'], 7],
      }[o.last];
      yield {line: 2, reads: calc.length > 1 ? ['count'] : [], calc, vars: {count: v}, note: `stores ${v} in count`};
      yield {...say(3, `${v}`), reads: ['count'], calc: ['count', `${v}`]};
    },
  },

  // Which operator goes first.
  order: {
    view: 'memory',
    options: {
      right: {label: 'size =', choices: Object.keys(EXPRESSIONS), start: '20 + 2 * 5'},
    },
    lines: (o) => [`size = ${o.right}`, 'print(size)'],
    *run(o) {
      const calc = [o.right, ...EXPRESSIONS[o.right]];
      const v = calc[calc.length - 1];
      yield {line: 0, calc, vars: {size: v}, note: `stores ${v} in size`};
      yield {...say(1, v), reads: ['size'], calc: ['size', v]};
    },
  },

  /* ---------- Functions (Lesson 1-11) ---------- */

  // The program jumps into the function and comes back.
  call: {
    options: {
      a: {label: 'First call', choices: [10, 20, 25], names: ['square(10)', 'square(20)', 'square(25)'], start: 20},
    },
    lines: (o) => [
      'def square(side_length):', '    for side in range(4):', '        drivetrain.straight(side_length)', '        drivetrain.turn(90)', '',
      `square(${o.a})`, 'drivetrain.straight(30)', 'square(15)',
    ],
    *run(o) {
      yield {line: 0, note: 'Python learns the name square, but nothing moves'};
      yield* call(5, 'square', {side_length: o.a}, drawSquare(1, o.a));
      yield straight(6, 30);
      yield* call(7, 'square', {side_length: 15}, drawSquare(1, 15));
    },
  },

  // A function that works something out and hands it back.
  answer: {
    options: {
      n: {label: 'Line 4 calls', choices: [30, 50, 60], names: ['halfway(30)', 'halfway(50)', 'halfway(60)'], start: 60},
    },
    lines: (o) => ['def halfway(cm):', '    return cm / 2', '', `middle = halfway(${o.n})`, 'print(middle)', 'drivetrain.straight(middle)', 'drivetrain.turn(180)', 'drivetrain.straight(middle)'],
    *run(o) {
      const v = (o.n / 2).toFixed(1);
      yield {line: 0, note: 'Python learns the name halfway'};
      yield {line: 3, enter: {name: 'halfway', vars: {cm: o.n}}, note: 'calls halfway'};
      yield {line: 1, waiting: [3], note: `works out ${o.n} / 2 and hands back ${v}`};
      yield {line: 3, leave: true, vars: {middle: v}, note: `${v} comes back and is stored in middle`};
      yield say(4, v);
      yield straight(5, o.n / 2);
      yield turn(6, 180);
      yield straight(7, o.n / 2);
    },
  },

  // A variable made inside a function is gone when the function is over.
  local: {
    options: {
      last: {label: 'Last line', choices: ['print("done")', 'print(far)'], start: 'print("done")'},
    },
    lines: (o) => ['def drive_double(cm):', '    far = cm * 2', '    drivetrain.straight(far)', '', 'drive_double(15)', o.last],
    *run(o) {
      yield {line: 0, note: 'Python learns the name drive_double'};
      yield* call(4, 'drive_double', {cm: 15}, [{line: 1, local: {far: 30}, note: 'far is 30'}, straight(2, 30)]);
      if (o.last === 'print(far)') yield {line: 5, error: "NameError: name 'far' isn't defined", note: 'far went away with the function'};
      else yield say(5, 'done');
    },
  },

  // A value to use when the call doesn't give one.
  default: {
    options: {
      c: {label: 'The call', choices: ['square()', 'square(10)', 'square(30)'], start: 'square()'},
    },
    lines: (o) => ['def square(side_length=20):', '    for side in range(4):', '        drivetrain.straight(side_length)', '        drivetrain.turn(90)', '', o.c],
    *run(o) {
      const cm = {'square()': 20, 'square(10)': 10, 'square(30)': 30}[o.c];
      yield {line: 0, note: 'Python learns the name square and keeps the 20 for later'};
      yield* call(5, 'square', {side_length: cm}, drawSquare(1, cm));
    },
  },

  /* ---------- Loops (Lesson 1-10) ---------- */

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
  let error = '';
  let steps = 0;
  for (const s of PROGRAMS[name].run(o)) {
    steps += 1;
    if (s.print !== undefined) printed.push(s.print);
    if (s.error) error = s.error;
    if (s.move && s.move.cm) {
      x += s.move.cm * Math.cos((h * Math.PI) / 180);
      y -= s.move.cm * Math.sin((h * Math.PI) / 180);
      points.push([x, y]);
    }
    if (s.move && s.move.deg) h += s.move.deg;
  }
  return {points, printed, error, steps, heading: h};
}

/* ---------- Running it on screen ---------- */

export const PACE = {line: 0.55, calc: 0.9, cmPerS: 32, degPerS: 150, fast: 5};

export const freshRun = (name, o) => ({
  gen: PROGRAMS[name].run(o), step: null, left: 0, wait: 0,
  x: 0, y: 0, h: 0, trail: [[0, 0]], vars: {}, printed: [], line: -1, note: '', done: false,
  frames: [], waiting: [], calc: null, error: '', hold: false, stored: '',
});

// Store what the line worked out, and print.
function settle(w, s) {
  if (s.vars) { Object.assign(w.vars, s.vars); w.stored = Object.keys(s.vars)[0]; }
  if (s.print !== undefined) w.printed.push(s.print);
  w.note = s.note;
}

// Press the robot's button.
export const pressButton = (w) => { w.hold = false; w.wait = 0.2; };

// Start the next line. Returns false when the program is over.
export function nextLine(w) {
  if (w.done) return false;
  const {value: s, done} = w.gen.next();
  if (done) {
    w.done = true;
    w.step = null;
    w.waiting = [];
    if (!w.error) { w.line = -1; w.note = 'the program is over'; }
    return false;
  }
  w.step = s;
  w.line = s.line;
  w.note = s.note;
  w.wait = PACE.line;
  w.waiting = s.waiting || [];
  w.hold = !!s.hold;
  w.calc = null;
  w.stored = '';
  if (s.enter) w.frames.push({name: s.enter.name, vars: {...s.enter.vars}});
  if (s.leave) w.frames.pop();
  if (s.local) Object.assign(w.frames[w.frames.length - 1].vars, s.local);
  if (s.error) w.error = s.error;
  if (s.calc) { // work it out on screen first; settle() stores or prints it
    w.calc = {stages: s.calc, shown: 1, reads: s.reads || []};
    w.wait = PACE.calc * (s.calc.length + 1);
    w.note = s.print !== undefined ? `looks up ${s.reads[0]}` : 'works out the right side';
  } else settle(w, s);
  w.left = s.move ? (s.move.cm ?? s.move.deg) : 0;
  if (s.move && s.move.cm) w.trail.push([w.x, w.y]);
  return true;
}

// Carry on with the line that is running for dt seconds. Returns true once it's finished.
export function advance(w, dt) {
  const s = w.step;
  if (!s) return true;
  if (w.hold) return false;
  w.wait -= dt;
  if (w.calc) {
    const n = s.calc.length;
    const shown = Math.min(n, 1 + Math.floor((PACE.calc * (n + 1) - w.wait) / PACE.calc + 1e-9));
    w.calc.shown = shown;
    if (w.wait <= PACE.calc && !w.calc.settled) { w.calc.settled = true; settle(w, s); }
  }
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
