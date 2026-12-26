"""Module 4, Lesson 4-1 · The Main Program. Stills: scripts/figures/stills/m4a.js."""

FIG = './decks/m4/fig/'

DECK = {
    'module': 4, 'lesson': 1,
    'doc': 'module-04-manhattan/lesson-01-the-main-program',
    'title': 'The Main Program',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Store a position on the grid as one value',
             'Use stubs, so a program runs before its parts are written',
             'Keep both of the values that a function hands back',
             'Run the same code for each thing in a list',
         ],
         'notes': '55 to 65 minutes, robot on the desk. It opens with 10 minutes on paper: students '
                  'label the grid worksheet. Then the whole program runs in this first coding '
                  'lesson. Every lesson after it replaces one stub and runs the same test. Tuples, '
                  'two return values and lists get a sentence or two where they are needed. Don\'t '
                  'expand on them: append() comes in 4-2, == in 4-3 and indexing in 4-4.'},

        {'kind': 'figure', 'title': 'Today: the main program',
         'figure': FIG + 'topdown-decomp-2.svg', 'crop': (0, 0, 1, 0.54),
         'caption': 'The planner and the driver don\'t exist yet, so **stubs** stand in for them. '
                    'The program runs, and the robot never moves.'},

        # --- Label the grid (paper) ---
        {'kind': 'figure', 'title': 'Label every intersection on the grid', 'tag': 'Activity',
         'figure': '/img/lesson-m4-01/coordinate-axes.svg',
         'caption': 'x increases to the right and y increases up, both from (0, 0), the corner '
                    'nearest you.',
         'notes': 'Hand out the grid worksheet (linked on the lesson page), one per student. '
                  'They write the (x, y) for every dot; the far corner, top-right, should be '
                  '(3, 3). If students mix up the order, have them stand at the near edge of a '
                  'real grid and say "across, then away" as they point.'},

        {'kind': 'bullets', 'title': 'The worksheet\'s three questions', 'tag': 'Activity',
         'bullets': [
             'What\'s the bottom-right corner\'s coordinate?',
             'If the robot is at (2, 1), what\'s directly to its left? Directly below it, '
             'toward you?',
             'From (1, 1) to (3, 0): how many steps across, how many up or down?',
         ],
         'callout': 'Keep the sheet. It\'s a handy grid for drawing paths in the next lessons.',
         'tone': 'teal', 'size': 26},

        {'kind': 'bullets', 'title': 'Check your answers', 'tag': 'Activity',
         'bullets': [
             'Bottom-right corner: **(3, 0)**, all the way across, no steps away',
             'Left of (2, 1): **(1, 1)**. Below it: **(2, 0)**',
             'From (1, 1) to (3, 0): **2 across, 1 down**',
         ],
         'callout': 'Moving left or right changes x. Moving toward or away from you changes y.',
         'tone': 'green', 'size': 26,
         'notes': 'Go over these once the sheets are in. Early finishers can draw two different '
                  'shortest routes from (0, 0) to (2, 3) on the sheet.'},

        {'kind': 'steps', 'title': 'The plan, in words', 'tag': 'Plan',
         'lead': 'The robot starts at (0, 0), facing North. For each delivery it will:',
         'steps': [
             '**plan** the path from where it is now',
             '**drive** the path',
         ],
         'size': 28},

        {'kind': 'bullets', 'title': 'Two deliveries: question', 'tag': 'Discuss',
         'bullets': [
             'The first delivery goes to (2, 3), and the second to (1, 0)',
             'Where does the second path start?',
             'What does the program have to remember between the two?',
         ],
         'figure': FIG + 's4-1-two-stops.svg', 'split': 0.55, 'size': 30,
         'notes': 'Let pairs talk before you go on.'},

        {'kind': 'bullets', 'title': 'Two deliveries: answer', 'tag': 'Discuss',
         'bullets': [
             'The second path starts at **(2, 3)**, where the first one ended',
             'The program has to remember **where the robot is** and **which way it faces**',
         ],
         'figure': FIG + 's4-1-after-first.svg', 'split': 0.55, 'size': 30,
         'notes': 'Those are the two variables the main program keeps.'},

        # --- the code to paste ---
        {'kind': 'code', 'title': 'The planner stub', 'tag': 'Activity',
         'lead': 'Paste the lesson page\'s code into `robot.py`, above `RUN` and after your Module 3 '
                 'code. First part:',
         'code': '''
# ===== MANHATTAN PLANNER =====
# Plans a route across the grid: given where the robot is and
# where it should go, returns the list of (x, y) tuples to
# drive to. Nothing in here touches a sensor or a motor.

def compute_manhattan_path(start, destination):
    """STUB: a pretend path that jumps straight to the
    destination. Lesson 4-2 replaces it."""
    print("computing path from:", start, "to:", destination)
    return [destination]
''',
         'code_size': 20,
         'notes': 'Students copy the whole block from the lesson page. It has three parts, one on '
                  'each of these slides.'},

        {'kind': 'code', 'title': 'The driver stub', 'tag': 'Activity',
         'code': '''
# ===== NAVIGATOR =====
# Drives a planned path, one intersection at a time, and hands
# back where the robot ended up and which way it faces.

def drive_path(path, current_position, current_heading):
    """STUB: pretend to drive -- just jump to each
    intersection in path. Lesson 4-4 replaces it."""
    for next_pos in path:
        print("moving: from", current_position, "to:", next_pos)
        current_position = next_pos
    return current_position, current_heading
''',
         'code_size': 21},

        {'kind': 'code', 'title': 'The main program, still an outline', 'tag': 'Activity',
         'code': '''
# --- The main program: the delivery run ---

def test_delivery():
    # 1. robot_position starts at (0, 0); robot_heading
    #    starts at 0, North
    # 2. plan the path from robot_position to (2, 3),
    #    and print it
    # 3. drive it, and assign the pose it hands back
    # 4. print "new position:", robot_position,
    #          "heading:", robot_heading
    pass
''',
         'code_size': 20,
         'callout': 'Set the run line to `test_delivery()`. Before every run, **write down what you '
                    'expect to see**.',
         'tone': 'orange',
         'notes': 'The program only prints, so students compare the printout with what they wrote.'},

        # --- Step 1 ---
        {'kind': 'bullets', 'title': 'Step 1 · One position, one value', 'tag': 'Activity',
         'bullets': [
             'Python can keep both numbers of a position in **one** value: `(2, 3)`',
             'That\'s called a **tuple**',
             'x comes first, so `(2, 3)` and `(3, 2)` are two different intersections',
         ],
         'figure': FIG + 's4-1-two-spots.svg', 'split': 0.5, 'size': 28},

        {'kind': 'code', 'title': 'Step 1 · Plan one delivery', 'tag': 'Activity',
         'lead': 'Replace `pass` with the first two parts of the outline:',
         'code': '''
    robot_position = (0, 0)
    robot_heading = 0               # facing North
    path = compute_manhattan_path(robot_position, (2, 3))
    print(path)
''',
         'code_size': 22,
         'callout': 'Read the planner stub. **Predict:** which two lines will this print?',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 1 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(2, 3)]
