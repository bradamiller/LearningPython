"""Module 5, Lesson 5-7 · Capstone Project.

Grids: scripts/figures/stills/m5c.js.
"""

FIG = './decks/m5/fig/'

DECK = {
    'module': 5, 'lesson': 7,
    'doc': 'module-05-pathfinding/lesson-07-capstone-project',
    'title': 'Capstone Project',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Connect your planner, your driver and your sensor in one program',
             'Find out which part a problem is in',
             'Show with numbers that Run 2 is better than Run 1',
         ],
         'notes': 'Plan two or three 50-minute periods: levels 1 and 2, level 3, and the demos.'},

        {'kind': 'bullets', 'title': 'The project',
         'bullets': [
             'Your robot is a **delivery vehicle**',
             'It visits four stops in order, on a grid with boxes that it doesn\'t know about',
             'It plans, looks, plans again and arrives',
             'Then it does the whole thing a second time, and better',
         ],
         'callout': 'Almost all the code is in your file already. The work today is to **connect** it.',
         'tone': 'teal', 'size': 28},

        # --- Know what you should see ---
        {'kind': 'bullets', 'title': 'Know what you should see', 'tag': 'Try it',
         'bullets': [
             'Four stops, 1 to 4. Stop 4 is back at the start',
             'Three boxes that the robot can\'t see',
             '**Run 1** starts with an empty list',
             'What will it do first?',
         ],
         'figure': FIG + 's5-7-start.svg', 'split': 0.5, 'size': 28,
         'notes': 'On the lesson page this is an animation: press Run, then Pause anywhere, and say what '
                  'the robot will do next. Its first path to stop 1 is (1, 0), (1, 1), (1, 2), (1, 3), so '
                  'it meets the box on (1, 0) at once.'},

        {'kind': 'figure', 'title': 'What will the robot do next?', 'tag': 'Try it',
         'figure': FIG + 's5-7-leg3.svg',
         'caption': 'Leg 3 of Run 1. The robot is at (3, 2), on its way to stop 3.',
         'notes': 'It plans a new path from (3, 2). That path starts with (2, 2), so it finds the third '
                  'box there, and plans again.'},

        {'kind': 'figure', 'title': 'Run 1 finds the boxes the hard way', 'tag': 'Try it',
         'figure': FIG + 's5-7-run1.svg',
         'caption': '20 steps and 3 reroutes. What will change when it runs again with this list?',
         'notes': 'In the animation, press Run again with this list.'},

        {'kind': 'figure', 'title': 'Run 2 starts with what Run 1 found', 'tag': 'Try it',
         'figure': FIG + 's5-7-run2.svg',
         'caption': '18 steps and no reroutes'},

        {'kind': 'bullets', 'title': 'Now move the boxes', 'tag': 'Try it',
         'bullets': ['Can you find a place for three of them where Run 2 **doesn\'t save any steps**?'],
         'figure': FIG + 's5-7-start.svg', 'split': 0.5, 'size': 32,
         'notes': 'About half of all placements do this, because the way around is often just as short. '
                  '(1, 0), (2, 0) and (1, 1) is one. Run 2 still has no reroutes. Can Run 2 find something '
                  'new? Once in a while. With boxes on (1, 1), (2, 1), (3, 1) and (0, 3), it takes another '
                  'way and meets one that Run 1 never drove toward.'},

        {'kind': 'check',
         'question': 'The program can print the plan for leg 1 before the robot moves. Why not for legs '
                     '2, 3 and 4?',
         'options': ['`compute_bfs_path()` only works once',
                     'They depend on the boxes it finds on the way, and nobody knows those yet',
                     'It would not fit on the screen',
                     'The button only allows one print'],
         'answer': 1,
         'explanation': 'Each leg is planned when it starts, with everything that\'s in `BLOCKED` by then.'},

        # --- Activity ---
        {'kind': 'code', 'title': 'Paste this at the end of the OBSTACLES section', 'tag': 'Activity',
         'code': '''
# --- Lesson 5-7: capstone, the delivery run ---
# The module project: visit CAPSTONE_DESTINATIONS in order,
# each leg with navigate_with_detection(), starting from what
# the last run found (typed into BLOCKED) and printing what
# this run found for the next one. Nothing new is defined; the
# sections above did the work, and this test connects them.
CAPSTONE_DESTINATIONS = [(1, 3), (3, 3), (3, 0), (0, 0)]

def test_capstone_paper():
    # no robot: from (0, 0), with BLOCKED as typed in at
    # the top, plan each leg with the BFS planner, print it
    # with its step count, and move position on to that
    # destination for the next leg
    pass
''',
         'code_size': 19,
         'notes': 'Students copy it from the lesson page. test_capstone() is on the next slide.'},

        {'kind': 'code', 'title': 'The outline of test_capstone()', 'tag': 'Activity',
         'code': '''
def test_capstone():
    # BLOCKED at the top: empty on Run 1, last run's list on Run 2
    # 1. position (0, 0), heading 0; both totals at 0
    # 2. print the plan for leg 1; wait for the button
    # 3. for each destination, with its leg number:
    #        navigate_with_detection() -- plan, follow,
    #        re-plan until arrived (Lesson 5-6)
    #        ... keeping position and heading up to date
    #        add its steps and reroutes to the totals
    # 4. print the blocked list -- what you type in next run
    # 5. print the totals: steps, reroutes
    pass
''',
         'code_size': 21},

        {'kind': 'steps', 'title': 'Build it in three levels',
         'lead': 'If something goes wrong in a big program, you want to know **which part** it\'s in.',
         'steps': [
             'The planner alone, on the screen',
             'Add the driving, with the pretend sensor',
             'Add the real boxes',
         ],
         'size': 28,
         'notes': 'Nobody goes to level 3 until the printout matches the animation.'},

        {'kind': 'bullets', 'title': 'Level 1 · The planner, on the screen', 'tag': 'Activity',
         'bullets': [
             'Write `test_capstone_paper()`',
             ['It plans each leg, and prints the path and its length',
              'Then it pretends that the robot is there'],
             'Before you run it, work out how many steps each leg should take with nothing blocked',
             'Then type an intersection into `BLOCKED`, and run it again',
         ],
         'callout': '**Predict:** which legs will change?',
         'tone': 'orange', 'size': 28},

        {'kind': 'code', 'title': 'Level 1 · Check your paper test', 'tag': 'Activity',
         'code': '''
def test_capstone_paper():
    position = (0, 0)
    for dest in CAPSTONE_DESTINATIONS:
        path = compute_bfs_path(position, dest)
        print("To", dest, ":", path, " steps:", len(path))
        position = dest
''',
         'code_size': 24,
         'notes': 'Show this after they have run their own. With nothing blocked, the legs are 4, 2, 3 and 3 steps.'},

        {'kind': 'code', 'title': 'Level 2 · Write test_capstone()', 'tag': 'Activity',
         'lead': 'The new part is a loop that calls your function from Lesson 5-6 once for each stop, and '
                 '**keeps what it hands back**:',
         'lead_h': 1.1,
         'code': '''
position, heading, steps, reroutes = navigate_with_detection(
    position, heading, dest, rangefinder, OBSTACLE_CM
)
''',
         'code_size': 24,
         'notes': 'Class versions: the call is steps, reroutes = navigator.navigate_with_detection(dest, '
                  'rangefinder, OBSTACLE_CM), and the last line prints planner.blocked. There\'s no '
                  'position or heading to keep, because the navigator has them. Students who built the '
                  'classes should use them here.'},

        {'kind': 'steps', 'title': 'Level 2 · A dry run',
         'steps': [
             'Use the pretend sensor',
             'Set `SIMULATED_OBSTACLES = [(1, 0), (2, 2), (3, 1)]`, the three boxes that the '
             'animation starts with',
             'Leave the grid **empty**. Do Run 1, then Run 2 with the list typed in',
         ],
         'size': 24,
         'callout': '**Success:** your printout matches the animation, for both runs',
         'tone': 'green',
         'notes': 'Run 1 takes 20 steps with 3 reroutes. Run 2 takes 18 steps with none. The students\' '
                  'printout also has the lines that their own driving functions print. There is no check '
                  'slide for test_capstone(), because it\'s the graded work. It\'s in the page\'s teacher '
                  'mode.'},

        {'kind': 'steps', 'title': 'Level 3 · Real boxes',
         'steps': [
             'Go back to `rangefinder.distance()`, and put real boxes down',
             'Run 1 starts with `BLOCKED = []`',
             'Type what it prints into the `BLOCKED` line, and do Run 2',
         ],
         'size': 26,
         'notes': 'When a robot goes wrong, ask for the printout first. If the printout is wrong, the '
                  'problem is in the program. If it\'s right, look at the floor, the sensor and the '
                  'batteries.'},

        {'kind': 'bullets', 'title': 'If something goes wrong, look here first', 'tag': 'Activity',
         'bullets': [
             '**Leg 2 goes the wrong way from the start**',
             ['Did you keep the position and the heading that came back?'],
             '**It finds the same box twice**',
             ['Something sets `BLOCKED` back to `[]` between legs'],
             '**It says "No path" for a stop**',
             ['Is that stop in `BLOCKED`? Or did it take something else for a box?'],
         ],
         'size': 28},

        {'kind': 'check',
         'question': 'Leg 1 works. On leg 2 the robot turns the wrong way and drives off the grid. What\'s '
                     'the most likely reason?',
         'options': ['The threshold is too low',
                     'Nobody kept the position and heading that came back from leg 1',
                     'BFS found a path that is too long',
                     'There are too many stops'],
         'answer': 1,
         'explanation': 'The program thinks the robot is still at (0, 0), facing North. The path is right '
                        'for that place, and wrong for where the robot really is.'},

        # --- Rubric ---
        {'kind': 'table', 'title': 'The rubric',
         'headers': ['Category', 'Points', 'What it takes'],
         'widths': [2.6, 1.1, 6.3],
         'rows': [
             ['BFS pathfinding', '10', 'Correct shortest paths; the Lesson 5-4 tests pass'],
             ['Driving integration', '10', 'Robot physically drives the computed paths, leg after leg'],
             ['Obstacle detection', '10', 'Rangefinder detects and `add_blocked()` adds to `BLOCKED`'],
             ['Re-planning', '10', 'Reroutes correctly around discovered obstacles'],
             ['Experience', '10', 'Run 1 prints what it found; Run 2 starts from that list'],
             ['Demonstration', '5', 'Run 1 discovers & reroutes; Run 2 avoids known obstacles'],
             ['Code quality', '5', 'Readable, uses functions, meaningful comments'],
         ],
         'size': 20},

        {'kind': 'bullets', 'title': 'For the demo, have your numbers ready',
         'bullets': [
             '"Run 1 took ___ steps and ___ reroutes."',
             '"Run 2 took ___ steps and ___ reroutes."',
         ],
         'callout': 'Be ready to say **why** Run 2 is better',
         'tone': 'orange', 'size': 34,
         'notes': 'Listen for "it knew where the boxes were," and not "it\'s smarter."'},

        {'kind': 'bullets', 'title': 'If you finish early',
         'bullets': [
             'Visit the **nearest** stop next, and not the next one on the list',
             ['`len()` of a path tells you how far it is'],
             'Draw a map after each leg with `print_grid()`',
             'Boxes can move. Make the robot **forget** the oldest one on the list after each run',
         ],
         'size': 30},

        {'kind': 'cards',
         'cards': [
             ('Warehouses', 'Aisles that close',
              'When something falls in an aisle, one robot finds it, and all the others go another way.'),
             ('Cars', 'Sense, plan, act',
              'A self-driving car does what your robot does, many times a second.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Which list does every part of the program use? Who reads it, and who adds to it?',
             'Why test on the screen before you put a box down?',
             'What shows that the robot did better the second time?',
         ],
         'next': 'Module 6, if you have time. Some roads are slow, and the shortest way isn\'t the fastest.',
         'notes': 'Answers: 1. BLOCKED. The planner reads it, the detection adds to it, and you type it in '
                  'for the next run. 2. Then a mistake can only be in the program. When the boxes come in, '
                  'only the sensor and the driving are new. 3. Fewer reroutes, and usually fewer steps. '
                  'Take a moment to look back. Students started with "drive forward." Now their robot '
                  'finds its own way, sees what\'s in front of it and changes its plan. It\'s all in one '
                  'file that has grown since Lesson 2-1.'},
    ],
}
