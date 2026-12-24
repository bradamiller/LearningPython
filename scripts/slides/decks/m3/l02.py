DECK = {
    'module': 3, 'lesson': 2,
    'doc': 'module-03-grid-driving/lesson-02-turning-on-the-grid',
    'title': 'Turning on the Grid',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Describe a route as drives and turns',
             'Predict where a list of calls takes the robot',
             'Plan a route on paper, and turn the plan into code',
             'Find the line that\'s wrong when the robot ends up in the wrong place',
         ],
         'notes': '45 to 55 minutes. There is no new function to write: a route is a list of calls to '
                  'the functions students already have.'},

        # ---- Can you get to A, B and C?
        {'kind': 'bullets', 'title': 'Can you get to A, B and C?',
         'split': 0.55,
         'lead': 'A route with three lines: a drive, a turn and another drive.',
         'lead_h': 1.0, 'size': 24,
         'bullets': [
             'Choose the two numbers (1, 2 or 3), and which way to turn',
             'Reach **A**. Then do the same for **B** and **C**',
             'Each letter is just above and to the right of its intersection',
         ],
         'figure': './decks/m3/fig/s3-2-route-start.svg',
         'callout': 'Say your plan out loud before you press Run',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose Leg 1, Corner and Leg 2, then press '
                  'Run. Students who mix up the turns can stand on the grid, face the way the robot '
                  'faces, and turn themselves.'},

        {'kind': 'figure', 'title': 'Check your three routes',
         'figure': './decks/m3/fig/s3-2-route-a-b.svg',
         'caption': '**C:** you can\'t get there with these three lines. The robot would have to turn '
                    '**before** it drives.'},

        {'kind': 'bullets', 'title': 'Which way is clockwise now?',
         'split': 0.55, 'size': 28,
         'bullets': [
             'The robot has turned to its left',
             '"Clockwise" is still the same turn',
             'Is it still toward the right side of the grid?',
         ],
         'figure': './decks/m3/fig/s3-2-facing-left.svg',
         'notes': 'Let students stand on the grid and try it.'},

        {'kind': 'bullets', 'title': 'Clockwise is from the robot\'s point of view',
         'split': 0.55, 'size': 28,
         'bullets': [
             'No. A robot facing left turns clockwise to face **away from you**',
             'Clockwise is always to the **robot\'s** right',
         ],
         'figure': './decks/m3/fig/s3-2-facing-left-turned.svg',
         'notes': 'Lesson 4-4 gives the four directions numbers for this reason.'},

        {'kind': 'check',
         'question': 'The robot is on an intersection, facing away from you. Where does this whole '
                     'route take it?\n`drive_intersections(3)`, `turn_clockwise()`, `drive_intersections(2)`',
         'options': ['Back to where it started',
                     '3 intersections away from you, then 2 to the right',
                     '2 intersections away from you, then 3 to the right',
                     '3 intersections away from you, then 2 to the left'],
         'answer': 1,
         'explanation': 'The first drive takes it 3 intersections away from you. Clockwise turns it to '
                        'its right, and the last drive takes it 2 that way.'},

        # ---- Turning around
        {'kind': 'code', 'title': 'Turning around',
         'lead': 'On your circle, one `turn_clockwise()` brought the robot back the way it came. '
                 '**Predict** how many turns it takes here.',
         'lead_h': 1.15, 'size': 24,
         'code': 'drive_intersections(1)\nturn_clockwise()\ndrive_intersections(1)',
         'code_size': 26,
         'callout': 'Where does the robot go with 1 turn? With 2, 3 and 4?',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose Turns, then press Run. Run all four.'},

        {'kind': 'figure', 'title': 'Two turns bring it back',
         'figure': './decks/m3/fig/s3-2-around.svg',
         'caption': 'A turn always ends at the next line. On the circle that was the line behind the '
                    'robot. On the grid there\'s a line every 90 degrees.',
         'notes': '1 turn: a quarter turn, to the right. 2 turns: back the way it came. 3 turns: to the '
                  'left, the same as one turn_counterclockwise(). 4 turns: all the way around, so the '
                  'robot carries on the way it was going.'},

        # ---- Activity
        {'kind': 'code', 'title': 'Drive an L, and then your own route', 'tag': 'Activity',
         'lead': 'Paste this in at the end of the GRID DRIVING section. There\'s no new function to '
                 'write, because a route is a list of calls to the ones you have.',
         'lead_h': 0.95,
         'code': '''# --- Routes ---
# A route is drives and turns, one line for each. Each one
# ends on an intersection, where the next one can start.

def test_l_shape():
    # drive 2 intersections, turn right, drive 2 more, and
    # say that it's done
    pass

def test_my_path():
    # the route you planned on paper, one line for each part
    pass''',
         'code_size': 18},

        {'kind': 'steps', 'title': 'Step 1 · Drive an L',
         'steps': [
             'Write `test_l_shape()`',
             'Start the robot with two intersections ahead of it and two more to the right',
             'Put a coin or a piece of paper where you think it will stop, and run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot stops on your marker',
         'tone': 'green'},

        {'kind': 'table', 'title': 'Step 2 · Plan your own route', 'tag': 'Activity',
         'lead': 'Choose a start and a finish, with at least **two** turns between them. Draw the route '
                 'on paper, and write it down like directions:',
         'headers': ['Part', 'What the robot does'],
         'widths': [1.6, 8], 'row_h': 0.6, 'size': 22,
         'rows': [
             ['start', 'which intersection, and which way it faces'],
             ['1', 'drive ____'],
             ['2', 'turn ____'],
             ['3', 'drive ____'],
             ['...', ''],
         ],
         'callout': 'Swap plans with a partner and walk theirs. Do you end where they say you will?',
         'tone': 'orange',
         'notes': 'Walk the plan with a finger or with feet. Do not let a team start Step 3 until a '
                  'partner has walked their plan: it saves a lot of robot time. More support: give '
                  'them a drawn route, and have them write the table for it.'},

        {'kind': 'steps', 'title': 'Step 3 · Drive it',
         'steps': [
             'Turn the plan into `test_my_path()`, one line of Python for each row',
             'Run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot stops where your drawing says',
         'tone': 'green'},

        {'kind': 'table', 'title': 'If it stops somewhere else', 'tag': 'Activity',
         'lead': 'Follow your code and your plan together, line by line:',
         'headers': ['What you find', 'What to do'],
         'widths': [1.3, 1], 'row_h': 0.95, 'size': 22,
         'rows': [
             ['The code and the plan disagree', 'Fix the line of code'],
             ['They agree, but the robot does something else on one line',
              'Test that function by itself'],
             ['They agree, and the robot does what they say',
              'The plan is wrong. Fix it on paper first'],
         ]},

        {'kind': 'code', 'title': 'Check your L',
         'code': '''def test_l_shape():
    drive_intersections(2)
    turn_clockwise()
    drive_intersections(2)
    print("L done!")''',
         'code_size': 24,
         'notes': 'Show this after everyone has run test_l_shape(). You can bring it forward to the end '
                  'of Step 1. Every team\'s test_my_path() is different; there is one example in the '
                  'page\'s teacher mode.'},

        {'kind': 'bullets', 'title': 'Challenge: a second route', 'tag': 'Activity',
         'lead': 'Plan a second route from the same start to the same finish.',
         'lead_h': 0.9, 'size': 28,
         'bullets': [
             'Can you find one with fewer turns?',
             'Can you find one that passes fewer intersections?',
         ],
         'notes': 'Routes that only ever move toward the finish all pass the same number of '
                  'intersections, whatever order the drives come in. The number of turns can differ. '
                  'That is the idea behind the planner in Module 4, so let students find it.'},

        {'kind': 'check',
         'question': 'Your route is drive 2, turn right, drive 1. The robot drives 2, turns left and '
                     'drives 1. What is wrong?',
         'options': ['The number in the first drive',
                     'The code calls `turn_counterclockwise()` where the plan says to turn right',
                     '`track_to_intersection()` doesn\'t stop',
                     'The robot started on the wrong intersection'],
         'answer': 1,
         'explanation': 'Both drives are right, so look at the line between them. Turning right is '
                        'clockwise.'},

        {'kind': 'check',
         'question': 'Why can `drive_intersections()` start right after a turn?',
         'options': ['The turn ends with a sensor on the new line',
                     'The robot drives forward a little after every turn',
                     'The motors remember the old line',
                     'It can\'t. You need a pause first'],
         'answer': 0,
         'explanation': 'The turn stops because a sensor found the new line. The robot\'s center is '
                        'still on the intersection, so the next drive has a line to follow.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Maps', 'Directions', '"Go 3 blocks, turn right, go 2 blocks" is the kind of list you '
                                    'just wrote.'),
             ('Warehouses', 'Picking an order', 'A warehouse robot gets a list of drives and turns '
                                                'between the shelves.'),
             ('Factories', 'Cutting a shape', 'A cutting machine follows a list of moves and changes '
                                              'of direction.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What are the parts of a route on the grid?',
             'How many turns make the robot face back the way it came? Why is that different from your '
             'circle?',
             'The robot ends up in the wrong place. How do you find out which line to fix?',
         ],
         'next': 'Lesson 3-3, a square that ends where it started',
         'notes': 'Answers: 1. Drives, counted in intersections, and turns. 2. Two. A turn ends at the '
                  'next line, and on the grid there is one every quarter turn. 3. Follow the plan and '
                  'the code together, one line at a time, until the robot does something that one of '
                  'them does not say.\n'
                  'Exit ticket: write the calls for "drive 2, turn left, drive 1".'},
    ],
}
