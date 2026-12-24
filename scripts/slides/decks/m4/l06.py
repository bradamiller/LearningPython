"""Module 4, Lesson 4-6 · On the Robot.

Stills of the page's animations: scripts/figures/stills/m4b.js.
"""

FIG = './decks/m4/fig/s4-6-'

DECK = {
    'module': 4, 'lesson': 6,
    'doc': 'module-04-manhattan/lesson-06-on-the-robot',
    'title': 'On the Robot',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Swap a stub for the real function',
             'Say from the printout what the robot should do next',
             'Tell a mistake in the program from a problem on the floor',
             'Run your own set of deliveries',
         ],
         'notes': 'Plan two 50-minute periods. The program already makes five deliveries on the '
                  'screen, and only two lines change. Keep the introduction short, because this is a '
                  'run-and-fix day.'},

        # --- Know what you should see ---
        {'kind': 'figure', 'title': 'What will the robot do next?', 'tag': 'Try it',
         'figure': FIG + 'next.svg',
         'caption': 'The last line says it\'s moving to (2, 1), heading N. The robot faces East.',
         'notes': 'On the lesson page this is an animation: press Run, then Pause at any line (or '
                  'press One line), and have students say what the robot will do next. When they can '
                  'do that every time, they\'re ready to check a real robot against its printout.'},
        {'kind': 'figure', 'title': 'Three turns, and then it drives', 'tag': 'Try it',
         'figure': FIG + 'next-answer.svg',
         'caption': 'It turns clockwise to South, West and North, and drives to (2, 1).',
         'notes': 'Do a few more pauses on the lesson page before you go on.'},
        {'kind': 'check',
         'question': 'The printout was right, but at one corner the robot turns twice and not three '
                     'times. Where do you look first?',
         'options': ['`compute_manhattan_path()`',
                     'The floor: the turn, the tape and the batteries',
                     '`DELIVERY_STOPS`',
                     '`get_desired_heading()`'],
         'answer': 1,
         'explanation': 'The program asked for the right turns, and that part hasn\'t changed since '
                        'it worked on the screen. What\'s new is the real turn.'},

        # --- Activity · Drive the deliveries ---
        {'kind': 'steps', 'title': 'Step 1 · Swap two lines', 'tag': 'Activity',
         'lead': 'You already have the real functions. They\'re in the LINE TRACKING section of '
                 '`robot.py`.',
         'steps': [
             'In `turn_to()`, change `fake_turn_clockwise()` to `turn_clockwise()`',
             'In `drive_path()`, change `fake_track_to_intersection()` to '
             '`track_to_intersection()`',
             'Keep the two fake functions in the file. They let you check a new run on the screen '
             'first',
         ],
         'size': 23,
         'notes': 'Module 3 drove the whole grid with these functions. Students who built the '
                  'LineTrack class in Lesson 2-8 call tracker.turn_clockwise() and '
                  'tracker.track_to_intersection(). Both changed functions are in the page\'s '
                  'teacher mode.'},
        {'kind': 'steps', 'title': 'Step 2 · One delivery', 'tag': 'Activity',
         'steps': [
             'For now, leave only `(2, 3)` in `DELIVERY_STOPS`',
             'Put the robot on (0, 0), facing North, away from you',
             '**Say what it will do** at each intersection, and then press the button',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot stops on (2, 3), facing North',
         'tone': 'green',
         'notes': 'When a robot goes wrong, ask for the printout first. If the printout is wrong, '
                  'the fix is in the code. If it\'s right, the fix is on the floor.'},
        {'kind': 'table', 'title': 'If it doesn\'t, find the first thing that went wrong',
         'tag': 'Activity',
         'headers': ['What you see', 'What to check'],
         'widths': [1, 1.35],
         'rows': [
             ['The first turn went the right way, but it drove along the wrong line',
              'It started on (0, 0), and it faced away from you'],
             ['It turned too few times or too many',
              'The turn missed a line, or stopped at one too early. Go back to `test_turn()` from '
              'Module 2'],
             ['It drove past an intersection', 'The tape there, and the threshold'],
             ['The printout is wrong too',
              'It\'s the program. Put the fakes back, and fix it on the screen'],
         ],
         'row_h': 0.98, 'size': 21,
         'notes': 'Turns end when the sensors find the next line, and not on a timer, so they put '
                  'up with tired batteries and slippery floors better than you\'d expect. If a turn '
                  'goes past its line, look at the first part of turn_clockwise(), where the robot '
                  'turns before it starts looking.'},
        {'kind': 'steps', 'title': 'Step 3 · All five', 'tag': 'Activity',
         'steps': [
             'Put the five stops back',
             '**Predict** where the robot ends up, and which way it will face',
             'Run it',
         ],
         'size': 26,
         'callout': '**You\'ve succeeded when** the robot visits all five stops and parks where you '
                    'predicted',
         'tone': 'green',
         'notes': 'It parks on (0, 0), facing South, as the printout says. Charge between runs: '
                  'five deliveries take 26 quarter turns. More support: let a pair run one delivery '
                  'at a time and move the robot back by hand. When a robot finishes the whole run, '
                  'let the class watch.'},
        {'kind': 'steps', 'title': 'Step 4 · Your own deliveries', 'tag': 'Activity',
         'steps': [
             'Choose at least four stops, and finish at (0, 0)',
             'Print the run with the fakes first',
             'Then drive it',
         ],
         'size': 26},

        # --- Challenge ---
        {'kind': 'figure', 'title': 'Challenge · Turn the shorter way', 'tag': 'Optional',
         'figure': '/img/lesson-m4-06/turn-shortcut-xy.svg',
         'caption': 'Three turns to the right, or one to the left. Change `turn_to()` so that it '
                    'turns whichever way is **shorter**.'},
        {'kind': 'steps', 'title': 'Challenge · Turn the shorter way', 'tag': 'Optional',
         'steps': [
             '**On paper:** the robot faces North, 0. For each of the four headings it might want, '
             'how many turns is it to the right, and how many to the left? When is left shorter?',
             '**On the screen:** add a `fake_turn_counterclockwise()` that prints '
             '`turning counterclockwise`, and use the fakes. The five deliveries took 26 quarter '
             'turns. How many now?',
             '**On the robot:** swap in `turn_clockwise()` and `turn_counterclockwise()`',
         ],
         'size': 21,
         'callout': 'No other function changes, because no other function knows how `turn_to()` '
                    'does its job',
         'tone': 'teal',
         'notes': 'Left is shorter in exactly one case: the wanted heading is one step to the left, '
                  '(current_heading + 3) % 4. Turning around is a tie. The five deliveries now take '
                  '10 quarter turns, and other versions are right too if they also get 10. Watch for '
                  'a version that turns left and then also loops, because it forgot to update '
                  'current_heading. A finished version is in the page\'s teacher mode.'},

        # --- Rubric ---
        {'kind': 'table', 'title': 'The rubric',
         'headers': ['Category', 'Points', 'What it takes'],
         'widths': [2.3, 1, 7.9],
         'rows': [
             ['Planner', '10', '`compute_manhattan_path()` correct for any start and destination; '
              '`test_planner()` passes'],
             ['Driving functions', '15', 'Correct `get_desired_heading()`, `turn_to()`, '
              '`drive_path()`; parked on the cross at every arrival; pose returned'],
             ['Main program', '10', '`test_delivery()`: 4+ destinations, assigns '
              '`robot_position, robot_heading` from `drive_path()`'],
             ['Screen run', '5', 'The full run checked on screen with the stubs before the robot '
              'drove'],
             ['Robot demo', '10', 'Physically visits all destinations with the turns the printout '
              'predicted'],
         ],
         'row_h': 0.85, 'size': 20,
         'notes': 'If a pair finishes early: drive the stops in the order that takes the fewest '
                  'turns, count the intersections and turns as the robot drives, or do the class '
                  'extension on the next slides.'},

        # --- Optional extension ---
        {'kind': 'figure', 'title': 'The Navigator class, and what self really is',
         'tag': 'Optional',
         'figure': FIG + 'houses.svg',
         'caption': 'The plan says what painting is. The address says which house. In '
                    '`elm.paint()`, `self` is 48 Elm.',
         'notes': 'For students who did the Module 2 class extensions. In Lesson 2-7, the class was '
                  'a blueprint and the objects were the houses built from it. New here: every house '
                  'has an address.'},
        {'kind': 'bullets', 'title': 'self is the address of one object', 'tag': 'Optional',
         'bullets': [
             'A method is a work order written once for every house, with a **blank for the '
             'address**',
             'So `self` is the first parameter in the `def`, and it isn\'t in the call: Python '
             'fills in the blank',
             '`def paint():` with no `self`: "takes 0 positional arguments but 1 was given"',
             '`color` instead of `self.color`: "NameError: name \'color\' is not defined"',
         ],
         'size': 27,
         'notes': 'The first error: Python tried to fill in the blank and found none. The second: a '
                  'color with no address attached.'},
        {'kind': 'code', 'title': 'The Navigator keeps its own record', 'tag': 'Optional',
         'code': '''class Navigator:
    def __init__(self, start, heading):
        self.position = start
        self.heading = heading
        self.line_track = LineTrack()        # has-a LineTrack''',
         'code_size': 23,
         'callout': '`get_desired_heading()`, `turn_to()` and `drive_path()` become its methods. '
                    'They read and update `self.position` and `self.heading`',
         'tone': 'teal',
         'notes': 'This is only the constructor. The whole skeleton, with an outline for each '
                  'method, is on the lesson page. Students paste it in place of the three functions, '
                  'keep HEADING_NAMES and their tests, and move their bodies into the methods. '
                  '"Check your Navigator" on the page has the finished methods.'},
        {'kind': 'bullets', 'title': 'The main program with a Navigator', 'tag': 'Optional',
         'bullets': [
             '**With functions,** the pose goes into every call and is assigned back from every '
             'return. Forget once and the robot plans from the wrong place',
             '**With the class,** the navigator owns the pose. There is nothing to pass back and '
             'nothing to forget',
         ],
         'size': 23, 'split': 0.42,
         'code': '''navigator = Navigator((0, 0), 0)
for delivery_destination in DELIVERY_STOPS:
    path = compute_manhattan_path(
        navigator.position, delivery_destination)
    navigator.drive_path(path)''',
         'code_size': 18,
         'callout': 'From here on, use your class: `navigator.drive_path(path)`',
         'tone': 'green',
         'notes': 'Where a later lesson says drive_path(path, robot_position, robot_heading), '
                  'these students write navigator.drive_path(path). Where it reads robot_position, '
                  'they read navigator.position. The lesson page shows both programs side by side.'},

        {'kind': 'wrapup',
         'questions': [
             'Which two lines changed today?',
             'The robot does something wrong. What do you look at first, and why?',
             'Why did you write the main program first and the robot part last?',
         ],
         'next': 'Module 5, where some intersections are blocked',
         'notes': 'Answers: 1. The call in turn_to() and the call in drive_path(). The fakes became '
                  'the real functions. 2. The printout. It tells you whether the mistake is in the '
                  'program or on the floor. 3. The whole program could run from the first day, and '
                  'each part was checked as it was added. When the robot came in, only the driving '
                  'was new. Exit ticket: write the line that makes an empty list called seen, the '
                  'line that adds the position 3 across and 1 up, and the line that prints that '
                  'position. (seen = [], seen.append((3, 1)), print(seen[0]).) A student who has all '
                  'three is ready for Module 5. In Module 5 a new planner takes over, and the driver '
                  'stays as it is.'},
    ],
}