''',
         'code_size': 26,
         'callout': 'The stub prints the first line, and `print(path)` prints the second',
         'tone': 'green',
         'notes': 'A real path has an entry for every intersection on the way. This pretend one jumps '
                  'straight to the end, and that\'s all the main program needs today.'},

        # --- Step 2 ---
        {'kind': 'figure', 'title': 'Step 2 · The robot\'s pose', 'tag': 'Activity',
         'figure': '/img/lesson-m4t-01/pose-robot.svg',
         'caption': 'The driver hands back two things: where the robot is, and which way it faces. '
                    'Together they\'re the **pose**.',
         'notes': 'The headings get their numbers in Lesson 4-4. Until then, 0 is North.'},

        {'kind': 'code', 'title': 'Step 2 · Drive it', 'tag': 'Activity',
         'lead': 'Two values come back, so give each one a variable, in the same order. Add these '
                 'lines:',
         'code': '''
    robot_position, robot_heading = drive_path(
        path, robot_position, robot_heading)
    print("new position:", robot_position, "heading:", robot_heading)
''',
         'code_size': 20,
         'callout': '**Predict:** what will the two new lines print?',
         'tone': 'orange',
         'notes': 'A ValueError about unpacking means there are more names on the left than values '
                  'coming back, or fewer.'},

        {'kind': 'code', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(2, 3)]
moving: from (0, 0) to: (2, 3)
new position: (2, 3) heading: 0
''',
         'code_size': 24,
         'callout': 'The heading is still 0, because the driver stub never turns',
         'tone': 'green'},

        # --- Step 3 ---
        {'kind': 'steps', 'title': 'Step 3 · A second delivery', 'tag': 'Activity',
         'steps': [
             'Copy the lines that plan, print, drive and print',
             'Paste the copy under them',
             'In the copy, change `(2, 3)` to `(1, 0)`',
         ],
         'size': 26,
         'callout': '**Predict:** where will the second path start?',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 3 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(2, 3)]
