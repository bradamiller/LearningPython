# The square's loop is in the page's teacher copy only. Keep it off the slides, and don't
# use square-run.svg, square-path-xy.svg or square-buildup.svg: all three spell it out.
DECK = {
    'module': 3, 'lesson': 3,
    'doc': 'module-03-grid-driving/lesson-03-final-project',
    'title': 'Final Project',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Find the part of a route that repeats, and put it in a loop',
             'Build a program one tested step at a time',
             'Tune a robot until its route ends where it began',
         ],
         'notes': '50 to 60 minutes. The Module 3 project.'},

        # ---- The mission
        {'kind': 'bullets', 'title': 'The mission: drive a square',
         'lead': 'Each side is two intersections long, with a right turn at every corner. Your program '
                 'has to:',
         'lead_h': 1.2, 'size': 26,
         'bullets': [
             'drive the square with a loop, not four copies of the same lines',
             'print which side it\'s on',
             'finish on the intersection where it started, facing the same way',
         ],
         'notes': 'Grading: a 50-point rubric works well, with ten points each for using the earlier '
                  'functions unchanged, using a loop, driving all four sides, finishing at the start, '
                  'and printing the side.'},

        {'kind': 'bullets', 'title': 'Predict: where is it on side 3?',
         'split': 0.55, 'size': 28,
         'bullets': [
             'The robot starts here, and `SIDE` is 2',
             'The shell says `Side 3 of 4`',
             'Where is the robot? Which way does it face?',
         ],
         'figure': './decks/m3/fig/s3-3-square-start.svg',
         'notes': 'On the lesson page this is an animation: leave SIDE at 2 and press Run. The '
                  'program\'s lines are hidden there, because writing them is the project.'},

        {'kind': 'figure', 'title': 'The third side starts at the opposite corner',
         'figure': './decks/m3/fig/s3-3-side-3.svg',
         'caption': 'Two sides are done. The robot faces you, ready to drive the third.'},

        {'kind': 'bullets', 'title': 'What if SIDE is 3?',
         'size': 28,
         'bullets': [
             'Change `SIDE` and run it again',
             'What changes in the shell?',
             'What doesn\'t?',
         ],
         'notes': 'On the lesson page, choose 1 or 3 for SIDE, then press Run.'},

        {'kind': 'figure', 'title': 'SIDE = 3',
         'figure': './decks/m3/fig/s3-3-side-setting-3.svg',
         'caption': 'Still four sides. Each one now has three intersections to count.'},

        {'kind': 'check',
         'question': 'The robot turns right four times on its way around. How far has it turned in all?',
         'options': ['90 degrees', '180 degrees', '270 degrees', '360 degrees'],
         'answer': 3,
         'explanation': 'Four quarter turns are one full turn. That\'s why it finishes facing the way it '
                        'started.'},

        # ---- Plan
        {'kind': 'code', 'title': 'Plan before you build', 'tag': 'Activity',
         'lead': 'Paste this in at the end of the GRID DRIVING section:',
         'lead_h': 0.65,
         'code': '''# --- Final project ---
# A square: four sides of SIDE intersections, with a right
# turn at every corner, back to the start.
SIDE = 2                 # intersections on each side

def test_one_side():
    # one side of the square and its corner
    pass

def test_square():
    # the project
    pass''',
         'code_size': 19},

        {'kind': 'bullets', 'title': 'The whole square on paper', 'tag': 'Activity',
         'lead': 'Write one line for each drive and each turn, the way you did in Lesson 3-2. Then '
                 'answer these:',
         'lead_h': 1.2, 'size': 26,
         'bullets': [
             'Which lines are the same every time? Draw a box around one set of them',
             'How many times does the box repeat?',
             'Which part of the message `Side 3 of 4` changes?',
         ],
         'notes': 'Look for a box with two lines in it, a drive and a right turn, that repeats four '
                  'times. Some teams leave out the last turn, because the robot is already back. They '
                  'have noticed something real: ask which way it faces at the end, and what the loop '
                  'would look like without it. More support: give a team the plan with the box already '
                  'drawn.'},

        # ---- Build
        {'kind': 'steps', 'title': 'Step 1 · One side',
         'steps': [
             'Write `test_one_side()`, using `SIDE` for the number',
             'Start the robot on a corner of the square, facing along the first side, and run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** it stops on the next corner, facing along the second '
                    'side',
         'tone': 'green',
         'notes': 'Hold teams to the steps. Most trouble with a whole square is one bad turn, and it is '
                  'much easier to see here.\n'
                  'What usually needs tuning: the turn goes past the line (the first part of the turn '
                  'is too long, or TURN_EFFORT is too high); the robot turns beside the intersection '
                  '(the 8.75 cm in track_to_intersection() does not match this robot); it loses the '
                  'line on a long side (BASE_EFFORT is too high).'},

        {'kind': 'steps', 'title': 'Step 2 · Two sides',
         'steps': [
             'Write `test_square()` with a loop, but make it repeat only twice',
             'Mark the floor where you think the robot will stop, and run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** it stops on the opposite corner of the square, and the '
                    'shell printed two sides',
         'tone': 'green',
         'notes': 'The loop is the graded work, so the page has no answer for students to open. The '
                  'solution is in the page\'s teacher mode.'},

        {'kind': 'steps', 'title': 'Step 3 · The whole square',
         'steps': [
             'Make it repeat four times, and run it',
             'If it gets lost on the way, find the first drive or turn that went wrong, and test that '
             'function by itself',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot finishes where it started, facing the way it '
                    'started',
         'tone': 'green',
         'notes': 'On real tape, finishing on the right intersection is success, even if the robot is a '
                  'little crooked.'},

        {'kind': 'steps', 'title': 'Step 4 · Every time',
         'steps': [
             'Run it three times in a row without touching the code',
             'Fix whatever goes wrong most often',
             'Write down what you changed',
         ],
         'size': 24,
         'notes': 'Reward the tuning.'},

        {'kind': 'check',
         'question': 'A team\'s robot drives three sides and stops. The shell says Side 1, Side 2 and '
                     'Side 3. What should they check first?',
         'options': ['Whether `turn_clockwise()` turns too far',
                     'The number in `range()`',
                     'The number in `SIDE`',
                     'Whether the battery is low'],
         'answer': 1,
         'explanation': 'The robot did everything the program told it to, three times. The loop has to '
                        'run four times.'},

        # ---- Make it your own, reflect
        {'kind': 'cards', 'title': 'Make it your own: choose one', 'tag': 'Activity',
         'cards': [
             ('Option A', 'The other way around', 'Drive the same square with left turns. Where does it '
                                                  'have to start?'),
             ('Option B', 'A rectangle', 'Two sides are longer than the other two. What repeats now, and '
                                         'how many times?'),
             ('Option C', 'There and back', 'Drive the square one way, turn around, and drive it again '
                                            'the other way.'),
         ],
         'notes': 'Plan it on paper first. A: change the turn, and start on the bottom-right corner, so '
                  'there is grid to the left. B: it repeats twice, with two sides in each pass; the '
                  'code is in the page\'s teacher mode. C: after the first square, one '
                  'turn_clockwise() points the robot along the side it just came back on, and after '
                  'that every turn is to the left. Turning all the way around first would point it off '
                  'the grid. Let students find that out on paper.'},

        {'kind': 'wrapup', 'title': 'Show it and reflect', 'tag': 'Activity',
         'questions': [
             'What went wrong most often, and how did you fix it?',
             'In Module 1 you drove a square with `straight()` and `turn()`. Which square ends closer '
             'to where it started? Why?',
             'Someone tapes a grid with much bigger squares. What do you have to change in your '
             'program?',
         ],
         'notes': 'The grid square ends closer, because every line and intersection puts the robot back '
                  'on track, while small errors add up with distances and angles. On a bigger grid, '
                  'nothing has to change.'},

        {'kind': 'bullets', 'title': 'Wrap-up',
         'size': 28,
         'bullets': [
             'You wrote one new driving function in this module, and it drives any route on the grid',
             'But you had to plan every route yourself',
         ],
         'callout': 'In Module 4 you\'ll name an intersection, and the robot will work out the way there',
         'tone': 'green',
         'notes': 'Next: Module 4. Students write "go to (2, 3)", and the program plans the drives and '
                  'turns.'},
    ],
}
