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
 * For the programs that drive on sensor readings (Module 2):
 *   roll      {cm, deg}: how far the robot rolls while this line runs, because
 *             the motors were left on
 *   sense     {left, right}: what the line sensors read now
 *   act       a motor command that doesn't finish by itself, for the tests
 *   ask       [function, answer]: a sensor question this line asks, for the tests
 *   stuck     true on the last step of a program that would never end
 *
 * For the programs that call the student's own driving functions (Module 3):
 *   more      true when the next step belongs to the same line, so "One line"
 *             doesn't stop in the middle of a function call
 *   inside    true for a move made inside a function, for the tests
 *
 * A program can also have
 *   blocks(o)  the same program in Blockly: one row for each line, or null
 *   view       'pairs' (blocks beside Python), 'blocks' (blocks only), 'memory'
 *              (boxes in place of the robot), or 'shell' (the shell only)
 *   showVars   true to show the variables in the 'shell' view too
 *   box        [x0, x1, y0, y1] in cm: a fixed view of the floor, for programs
 *              that never end or that have tape on the floor
 *   tape(o)    strips of black tape: [x0, y0, x1, y1] in cm, 1.9 cm wide
 *   pace       how long a line takes, compared with the others (1)
 *   counted    what "One line" is called when the rows aren't Python lines
 *   keepNote   true to leave the last line and its note showing at the end
 *   start(o)   where the robot starts, {x, y, h}, with y counting up the screen
 *   hidden(o)  Python the program needs that isn't shown on screen, because
 *              students write it themselves. The tests run it.
 *   prints     true when that hidden Python prints
 *   plain      true to leave out the sensor readings and "no variables yet"
 *   marks      places on the floor: {name, x, y}
 *   high       the height of the drawing, when 270 isn't enough
 *
 * The robot starts at (0, 0) facing right unless start() says otherwise; degrees are counterclockwise, as in
 * drivetrain.turn(). To add a program, add an entry here; the component and the
 * tests need no change.
 */

import {LS, lineValue} from './lineFollowCore.js';