moving: from (0, 0) to: (2, 3)
new position: (2, 3) heading: 0
computing path from: (2, 3) to: (1, 0)
[(1, 0)]
moving: from (2, 3) to: (1, 0)
new position: (1, 0) heading: 0
''',
         'code_size': 21,
         'callout': 'The second path starts at (2, 3), where the first one ended',
         'tone': 'green',
         'notes': 'Ask: "Your copy never says (2, 3). How did the program know?" The next slide is '
                  'the same question in a smaller program.'},

        {'kind': 'code', 'title': 'Step 3 · How did the program know?', 'tag': 'Activity',
         'lead': 'What will this print? What if the last two lines only said `drive_to(...)`, with nothing '
                 'in front?',
         'code': '''
def drive_to(destination, position):
    print("moving: from", position, "to:", destination)
    position = destination
    return position

robot_position = (0, 0)
robot_position = drive_to((2, 3), robot_position)
robot_position = drive_to((1, 0), robot_position)
''',
         'code_size': 21,
         'callout': '**Predict** where the second move starts, both ways',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: press Run, then choose "just call it" and '
                  'run it again. Watch robot_position.'},

        {'kind': 'figure', 'title': 'Step 3 · Keep what comes back', 'tag': 'Activity',
         'figure': FIG + 's4-1-keep-or-lose.svg',
         'caption': 'The function\'s own `position` is gone when it finishes. `return` hands the new '
                    'position back, and assigning it to a variable keeps it.',
         'notes': 'A call with nothing in front of it is the most common Module 4 bug. On the floor '
                  'it shows up on the second delivery, when the robot drives a path that starts '
                  'somewhere else.'},

        {'kind': 'check',
         'question': 'A student writes `drive_path(path, robot_position, robot_heading)` on its own '
                     'line, with nothing in front of it. What happens on the next delivery?',
         'options': ['Nothing is wrong. `drive_path()` changes `robot_position` itself',
                     'The path is planned from the old position',
                     'Python stops with an error',
                     'The robot drives the first path again'],
         'answer': 1,
         'explanation': '`drive_path()` handed back the new pose, but nobody kept it. '
                        '`robot_position` still holds the old position, so the next path starts '
                        'from there.'},

        # --- Step 4 ---
        {'kind': 'bullets', 'title': 'Step 4 · Five deliveries: question', 'tag': 'Discuss',
         'bullets': [
             'There are three more stops: (3, 1), (2, 2) and home to (0, 0)',
             'How much code would **fifty** deliveries need?',
             'What\'s different from one copy to the next?',
         ],
         'size': 30,
         'notes': 'If someone suggests range(5), it\'s a good idea: it repeats the code, but it gives '
                  'numbers and not stops.'},

        {'kind': 'bullets', 'title': 'Step 4 · Five deliveries: answer', 'tag': 'Discuss',
         'bullets': [
             'Only the **destination** changes',
             'So keep the destinations together in a **list**, and write the delivery once',
         ],
         'size': 30},

        {'kind': 'code', 'title': 'Step 4 · A list and a loop', 'tag': 'Activity',
         'lead': 'A list has square brackets around it and commas between the things in it. A `for` '
                 'loop takes them one at a time, in order.',
         'lead_h': 1.1,
         'code': '''
