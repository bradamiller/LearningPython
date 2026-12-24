"""Module 4, Lesson 4-4 · The Driver.

Stills of the page's animations: scripts/figures/stills/m4b.js.
"""

FIG = './decks/m4/fig/s4-4-'

DECK = {
    'module': 4, 'lesson': 4,
    'doc': 'module-04-manhattan/lesson-04-the-driver',
    'title': 'The Driver',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what the robot does at every intersection on a path',
             'Work out which way to face from two positions',
             'Pick one thing out of a list by its place',
             'Write the loop that drives a path',
         ],
         'notes': '50 to 60 minutes. The robot stays on the desk. The planner is finished, so now '
                  'the driver stub goes. Today the driver learns which way to face. The turning and '
                  'the driving are still only printed.'},

        # --- Discuss · Driving the path ---
        {'kind': 'bullets', 'title': 'Driving the path · Question 1', 'tag': 'Discuss',
         'bullets': [
             'The planner hands you this path: (1, 0), (2, 0), (2, 1), (2, 2), (2, 3)',
             'The robot is at (0, 0), facing North',
             'What are the **first two things** the robot has to do?',
         ],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path.svg',
         'notes': 'Five minutes for the three questions. Leave talk of motors and sensors for '
                  'Lesson 4-6.'},
        {'kind': 'bullets', 'title': 'Answer 1', 'tag': 'Discuss',
         'bullets': ['Turn to face **East**', 'Drive to **(1, 0)**'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path-at-1-0.svg'},

        {'kind': 'bullets', 'title': 'Driving the path · Question 2', 'tag': 'Discuss',
         'bullets': ['The robot is at (1, 0) now',
                     'What does it have to **work out again**?'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path-at-1-0.svg'},
        {'kind': 'bullets', 'title': 'Answer 2', 'tag': 'Discuss',
         'bullets': ['Which way the **next** intersection is',
                     'Compared with the way it\'s facing **now**'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path-at-1-0.svg'},

        {'kind': 'bullets', 'title': 'Driving the path · Question 3', 'tag': 'Discuss',
         'bullets': ['At which intersections does the robot **turn**?'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path.svg'},
        {'kind': 'bullets', 'title': 'Answer 3', 'tag': 'Discuss',
         'bullets': ['At **(0, 0)**, from North to East',
                     'At **(2, 0)**, from East to North'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'path-at-2-0.svg',
         'callout': 'For each intersection on the path: work out which way to face, turn to face '
                    'it, drive there',
         'tone': 'green',
         'notes': 'Write the loop in the green box on the board. Students turn it into code in '
                  'Step 3.'},

        # --- Which way to face? ---
        {'kind': 'table', 'title': 'The four directions have numbers',
         'headers': ['0', '1', '2', '3'],
         'rows': [['North', 'East', 'South', 'West']],
         'row_h': 0.8, 'size': 28,
         'callout': 'They go around **clockwise** from North, so one turn to the right adds 1',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Which way to face?', 'tag': 'Try it',
         'bullets': ['Click an intersection next to the robot',
                     'Then choose the heading that points at it',
                     'Can you get all four directions right on the first press?',
                     '**What did you look at to decide?**'],
         'size': 28, 'split': 0.55, 'figure': FIG + 'heading.svg',
         'notes': 'On the lesson page this is an animation: click one of the four rings, then press '
                  '0 North, 1 East, 2 South or 3 West. A right answer drives the robot there. The '
                  'biggest mix-up in this lesson: x is first in the tuple, but North changes y. Have '
                  'students point at the grid and say "away from me, y goes up."'},

        {'kind': 'table', 'title': 'Fill in the last two columns', 'tag': 'On paper',
         'headers': ['From, to', 'What changes?', 'Heading'],
         'rows': [['(1, 1) to (2, 1)', 'x goes up by 1', '1, East'],
                  ['(1, 1) to (0, 1)', '', ''],
                  ['(1, 1) to (1, 2)', '', ''],
                  ['(1, 1) to (1, 0)', '', '']],
         'row_h': 0.85, 'size': 26},
        {'kind': 'table', 'title': 'Check your table',
         'headers': ['From, to', 'What changes?', 'Heading'],
         'rows': [['(1, 1) to (2, 1)', 'x goes up by 1', '1, East'],
                  ['(1, 1) to (0, 1)', 'x goes down by 1', '3, West'],
                  ['(1, 1) to (1, 2)', 'y goes up by 1', '0, North'],
                  ['(1, 1) to (1, 0)', 'y goes down by 1', '2, South']],
         'row_h': 0.85, 'size': 26,
         'notes': 'Keep this table. Each row becomes one if in Step 2.'},

        {'kind': 'check',
         'question': 'The robot has to go from (1, 3) to (1, 2). Which heading is that?',
         'options': ['0, North', '1, East', '2, South', '3, West'],
         'answer': 2,
         'explanation': 'x stays the same and y goes down by 1. North is away from you, so y gets '
                        'bigger that way. South makes it smaller.'},

        # --- Activity · Build the driver ---
        {'kind': 'code', 'title': 'Paste these above drive_path() (1 of 2)', 'tag': 'Activity',
         'code': '''HEADING_NAMES = ["N", "E", "S", "W"]    # HEADING_NAMES[2] -> "S"

def get_desired_heading(position, next_pos):
    """Return the heading (0-3) that points from position to
    next_pos, which must be one step away."""
    # 1. unpack position into x, y and next_pos into
    #    next_x, next_y
    # 2. one if per row of the table, each returning its
    #    heading. North is: if next_y > y: return 0
    # 3. (optional) none matched: raise ValueError, naming
    #    both positions -- see "Catching mistakes early"
    pass''',
         'code_size': 20,
         'notes': 'Students copy the whole block from the lesson page. Step 3 of the outline is '
                  'optional and is at the end of this deck.'},

        {'kind': 'code', 'title': 'Paste these above drive_path() (2 of 2)', 'tag': 'Activity',
         'code': '''def test_headings():
    for next_pos in [(0, 1), (1, 2), (2, 1), (1, 0)]:
        heading = get_desired_heading((1, 1), next_pos)
        print("(1, 1) to", next_pos, ":", heading, HEADING_NAMES[heading])

def turn_to(current_heading, desired_heading):
    """STUB: pretend the robot turned. Lesson 4-5
    replaces it."""
    print("turning: from", HEADING_NAMES[current_heading],
          "to:", HEADING_NAMES[desired_heading])
    return desired_heading

def fake_track_to_intersection():
    """STUB for track_to_intersection(): print instead of
    driving. Lesson 4-6 swaps in the real one."""
    print("tracking to intersection")''',
         'code_size': 17,
         'notes': 'One test, given in full, and two stubs. The stubs print what the robot will do '
                  'later.'},

        {'kind': 'code', 'title': 'Give drive_path() its new loop', 'tag': 'Activity',
         'code': '''def drive_path(path, current_position, current_heading):
    """Turn and drive through every intersection in path;
    return the final position and heading."""
    for next_pos in path:
        # 1. desired_heading: which way to face next_pos
        # 2. print("moving: from", current_position, "to:", next_pos,
        #          "heading:", HEADING_NAMES[desired_heading])
        # 3. turn: current_heading = turn_to(...)
        # 4. drive there: fake_track_to_intersection()
        current_position = next_pos     # the robot is there now
    return current_position, current_heading''',
         'code_size': 18,
         'callout': 'In `test_delivery()`, the last print shows the letter: '
                    '`HEADING_NAMES[robot_heading]`',
         'tone': 'teal',
         'notes': 'Paste only. Students fill in steps 1 to 4 in Step 3. The new print in '
                  'test_delivery() is on the lesson page, ready to copy.'},

        # Step 1
        {'kind': 'code', 'title': 'Step 1 · A heading\'s letter', 'tag': 'Activity',
         'lead': 'A heading is a number, and a letter is easier to read. `HEADING_NAMES` is a list '
                 'of the four letters.',
         'code': '''HEADING_NAMES = ["N", "E", "S", "W"]
heading = 1
print(HEADING_NAMES[heading])''',
         'code_size': 28,
         'callout': '**Predict:** what does it print when `heading` is 0, 1, 2, 3, and 4?',
         'tone': 'teal',
         'notes': 'On the lesson page this is an animation: choose a heading from 0 to 4 and run '
                  'the program. Have students try all five.'},
        {'kind': 'table', 'title': 'Step 1 · Check your predictions', 'tag': 'Activity',
         'headers': ['heading', 'What it prints'],
         'widths': [1, 4],
         'rows': [['0', '`N`'], ['1', '`E`'], ['2', '`S`'], ['3', '`W`'],
                  ['4', '`IndexError: list index out of range`']],
         'row_h': 0.75, 'size': 26},
        {'kind': 'bullets', 'title': 'How the number picks the letter',
         'bullets': [
             'Everything in a list has a place, called its **index**',
             'The first place is **0**, so four things have the places 0, 1, 2 and 3',
             'There\'s no place 4, so Python stops with an error',
             'A tuple has places too: for `spot = (2, 1)`, `spot[0]` is the x and `spot[1]` is '
             'the y',
         ],
         'size': 28},
        {'kind': 'code', 'title': 'An index can come from a loop',
         'code': '''for i in range(len(HEADING_NAMES)):
    print(i, HEADING_NAMES[i])''',
         'code_size': 28,
         'callout': '`len()` is 4 here, so `range()` counts 0, 1, 2, 3',
         'tone': 'teal',
         'notes': 'It prints 0 N, 1 E, 2 S, 3 W, one pair on each line. range(len(...)) comes back '
                  'in Module 5\'s project, to number the deliveries.'},
        {'kind': 'check',
         'question': 'What does this print?\n`path = [(1, 0), (2, 0), (2, 1)]`\n`print(path[1])`',
         'options': ['`(1, 0)`', '`(2, 0)`', '`0`', '`(2, 1)`'],
         'answer': 1,
         'explanation': 'Places start at 0, so path[1] is the second thing in the list.'},

        # Step 2
        {'kind': 'steps', 'title': 'Step 2 · Write get_desired_heading()', 'tag': 'Activity',
         'steps': [
             'Use your table: one `if` for each row',
             'Set the run line to `test_headings()`. It asks for the four intersections around '
             '(1,\u00a01)',
             'Run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the four answers match your table',
         'tone': 'green',
         'notes': 'More support: keep the heading animation on the projector while they write the '
                  'four if lines. The function trusts that every step goes to a neighbor, because '
                  'test_planner() already showed that.'},
        {'kind': 'code', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'code': '''(1, 1) to (0, 1) : 3 W
(1, 1) to (1, 2) : 0 N
(1, 1) to (2, 1) : 1 E
(1, 1) to (1, 0) : 2 S''',
         'code_size': 28},
        {'kind': 'code', 'title': 'Step 2 · Check your function', 'tag': 'Activity',
         'code': '''def get_desired_heading(position, next_pos):
    """Return the heading (0-3) that points from position to
    next_pos, which must be one step away."""
    x, y = position
    next_x, next_y = next_pos
    if next_y > y: return 0   # North
    if next_x > x: return 1   # East
    if next_y < y: return 2   # South
    if next_x < x: return 3   # West''',
         'code_size': 22,
         'notes': 'A function that looks different and prints the same four lines is fine.'},

        # Step 3
        {'kind': 'steps', 'title': 'Step 3 · Write the drive_path() loop', 'tag': 'Activity',
         'steps': [
             'Fill in steps 1 to 4 of the loop. `turn_to()` hands back the way the robot faces '
             'now, so keep it',
             'The headings of the first delivery are E, E, N, N, N. **On paper,** write the '
             'headings of the second one, from (2,\u00a03) to (1,\u00a00)',
             'Set the run line to `test_delivery()` and run it',
         ],
         'size': 22,
         'callout': '**You\'ve succeeded when** the last line is '
                    '`new position: (0, 0) heading: S`',
         'tone': 'green',
         'notes': 'Also check that every turning: line starts from the heading that the one before '
                  'it ended on.'},
        {'kind': 'table', 'title': 'Step 3 · If it goes wrong', 'tag': 'Activity',
         'headers': ['What you see', 'Where to look'],
         'widths': [1, 1.5],
         'rows': [['Every line says `turning: from N`',
                   'Something was handed back, and nobody kept it'],
                  ['It stops with a `TypeError`',
                   '`get_desired_heading()` handed back nothing. One of its four `if` lines is '
                   'missing or never true']],
         'row_h': 1.2, 'size': 24},
        {'kind': 'figure', 'title': 'Step 3 · The second delivery: W, S, S, S', 'tag': 'Activity',
         'figure': FIG + 'delivery-2.svg',
         'notes': 'On the lesson page this is an animation, inside "Check your run, line by line": '
                  'press One line and compare with your own printout. The picture shows the second '
                  'delivery, finished. Each turning: line starts from the heading the one before it '
                  'ended on.'},
        {'kind': 'code', 'title': 'Step 3 · Check your drive_path()', 'tag': 'Activity',
         'code': '''def drive_path(path, current_position, current_heading):
    """Turn and drive through every intersection in path;
    return the final position and heading."""
    for next_pos in path:
        desired_heading = get_desired_heading(current_position, next_pos)
        print("moving: from", current_position, "to:", next_pos,
              "heading:", HEADING_NAMES[desired_heading])
        current_heading = turn_to(current_heading, desired_heading)
        fake_track_to_intersection()
        current_position = next_pos     # the robot is there now
    return current_position, current_heading''',
         'code_size': 19,
         'notes': 'The complete section is in the page\'s teacher mode.'},
        {'kind': 'bullets', 'title': 'Challenge · Three headings on one trip', 'tag': 'Activity',
         'bullets': [
             'Can you find a stop that makes the robot face **three** different ways on its way '
             'there?',
             'Try some in `DELIVERY_STOPS`, or say why it can\'t be done',
         ],
         'size': 30,
         'notes': 'It can\'t be done. A path goes one way across and then one way up or down, so '
                  'there are two headings at most.'},
        {'kind': 'check',
         'question': 'A student writes `turn_to(current_heading, desired_heading)` with nothing in '
                     'front of it. What would the real robot do?',
         'options': ['Nothing different',
                     'Believe it still faces the way it started, and turn the wrong amount',
                     'Stop at the first intersection',
                     'Drive backwards'],
         'answer': 1,
         'explanation': 'turn_to() hands back the new heading. If nobody keeps it, current_heading '
                        'stays 0, and every turn is worked out as if the robot still faced North.'},

        # Optional
        {'kind': 'bullets', 'title': 'Catching mistakes early', 'tag': 'Optional',
         'bullets': [
             '`get_desired_heading()` expects the next intersection to be **one step away**',
             'When would **none** of the four `if` lines be true?',
         ],
         'size': 30,
         'notes': 'Nothing later depends on this. Skip both slides if time is short.'},
        {'kind': 'code', 'title': 'Catching mistakes early · Answer', 'tag': 'Optional',
         'lead': 'When `next_pos` is the same as `position`: a path that includes the start. Then '
                 'the function hands back `None`, and the program stops somewhere else. Add this as '
                 'its last line:',
         'lead_h': 1.3,
         'code': '    raise ValueError(str(next_pos) + " is not one step from " + str(position))',
         'code_size': 19,
         'callout': '`raise` stops the program **where the problem is** and prints your message',
         'tone': 'green',
         'notes': 'str() turns a position into text. To try it, add '
                  'get_desired_heading((1, 1), (1, 1)) at the end of test_headings(), run it, and '
                  'take it out again. The check catches a step that goes nowhere, but not a diagonal '
                  'or a jump of two.'},

        {'kind': 'cards', 'cards': [
            ('Ships and planes', 'Headings are numbers there too',
             'A pilot flies "heading 090" for East. Those numbers also go clockwise from North, '
             'from 0 to 359.'),
            ('Warehouses', 'Plan here, drive there',
             'In many warehouses, one computer plans the routes, and each robot drives the route '
             'it\'s given.'),
        ]},

        {'kind': 'wrapup',
         'questions': [
             'What does the driver do at every intersection on the path?',
             'How do two positions tell you which way to face?',
             '`HEADING_NAMES` has four things in it. Why is `HEADING_NAMES[4]` an error?',
         ],
         'next': 'Lesson 4-5, how many times to turn',
         'notes': 'Answers: 1. It works out which way to face, turns to face it, and drives there. '
                  '2. One number changes by 1. Which number, and up or down, gives the heading. '
                  '3. The places start at 0, so the last one is 3. Exit ticket: the path is '
                  '[(3, 1), (3, 2), (2, 2)], and the robot is at (3, 0). Write the heading for each '
                  'step. (N, N, W.)'},
    ],
}