const rad = (d) => (d * Math.PI) / 180;
const EDGE_X = 26; // cm: where the tape is in the drive-to-the-line program
const CROSS_X = 28; // cm: where the cross is in the tracking program
const BLOCK = 30; // cm between intersections on the Module 3 grid
const GRID = {
  tape: () => [0, 1, 2, 3].flatMap((n) => [[-6, n * BLOCK, 96, n * BLOCK], [n * BLOCK, -6, n * BLOCK, 96]]),
  box: [-14, 104, -106, 20],
  high: 350,
  plain: true,
  keepNote: true,
};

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
// The student's grid functions, on the drawn grid. `at` is where the robot is: x and
// y in cm, and h, one of the four directions, in degrees.
function* follow(line, at, more = false) {
  const [dx, dy] = [Math.round(Math.cos(rad(at.h))), Math.round(Math.sin(rad(at.h)))];
  const go = (cm) => { at.x += dx * cm; at.y += dy * cm; };
  const along = dx ? at.x * dx : at.y * dy;
  const act = {act: ['track_to_intersection'], inside: true};
  // the first crossing at or ahead of the sensors
  const cross = [0, 1, 2, 3].map((n) => (dx + dy) * n * BLOCK).filter((p) => p >= along + LS.aheadOfAxle).sort((a, b) => a - b)[0];
  if (cross === undefined) {
    go(16);
    at.lost = true;
    yield {line, ...act, move: {cm: 16}, stuck: true, note: 'off the end of the tape: no more crossings to find, so it never stops'};
    return;
  }
  const cm = cross - along - LS.aheadOfAxle;
  go(cm);
  yield {line, ...act, ask: [['track_to_intersection', true]], move: {cm}, more: true, note: cm ? 'follows the line until both sensors see tape' : 'both sensors already see tape'};
  go(LS.aheadOfAxle);
  yield {line, inside: true, move: {cm: LS.aheadOfAxle}, more, note: 'then drives 8.75 cm, to put its center there'};
}
function* corner(line, at, dir, more = false) { // dir: -1 is clockwise
  at.h = (at.h + dir * 90 + 360) % 360;
  yield {line, act: [dir < 0 ? 'turn_clockwise' : 'turn_counterclockwise'], inside: true, move: {deg: dir * 90}, more, note: `turns ${dir < 0 ? 'clockwise' : 'counterclockwise'} until a sensor finds the next line`};
}
function* intersections(line, at, count, more = false) {
  for (let i = 1; i <= count && !at.lost; i += 1) {
    yield {line, print: `  Intersection ${i} of ${count}`, more: true, note: `setting off for intersection ${i} of ${count}`};
    yield* follow(line, at, more || i < count);
  }
}
const DRIVE_INTERSECTIONS = `def drive_intersections(count):
    for i in range(count):
        print("  Intersection", i + 1, "of", count)
        track_to_intersection()
`;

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

  /* ---------- while and if (Lessons 2-2 and 2-3) ---------- */

  // A while loop with no sensor in it: the sides grow until one is too long.
  spiral: {
    options: {
      limit: {label: 'Line 2: while side <', choices: [20, 25, 30], start: 25},
      grow: {label: 'Line 5: side = side +', choices: [5, 10], start: 5},
    },
    lines: (o) => ['side = 10', `while side < ${o.limit}:`, '    drivetrain.straight(side)', '    drivetrain.turn(90)', `    side = side + ${o.grow}`, 'print("Done. side is", side)'],
    *run(o) {
      let side = 10;
      yield {line: 0, vars: {side}, note: 'side is 10'};
      while (side < o.limit) {
        yield {line: 1, note: `${side} < ${o.limit} is True, so the loop runs`};
        yield straight(2, side);
        yield turn(3, 90);
        side += o.grow;
        yield {line: 4, vars: {side}, note: `side is ${side}`};
      }
      yield {line: 1, note: `${side} < ${o.limit} is False, so the loop is over`};
      yield say(5, `Done. side is ${side}`);
    },
  },

  // Comparisons are worked out to True or False.
  compare: {
    view: 'memory',
    options: {
      left: {label: 'left =', choices: [0.2, 0.5, 0.8], start: 0.2},
      op: {label: 'Comparison', choices: ['<', '>', '==', '!='], start: '<'},
    },
    lines: (o) => [`left = ${o.left}`, `print(left ${o.op} 0.5)`],
    *run(o) {
      const v = {'<': o.left < 0.5, '>': o.left > 0.5, '==': o.left === 0.5, '!=': o.left !== 0.5}[o.op] ? 'True' : 'False';
      yield {line: 0, calc: [`${o.left}`], vars: {left: o.left}, note: `stores ${o.left} in left`};
      yield {...say(1, v), reads: ['left'], calc: [`left ${o.op} 0.5`, `${o.left} ${o.op} 0.5`, v]};
    },
  },

  // Drive to the tape. Where the sensor is read decides whether it ever stops.
  edge: {
    box: [-13, 45, -17, 17],
    tape: () => [[EDGE_X, -17, EDGE_X, 17]],
    pace: 0.7,
    options: {
      read: {label: 'Read the sensor', choices: ['again', 'once', 'cond'], names: ['before and inside the loop', 'only before the loop', 'in the while line'], start: 'again'},
    },
    lines: (o) => [
      ...(o.read === 'cond' ? ['while get_left() < THRESHOLD:'] : ['left = get_left()', 'while left < THRESHOLD:']),
      '    drivetrain.set_effort(0.3, 0.3)',
      ...(o.read === 'again' ? ['    left = get_left()'] : []),
      'drivetrain.stop()',
      'print("Line!")',
    ],
    *run(o) {
      const cond = o.read === 'cond';
      const at = cond ? {loop: 0, go: 1, stop: 2, say: 3} : o.read === 'once' ? {read: 0, loop: 1, go: 2, stop: 3, say: 4} : {read: 0, loop: 1, go: 2, again: 3, stop: 4, say: 5};
      const step = cond ? 0.7 : o.read === 'once' ? 1.6 : 0.5; // cm for each line
      let x = 0;
      let rolling = false;
      const read = () => Number(lineValue(x + LS.aheadOfAxle - EDGE_X, LS.tapeCm / 2).toFixed(2));
      const roll = () => { if (!rolling) return {}; x += step; return {roll: {cm: step}}; };
      let left = read();
      if (!cond) yield {line: at.read, vars: {left}, sense: {left}, ask: [['get_left', left]], note: `left is ${left}`};
      for (;;) {
        if (cond) left = read();
        const yes = left < 0.5;
        const here = read();
        yield {line: at.loop, ...(cond ? {ask: [['get_left', left]]} : {}), sense: {left: here}, ...roll(), note: `${left} < 0.5 is ${yes ? 'True, so go round again' : 'False, so the loop is over'}`};
        if (!yes) break;
        if (o.read === 'once' && x > 40) {
          yield {line: at.loop, stuck: true, note: `left is still ${left}, so this loop never ends`};
          return;
        }
        rolling = true;
        yield {line: at.go, act: ['effort', 0.3, 0.3], ...roll(), note: 'the motors are on'};
        if (at.again) { left = read(); yield {line: at.again, vars: {left}, sense: {left}, ask: [['get_left', left]], ...roll(), note: `left is ${left}`}; }
      }
      yield {line: at.stop, act: ['stop'], note: 'the motors are off'};
      yield say(at.say, 'Line!');
    },
  },

  // if and else: one branch each time.
  branch: {
    options: {
      test: {label: 'Line 2: if', choices: ['side < 2', 'side == 3', 'side > 5'], start: 'side < 2'},
    },
    lines: (o) => ['for side in range(4):', `    if ${o.test}:`, '        drivetrain.straight(30)', '    else:', '        drivetrain.straight(15)', '    drivetrain.turn(90)'],
    *run(o) {
      yield* forRange(0, 'side', 4, function* (i) {
        const yes = {'side < 2': i < 2, 'side == 3': i === 3, 'side > 5': i > 5}[o.test];
        yield {line: 1, note: `${o.test.replace('side', i)} is ${yes ? 'True' : 'False'}`};
        if (yes) yield straight(2, 30);
        else yield straight(4, 15);
        yield turn(5, 90);
      });
    },
  },

  // or and and, with two questions that have nothing to do with tape.
  either: {
    view: 'memory',
    options: {
      battery: {label: 'battery =', choices: [80, 15], start: 80},
      distance: {label: 'distance =', choices: [40, 5], start: 40},
      op: {label: 'Between them', choices: ['or', 'and'], start: 'or'},
    },
    lines: (o) => [`battery = ${o.battery}`, `distance = ${o.distance}`, `print(battery < 20 ${o.op} distance < 10)`],
    *run(o) {
      yield {line: 0, calc: [`${o.battery}`], vars: {battery: o.battery}, note: `stores ${o.battery} in battery`};
      yield {line: 1, calc: [`${o.distance}`], vars: {distance: o.distance}, note: `stores ${o.distance} in distance`};
      const py = (b) => (b ? 'True' : 'False');
      const [a, b] = [o.battery < 20, o.distance < 10];
      const v = py(o.op === 'or' ? a || b : a && b);
      yield {...say(2, v), reads: ['battery', 'distance'], calc: [`${o.battery} < 20 ${o.op} ${o.distance} < 10`, `${py(a)} ${o.op} ${py(b)}`, v]};
    },
  },

  // The bounce: which branch runs, all the way across and back.
  bounce: {
    box: [-24, 24, -15, 15],
    tape: () => [[-22, -15, -22, 15], [22, -15, 22, 15]],
    pace: 0.7,
    options: {},
    lines: () => ['while True:', '    if get_left() > THRESHOLD:', '        drivetrain.stop()', '        drivetrain.turn(180)', '    else:', '        drivetrain.set_effort(0.3, 0.3)'],
    *run() {
      let x = 0;
      let dir = 1;
      let rolling = false;
      const roll = () => { if (!rolling) return {}; x += dir * 0.6; return {roll: {cm: 0.6}}; };
      for (;;) {
        yield {line: 0, ...roll(), note: 'True is always True'};
        const nose = x + dir * LS.aheadOfAxle;
        const left = Number(Math.max(lineValue(nose - 22, LS.tapeCm / 2), lineValue(nose + 22, LS.tapeCm / 2)).toFixed(2));
        const yes = left > 0.5;
        yield {line: 1, ask: [['get_left', left]], sense: {left}, ...(yes ? {} : roll()), note: `${left} > 0.5 is ${yes ? 'True: the tape' : 'False: the floor'}`};
        if (yes) {
          rolling = false;
          yield {line: 2, act: ['stop'], note: 'the motors are off'};
          yield turn(3, 180);
          dir = -dir;
        } else {
          rolling = true;
          yield {line: 5, act: ['effort', 0.3, 0.3], ...roll(), note: 'the motors are on'};
        }
      }
    },
  },

  /* ---------- The remainder (Lesson 2-5) ---------- */

  every: {
    view: 'shell',
    showVars: true,
    options: {
      n: {label: 'Line 2: count %', choices: [2, 3, 5], start: 3},
    },
    lines: (o) => ['for count in range(11):', `    if count % ${o.n} == 0:`, '        print(count)'],
    *run(o) {
      yield* forRange(0, 'count', 11, function* (i) {
        yield {line: 1, note: `${i} % ${o.n} is ${i % o.n}`};
        if (i % o.n === 0) yield say(2, `${i}`);
      });
    },
  },

  /* ---------- Following to a cross, and turning on it (Lessons 2-7 and 2-8) ---------- */

  track: {
    box: [-12, 46, -17, 17],
    tape: () => [[-12, 0, 46, 0], [CROSS_X, -5, CROSS_X, 5]],
    pace: 0.6,
    start: (o) => ({x: 0, y: o.from, h: 0}),
    options: {
      from: {label: 'Start', choices: [0, 0.8, -0.8], names: ['on the line', 'left of the line', 'right of the line'], start: -0.8},
    },
    lines: () => ['while not is_at_cross():', '    correction = get_error() * KP', '    drivetrain.arcade(BASE_EFFORT, correction)', 'drivetrain.stop()', 'drivetrain.straight(8.75)'],
    *run(o) {
      const w = {x: 0, y: o.from, h: 0};
      let rolling = null;
      const readings = () => {
        const [c, s] = [Math.cos(rad(w.h)), Math.sin(rad(w.h))];
        const at = (side) => {
          const [x, y] = [w.x + LS.aheadOfAxle * c - side * s, w.y + LS.aheadOfAxle * s + side * c];
          const cross = Math.abs(y) < 5 ? lineValue(x - CROSS_X, LS.tapeCm / 2) : LS.white;
          return Number(Math.max(lineValue(y, LS.tapeCm / 2), cross).toFixed(2));
        };
        return {left: at(LS.gapCm / 2), right: at(-LS.gapCm / 2)};
      };
      const roll = () => {
        if (!rolling) return {};
        const go = {cm: 0.55, deg: rolling.turn * 4};
        w.h += go.deg;
        w.x += go.cm * Math.cos(rad(w.h));
        w.y += go.cm * Math.sin(rad(w.h));
        return {roll: go};
      };
      for (;;) {
        const s = readings();
        const cross = s.left > 0.5 && s.right > 0.5;
        yield {line: 0, sense: s, ask: [['is_at_cross', cross]], ...(cross ? {} : roll()), note: cross ? 'both sensors see tape, so the loop is over' : 'not at a cross, so keep following'};
        if (cross) break;
        const now = readings();
        const correction = (now.left - now.right) * 0.5;
        yield {line: 1, sense: now, ask: [['get_error', now.left - now.right]], vars: {correction: correction.toFixed(2)}, ...roll(), note: Math.abs(correction) < 0.005 ? 'no correction' : `the line is to the ${correction > 0 ? 'left' : 'right'}`};
        rolling = {turn: correction};
        yield {line: 2, act: ['arcade', 0.3, correction], ...roll(), note: Math.abs(correction) < 0.005 ? 'drives straight' : `steers ${correction > 0 ? 'left' : 'right'}`};
      }
      yield {line: 3, act: ['stop'], note: 'the motors are off, with the sensors on the cross'};
      yield straight(4, 8.75);
    },
  },

  // What ends a turn. The rows are in English: students write the Python.
  spin: {
    view: 'blocks',
    counted: 'One step',
    keepNote: true,
    box: [-19, 19, -15, 15],
    tape: (o) => [[-19, 0, 19, 0], o.floor === 'grid' ? [0, -15, 0, 15] : [0, -5, 0, 5]],
    pace: 0.35,
    options: {
      blind: {label: 'Step 1 turns', choices: [10, 60, 120], names: ['10 degrees', '60 degrees', '120 degrees'], start: 60},
      floor: {label: 'The floor', choices: ['short', 'grid'], names: ['your short cross', 'a long cross street'], start: 'short'},
    },
    lines: (o) => [`drivetrain.turn(-${o.blind}, TURN_EFFORT)`, 'drivetrain.arcade(0, -TURN_EFFORT)', 'while not is_either_on_line():', '    pass', 'drivetrain.stop()'],
    blocks: (o) => [
      blk('plain', `1. Turn ${o.blind} degrees without looking`), blk('plain', '2. Start spinning'),
      blk('plain', '3. Does a sensor see tape?'), blk('plain', 'No: keep spinning', 1), blk('plain', '4. Yes: stop'),
    ],
    *run(o) {
      const arm = o.floor === 'grid' ? 15 : 5;
      let a = 0; // degrees turned, clockwise
      const reading = (side) => {
        const [c, s] = [Math.cos(rad(-a)), Math.sin(rad(-a))];
        const [x, y] = [LS.aheadOfAxle * c - side * s, LS.aheadOfAxle * s + side * c];
        return Number(Math.max(lineValue(y, LS.tapeCm / 2), Math.abs(y) < arm ? lineValue(x, LS.tapeCm / 2) : LS.white).toFixed(2));
      };
      const sense = () => ({left: reading(LS.gapCm / 2), right: reading(-LS.gapCm / 2)});
      a = o.blind;
      yield {line: 0, move: {deg: -o.blind}, note: `turns ${o.blind} degrees, whatever the sensors see`};
      yield {line: 1, act: ['arcade', 0, -0.25], sense: sense(), note: 'the motors stay on'};
      for (;;) {
        const s = sense();
        const yes = s.left > 0.5 || s.right > 0.5;
        yield {line: 2, sense: s, ask: [['is_either_on_line', yes]], note: yes ? 'yes, there is tape' : 'no tape yet'};
        if (yes) break;
        a += 4;
        yield {line: 3, roll: {deg: -4}, note: 'still spinning'};
      }
      yield {line: 4, act: ['stop'], note: `stopped after about ${Math.round(a / 10) * 10} degrees`};
    },
  },

  /* ---------- Driving on the grid (Module 3) ---------- */

  arrive: {
    ...GRID,
    options: {
      from: {label: 'Start', choices: ['between', 'center', 'sensors'], names: ['between two', 'its center on one', 'its sensors on one'], start: 'between'},
    },
    start: (o) => ({x: BLOCK, y: {between: 12, center: 0, sensors: -LS.aheadOfAxle}[o.from], h: 90}),
    lines: () => ['track_to_intersection()', 'print("First intersection")', 'track_to_intersection()', 'print("Second intersection")'],
    *run(o) {
      const at = this.start(o);
      yield* follow(0, at);
      yield say(1, 'First intersection');
      yield* follow(2, at);
      yield say(3, 'Second intersection');
    },
  },

  // drive_intersections() before the student has written it: what it should do.
  several: {
    ...GRID,
    prints: true,
    options: {n: {label: 'count', choices: [1, 2, 3, 4], start: 3}},
    start: () => ({x: BLOCK, y: 0, h: 90}),
    hidden: () => DRIVE_INTERSECTIONS,
    lines: (o) => [`drive_intersections(${o.n})`, 'print("Parked")'],
    *run(o) {
      const at = this.start(o);
      yield* intersections(0, at, o.n);
      if (!at.lost) yield say(1, 'Parked');
    },
  },

  route: {
    ...GRID,
    prints: true,
    marks: [{name: 'A', x: 90, y: 60}, {name: 'B', x: 0, y: 90}, {name: 'C', x: 60, y: 0}],
    options: {
      a: {label: 'Leg 1', choices: [1, 2, 3], start: 1},
      turn: {label: 'Corner', choices: [-1, 1], names: ['clockwise', 'counterclockwise'], start: -1},
      b: {label: 'Leg 2', choices: [1, 2, 3], start: 1},
    },
    start: () => ({x: BLOCK, y: 0, h: 90}),
    hidden: () => DRIVE_INTERSECTIONS,
    lines: (o) => [`drive_intersections(${o.a})`, o.turn < 0 ? 'turn_clockwise()' : 'turn_counterclockwise()', `drive_intersections(${o.b})`],
    *run(o) {
      const at = this.start(o);
      yield* intersections(0, at, o.a);
      yield* corner(1, at, o.turn);
      yield* intersections(2, at, o.b);
      const here = !at.lost && this.marks.find((m) => m.x === at.x && m.y === at.y);
      if (!at.lost) yield {line: 2, note: here ? `parked at ${here.name}` : 'parked, with no letter here'};
    },
  },

  around: {
    ...GRID,
    prints: true,
    options: {n: {label: 'Turns', choices: [1, 2, 3, 4], start: 1}},
    start: () => ({x: BLOCK, y: 0, h: 90}),
    hidden: () => DRIVE_INTERSECTIONS,
    lines: (o) => ['drive_intersections(1)', ...Array(o.n).fill('turn_clockwise()'), 'drive_intersections(1)'],
    *run(o) {
      const at = this.start(o);
      yield* intersections(0, at, 1);
      for (let i = 1; i <= o.n; i += 1) yield* corner(i, at, -1);
      yield* intersections(o.n + 1, at, 1);
    },
  },

  // The project's square. How it's done stays off the screen.
  square: {
    ...GRID,
    prints: true,
    options: {side: {label: 'SIDE', choices: [1, 2, 3], start: 2}},
    start: () => ({x: 0, y: 0, h: 90}),
    hidden: () => `${DRIVE_INTERSECTIONS}def test_square():
    for side in range(4):
        print("Side", side + 1, "of 4")
        drive_intersections(SIDE)
        turn_clockwise()
    print("Square complete!")
`,
    lines: (o) => [`SIDE = ${o.side}`, 'test_square()'],
    *run(o) {
      const at = this.start(o);
      yield {line: 0, vars: {SIDE: o.side}, note: `SIDE is now ${o.side}`};
      for (let i = 1; i <= 4; i += 1) {
        yield {line: 1, print: `Side ${i} of 4`, more: true, note: `side ${i} of 4`};
        yield* intersections(1, at, o.side, true);
        yield* corner(1, at, -1, true);
      }
      yield say(1, 'Square complete!');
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

  /* ---------- Tuples and lists (Module 4) ---------- */

  // The robot's position comes back from the function. Keep it, or lose it.
  keep: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      keep: {label: 'Lines 7 and 8', choices: ['robot_position = drive_to(', 'drive_to('], names: ['keep what comes back', 'just call it'], start: 'robot_position = drive_to('},
    },
    lines: (o) => [
      'def drive_to(destination, position):',
      '    print("moving: from", position, "to:", destination)',
      '    position = destination',
      '    return position',
      '',
      'robot_position = (0, 0)',
      `${o.keep}(2, 3), robot_position)`,
      `${o.keep}(1, 0), robot_position)`,
    ],
    *run(o) {
      const kept = o.keep.startsWith('robot');
      let at = '(0, 0)';
      yield {line: 0, note: 'Python learns the name drive_to'};
      yield {line: 5, vars: {robot_position: at}, note: 'the robot starts at (0, 0)'};
      for (const [line, to] of [[6, '(2, 3)'], [7, '(1, 0)']]) {
        yield {line, enter: {name: 'drive_to', vars: {destination: to, position: at}}, note: `calls drive_to with ${at}`};
        yield {line: 1, waiting: [line], print: `moving: from ${at} to: ${to}`, note: 'prints the move'};
        yield {line: 2, waiting: [line], local: {position: to}, note: `the function's own position is ${to}`};
        yield {line: 3, waiting: [line], note: `hands back ${to}`};
        if (kept) at = to;
        yield {line, leave: true, vars: {robot_position: at}, note: kept ? `robot_position is now ${to}` : `nobody kept ${to}, so robot_position is still (0, 0)`};
      }
    },
  },

  // A list, and the for loop that takes each thing in it.
  stops: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      stops: {label: 'Line 1', choices: ['[(2, 3), (1, 0)]', '[(2, 3), (1, 0), (3, 2)]', '[]'], names: ['two stops', 'three stops', 'no stops'], start: '[(2, 3), (1, 0)]'},
    },
    lines: (o) => [`stops = ${o.stops}`, 'for stop in stops:', '    print("deliver to", stop)', 'print("done")'],
    *run(o) {
      yield {line: 0, vars: {stops: o.stops}, note: 'stores the list in stops'};
      for (const stop of o.stops.match(/\(\d, \d\)/g) || []) {
        yield {line: 1, vars: {stop}, note: `stop is ${stop}`};
        yield say(2, `deliver to ${stop}`);
      }
      yield {line: 1, note: 'nothing left in the list, so the loop is over'};
      yield say(3, 'done');
    },
  },

  // The east loop with its numbers filled in: is append() in the loop or after it?
  append: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      where: {label: 'Line 5 is', choices: ['in', 'after'], names: ['inside the loop', 'after the loop'], start: 'in'},
      to: {label: 'Line 3: while x <', choices: [0, 2, 3], start: 2},
    },
    lines: (o) => ['x = 0', 'path = []', `while x < ${o.to}:`, '    x = x + 1', `${o.where === 'in' ? '    ' : ''}path.append((x, 0))`, 'print(path)'],
    *run(o) {
      let x = 0;
      const path = [];
      const show = () => `[${path.join(', ')}]`;
      const add = () => { path.push(`(${x}, 0)`); return {line: 4, vars: {path: show()}, note: `adds (${x}, 0) to the end of the list`}; };
      yield {line: 0, vars: {x}, note: 'x is 0'};
      yield {line: 1, vars: {path: '[]'}, note: 'path is an empty list'};
      while (x < o.to) {
        yield {line: 2, note: `${x} < ${o.to} is True, so the loop runs`};
        x += 1;
        yield {line: 3, vars: {x}, note: `x is ${x}`};
        if (o.where === 'in') yield add();
      }
      yield {line: 2, note: `${x} < ${o.to} is False, so the loop is over`};
      if (o.where !== 'in') yield add();
      yield say(5, show());
    },
  },

  // Two names: two numbers, but one list.
  samelist: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      kind: {label: 'Try it with', choices: ['number', 'list'], names: ['a number', 'a list'], start: 'number'},
    },
    lines: (o) => (o.kind === 'number'
      ? ['first = 5', 'second = first', 'second = second + 1', 'print(first)', 'print(second)']
      : ['first = [(1, 0)]', 'second = first', 'second.append((2, 0))', 'print(first)', 'print(second)']),
    *run(o) {
      const num = o.kind === 'number';
      const [a, b] = num ? ['5', '6'] : ['[(1, 0)]', '[(1, 0), (2, 0)]'];
      yield {line: 0, vars: {first: a}, note: num ? 'first is 5' : 'makes a list, and first is its name'};
      yield {line: 1, vars: {second: a}, note: num ? 'second is 5 too' : 'second is another name for that same list'};
      yield {line: 2, vars: num ? {second: b} : {second: b, first: b}, note: num ? 'stores 6 in second; first is not touched' : 'changes the one list that both names lead to'};
      yield say(3, num ? a : b);
      yield say(4, b);
    },
  },

  // A test that marks itself.
  check: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      path: {label: 'Line 2', choices: ['[(1, 0), (2, 0)]', '[(2, 0), (1, 0)]', '[(1, 0)]', '[]'], names: ['the same list', 'another order', 'one missing', 'empty'], start: '[(1, 0), (2, 0)]'},
    },
    lines: (o) => ['expected = [(1, 0), (2, 0)]', `path = ${o.path}`, 'if path == expected:', '    print("PASS")', 'else:', '    print("FAIL")'],
    *run(o) {
      const ok = o.path === '[(1, 0), (2, 0)]';
      yield {line: 0, vars: {expected: '[(1, 0), (2, 0)]'}, note: 'the answer worked out by hand'};
      yield {line: 1, vars: {path: o.path}, note: 'the answer from the program'};
      yield {line: 2, note: `path == expected is ${ok ? 'True' : 'False'}`};
      yield ok ? say(3, 'PASS') : say(5, 'FAIL');
    },
  },

  // Picking one thing out of a list by its place.
  pick: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      heading: {label: 'heading =', choices: [0, 1, 2, 3, 4], start: 1},
    },
    lines: (o) => ['HEADING_NAMES = ["N", "E", "S", "W"]', `heading = ${o.heading}`, 'print(HEADING_NAMES[heading])'],
    *run(o) {
      yield {line: 0, vars: {HEADING_NAMES: '["N", "E", "S", "W"]'}, note: 'stores four names in a list'};
      yield {line: 1, vars: {heading: o.heading}, note: `heading is ${o.heading}`};
      if (o.heading > 3) yield {line: 2, error: 'IndexError: list index out of range', note: 'the places are 0, 1, 2 and 3: there is no place 4'};
      else yield {line: 2, print: 'NESW'[o.heading], note: `place ${o.heading} holds "${'NESW'[o.heading]}"`};
    },
  },

  // Quarter turns, with and without % 4.
  wrap: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      math: {label: 'Line 3', choices: ['heading + 1', '(heading + 1) % 4'], start: 'heading + 1'},
      from: {label: 'Line 1: heading =', choices: [0, 2, 3], start: 2},
    },
    lines: (o) => [`heading = ${o.from}`, 'for quarter_turn in range(3):', `    heading = ${o.math}`, '    print(heading)'],
    *run(o) {
      let heading = o.from;
      yield {line: 0, vars: {heading}, note: `heading is ${heading}`};
      yield* forRange(1, 'quarter_turn', 3, function* () {
        const next = o.math === 'heading + 1' ? heading + 1 : (heading + 1) % 4;
        const math = o.math.replace('heading', heading);
        heading = next;
        yield {line: 2, vars: {heading}, note: `${math} is ${next}`};
        yield say(3, `${next}`);
      });
    },
  },

  /* ---------- Modules 5 and 6 ---------- */

  // A dictionary: look a key up, or ask whether it's there.
  lookup: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      last: {label: 'Line 4', choices: ['print(distance[(2, 3)])', 'print(distance[(0, 0)])', 'print((2, 3) in distance)', 'print((0, 0) in distance)', 'print(1 in distance)'], start: 'print(distance[(2, 3)])'},
    },
    lines: (o) => ['distance = {}', 'distance[(3, 3)] = 0', 'distance[(2, 3)] = 1', o.last],
    *run(o) {
      yield {line: 0, vars: {distance: '{}'}, note: 'makes an empty dictionary'};
      yield {line: 1, vars: {distance: '{(3, 3): 0}'}, note: 'stores 0 under the key (3, 3)'};
      yield {line: 2, vars: {distance: '{(3, 3): 0, (2, 3): 1}'}, note: 'stores 1 under the key (2, 3)'};
      const [print, note] = {
        'print(distance[(2, 3)])': ['1', 'looks up the key (2, 3) and finds 1'],
        'print((2, 3) in distance)': ['True', '(2, 3) is one of the keys'],
        'print((0, 0) in distance)': ['False', '(0, 0) is not one of the keys'],
        'print(1 in distance)': ['False', '1 is a value, and in only looks at the keys'],
      }[o.last] || [];
      if (print) yield {line: 3, print, note};
      else yield {line: 3, error: 'KeyError: (0, 0)', note: 'there is no key (0, 0), so there is nothing to look up'};
    },
  },

  // Taking from the front of a list, or from the end.
  queue: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      pop: {label: 'Line 2', choices: ['pop(0)', 'pop()'], start: 'pop(0)'},
    },
    lines: (o) => ['to_visit = [(3, 3), (2, 3), (3, 2)]', `current = to_visit.${o.pop}`, 'to_visit.append((1, 3))', 'print(current)', 'print(to_visit)'],
    *run(o) {
      const front = o.pop === 'pop(0)';
      const rest = front ? '(2, 3), (3, 2)' : '(3, 3), (2, 3)';
      const got = front ? '(3, 3)' : '(3, 2)';
      yield {line: 0, vars: {to_visit: '[(3, 3), (2, 3), (3, 2)]'}, note: 'three intersections are waiting'};
      yield {line: 1, vars: {current: got, to_visit: `[${rest}]`}, note: `takes ${got} out of the list, from the ${front ? 'front' : 'end'}`};
      yield {line: 2, vars: {to_visit: `[${rest}, (1, 3)]`}, note: 'adds (1, 3) to the end'};
      yield say(3, got);
      yield say(4, `[${rest}, (1, 3)]`);
    },
  },

  // Changing a file-level setting from inside a function, with and without global.
  setlist: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      global: {label: 'Line 4', choices: [false, true], names: ['nothing', 'global BLOCKED'], start: false},
    },
    lines: (o) => ['BLOCKED = []', '', 'def build_wall():', o.global ? '    global BLOCKED' : '', '    BLOCKED = [(1, 0), (1, 1)]', '', 'build_wall()', 'print(BLOCKED)'],
    *run(o) {
      const wall = '[(1, 0), (1, 1)]';
      yield {line: 0, vars: {BLOCKED: '[]'}, note: 'BLOCKED is an empty list'};
      yield {line: 2, note: 'Python learns the name build_wall'};
      yield {line: 6, enter: {name: 'build_wall', vars: {}}, note: 'calls build_wall'};
      if (o.global) yield {line: 3, waiting: [6], note: 'in here, BLOCKED means the one at the top of the file'};
      yield {line: 4, waiting: [6], ...(o.global ? {vars: {BLOCKED: wall}} : {local: {BLOCKED: wall}}), note: o.global ? 'changes the BLOCKED at the top' : "makes the function's own BLOCKED"};
      yield {line: 6, leave: true, note: o.global ? 'the function is over' : 'the function is over, and its own BLOCKED is gone'};
      yield say(7, o.global ? wall : '[]');
    },
  },

  // append() changes the list that is there. = makes a new name.
  addlist: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      how: {label: 'Line 4', choices: ['BLOCKED = [(2, 0)]', 'BLOCKED.append((2, 0))'], start: 'BLOCKED = [(2, 0)]'},
    },
    lines: (o) => ['BLOCKED = [(1, 0)]', '', 'def found_one():', `    ${o.how}`, '', 'found_one()', 'print(BLOCKED)'],
    *run(o) {
      const add = o.how.includes('append');
      yield {line: 0, vars: {BLOCKED: '[(1, 0)]'}, note: 'one intersection is blocked'};
      yield {line: 2, note: 'Python learns the name found_one'};
      yield {line: 5, enter: {name: 'found_one', vars: {}}, note: 'calls found_one'};
      yield {line: 3, waiting: [5], ...(add ? {vars: {BLOCKED: '[(1, 0), (2, 0)]'}} : {local: {BLOCKED: '[(2, 0)]'}}), note: add ? 'adds to the list that is already there' : "makes the function's own BLOCKED"};
      yield {line: 5, leave: true, note: add ? 'the function is over' : 'the function is over, and its own BLOCKED is gone'};
      yield say(6, add ? '[(1, 0), (2, 0)]' : '[(1, 0)]');
    },
  },

  // Handing a function to a function.
  handover: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      job: {label: 'Line 10', choices: ['try_it(double)', 'try_it(triple)', 'try_it(double())'], start: 'try_it(double)'},
    },
    lines: (o) => ['def double(n):', '    return n * 2', '', 'def triple(n):', '    return n * 3', '', 'def try_it(job):', '    print(job(5))', '', o.job],
    *run(o) {
      yield {line: 0, note: 'Python learns the name double'};
      yield {line: 3, note: 'Python learns the name triple'};
      yield {line: 6, note: 'Python learns the name try_it'};
      if (o.job === 'try_it(double())') {
        yield {line: 9, error: 'TypeError: double() takes 1 positional arguments but 0 were given', note: 'the parentheses call double first, with nothing for n'};
        return;
      }
      const name = o.job.slice(7, -1);
      const [line, v] = name === 'double' ? [1, 10] : [4, 15];
      yield {line: 9, enter: {name: 'try_it', vars: {job: name}}, note: `hands over ${name} itself`};
      yield {line: 7, waiting: [9], note: `job is ${name}, so job(5) calls ${name}(5)`};
      yield {line, waiting: [9, 7], note: `hands back ${v}`};
      yield {line: 7, waiting: [9], print: `${v}`, note: `prints ${v}`};
      yield {line: 9, leave: true, note: 'try_it is over'};
    },
  },

  // The best so far: one look at each thing in a list.
  biggest: {
    view: 'shell',
    showVars: true,
    keepNote: true,
    options: {
      list: {label: 'Line 1', choices: ['[4, 9, 2, 7]', '[9, 4, 2, 7]', '[2, 4, 7, 9]'], start: '[4, 9, 2, 7]'},
    },
    lines: (o) => [`numbers = ${o.list}`, 'best = numbers[0]', 'for n in numbers:', '    if n > best:', '        best = n', 'print(best)'],
    *run(o) {
      const all = JSON.parse(o.list);
      let best = all[0];
      yield {line: 0, vars: {numbers: o.list}, note: 'a list of four numbers'};
      yield {line: 1, vars: {best}, note: `the first one, ${best}, is the best so far`};
      for (const n of all) {
        yield {line: 2, vars: {n}, note: `look at ${n}`};
        const more = n > best;
        yield {line: 3, note: `${n} > ${best} is ${more ? 'True' : 'False'}`};
        if (more) { best = n; yield {line: 4, vars: {best}, note: `${n} is the best so far`}; }
      }
      yield {line: 2, note: 'nothing left in the list, so the loop is over'};
      yield say(5, `${best}`);
    },
  },

  // Two classes that answer to the same name.
  shape: {
    view: 'shell',
    keepNote: true,
    options: {
      last: {label: 'Line 12', choices: ['meet(Dog())', 'meet(Cat())'], start: 'meet(Dog())'},
      cat: {label: 'Line 6', choices: ['speak', 'purr'], names: ['def speak(self):', 'def purr(self):'], start: 'speak'},
    },
    lines: (o) => ['class Dog:', '    def speak(self):', '        return "Woof"', '', 'class Cat:', `    def ${o.cat}(self):`, '        return "Meow"', '', 'def meet(pet):', '    print(pet.speak())', '', o.last],
    *run(o) {
      const dog = o.last.includes('Dog');
      const [name, line, said] = dog ? ['Dog', 2, 'Woof'] : ['Cat', 6, 'Meow'];
      yield {line: 0, note: 'Python learns the class Dog'};
      yield {line: 4, note: 'Python learns the class Cat'};
      yield {line: 8, note: 'Python learns the name meet'};
      yield {line: 11, enter: {name: 'meet', vars: {pet: `a ${name}`}}, note: `makes a ${name} and hands it to meet`};
      if (!dog && o.cat !== 'speak') {
        yield {line: 9, waiting: [11], error: "AttributeError: 'Cat' object has no attribute 'speak'", note: 'a Cat has no speak(), so meet() can\'t use it'};
        return;
      }
      yield {line, waiting: [11, 9], note: `${name}'s speak() hands back "${said}"`};
      yield {line: 9, waiting: [11], print: said, note: `prints ${said}`};
      yield {line: 11, leave: true, note: 'meet is over'};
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
  ...(({x, y, h}) => ({x, y: -y, h, trail: [[x, -y]]}))(PROGRAMS[name].start ? PROGRAMS[name].start(o) : {x: 0, y: 0, h: 0}), vars: {}, printed: [], line: -1, note: '', done: false,
  frames: [], waiting: [], calc: null, error: '', hold: false, stored: '', sense: null, stuck: false, more: false,
  pace: PROGRAMS[name].pace || 1, keepNote: !!PROGRAMS[name].keepNote,
});