stops = [(2, 3), (1, 0)]
for stop in stops:
    print("deliver to", stop)
print("done")
''',
         'code_size': 26,
         'callout': '**Predict:** what does it print? What if the first line says `stops = []`?',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: press Run, then choose three stops, or '
                  'no stops.'},

        {'kind': 'table', 'title': 'Step 4 · Check your prediction', 'tag': 'Activity',
         'headers': ['First line', 'It prints'],
         'widths': [4, 6], 'row_h': 0.8, 'size': 24,
         'rows': [
             ['`stops = [(2, 3), (1, 0)]`', '`deliver to (2, 3)`, `deliver to (1, 0)`, `done`'],
             ['`stops = []`', '`done`'],
         ],
         'callout': 'The body runs once for each thing in the list',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 4 · Your delivery loop', 'tag': 'Activity',
         'lead': 'Put your list above `def test_delivery():`. Then rewrite `test_delivery()` with '
                 '**one** copy of the delivery, inside a loop over the list. Call the loop\'s '
                 'variable `delivery_destination`.',
         'lead_h': 1.3,
         'code': '''
DELIVERY_STOPS = [(2, 3), (1, 0), (3, 1), (2, 2), (0, 0)]
''',
         'code_size': 22,
         'callout': '**Success:** 20 lines, every path starts where the last one ended, and the last '
                    'line is `new position: (0, 0) heading: 0`',
         'tone': 'green',
         'notes': 'Some students will paste all five copies anyway. Let them run it, and use the '
                  'printout to check the loop. The whole program is in the page\'s teacher mode.'},

        {'kind': 'code', 'title': 'Step 4 · Check your test_delivery()', 'tag': 'Activity',
         'code': '''
def test_delivery():
    robot_position = (0, 0)
    robot_heading = 0               # facing North
    for delivery_destination in DELIVERY_STOPS:
        path = compute_manhattan_path(robot_position, delivery_destination)
        print(path)
        robot_position, robot_heading = drive_path(
            path, robot_position, robot_heading)
        print("new position:", robot_position, "heading:", robot_heading)
''',
         'code_size': 19,
         'callout': '**Challenge:** add a stop of your own. How many lines of `test_delivery()` do '
                    'you have to change?',
         'tone': 'orange',
         'notes': 'The two starting lines stay above the loop. Inside it, they would send the robot '
                  'back to (0, 0) before every delivery. Challenge answer: none. Only the list '
                  'changes.'},

        {'kind': 'check',
         'question': 'A list called `stops` holds four tuples. How many times does the body of this '
                     'loop run? `for stop in stops:`, then `print(stop)`',
         'options': ['Once', 'Four times', 'Eight times', 'Five times'],
         'answer': 1,
         'explanation': 'Once for each thing in the list. Each tuple is one thing, even though it has '
                        'two numbers in it.'},

        {'kind': 'cards',
         'cards': [
             ('Deliveries', 'A day\'s stops',
              'A delivery van\'s computer keeps the day\'s addresses in a list, and plans each trip '
              'from the last one.'),
             ('Movies', 'Stand-ins',
              'A stand-in takes an actor\'s place while the crew sets up the lights. A stub does '
              'that for a function.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'How does Python store a position?',
             'Why does a stub print something?',
             'Why does the drive line start with `robot_position, robot_heading =`?',
             'When is a list and a loop better than copies?',
         ],
         'next': 'the planner stops pretending',
         'notes': 'Answers: 1. As a tuple, with x first. 2. So you can see that it was called, and '
                  'with what. 3. The new pose only gets back to the main program if it\'s assigned '
                  'to a variable. Otherwise the next path starts in the wrong place. 4. When the '
                  'copies would be the same except for one value. Exit ticket: write a list of three '
                  'stops, and the loop line that goes through it.'},
    ],
}