// Turn the robot, or drive it along the way it faces.
function shift(w, cm, deg) {
  w.h += deg;
  if (!cm) return;
  w.x += cm * Math.cos(rad(w.h));
  w.y -= cm * Math.sin(rad(w.h));
}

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
    if (!w.error && !w.stuck && !w.keepNote) { w.line = -1; w.note = 'the program is over'; }
    return false;
  }
  w.step = s;
  w.line = s.line;
  w.note = s.note;
  w.wait = PACE.line * w.pace;
  if (s.sense) w.sense = s.sense;
  if (s.stuck) w.stuck = true;
  w.more = !!s.more;
  if (s.roll) w.rolling = {cm: (s.roll.cm || 0) / w.wait, deg: (s.roll.deg || 0) / w.wait, time: w.wait};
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
    w.note = s.print !== undefined ? `looks up ${s.reads.join(' and ')}` : 'works out the right side';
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
  if (s.roll && w.rolling.time > 0) {
    const t = Math.min(dt, w.rolling.time);
    w.rolling.time -= t;
    shift(w, w.rolling.cm * t, w.rolling.deg * t);
    if (w.rolling.cm) w.trail.push([w.x, w.y]);
  }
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
    shift(w, isCm ? d : 0, isCm ? 0 : d);
    if (isCm) w.trail[w.trail.length - 1] = [w.x, w.y];
  }
  if (w.left === 0 && w.wait <= 0) { w.step = null; return true; }
  return false;
}
