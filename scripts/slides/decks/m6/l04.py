"""Module 6, Lesson 6-4. Stills: scripts/figures/stills/m6.js."""

FIG = './decks/m6/fig/'

DECK = {
    'module': 6, 'lesson': 4,
    'doc': 'module-06-dijkstra/lesson-04-drive-it',
    'title': 'Driving the Dijkstra Path',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Choose a planner by changing one setting',
             'Predict a time in seconds from a cost',
             'Say why the driving code doesn\'t change',
         ],
         'notes': '45 to 50 minutes, with the robot on the grid that has the slow segment. Students need '
                  'their weight and the seconds for one normal block from Lesson 6-1.'},

        {'kind': 'bullets', 'title': 'Same trip, two planners', 'tag': 'Predict',
         'bullets': [
             'You\'ll drive the BFS path and then the Dijkstra path, and time both',
             'First, predict. Set the slider to **your** weight, and run the race.',
             'It shows the time in **blocks**. You measured how many seconds one block takes in Lesson '
             '6-1.',
         ],
         'figure': FIG + 's6-4-race-start.svg', 'split': 0.55, 'size': 28,
         'notes': 'On the lesson page this is an animation: move the slider to the weight you measured, '
                  'and press Go. B is BFS and Dj is Dijkstra.'},

        {'kind': 'bullets', 'title': 'The race with a weight of 5',
         'bullets': [
             'Dijkstra gets to D after **5** blocks of time',
             'BFS is still on the winding road. It needs **7**.',
         ],
         'figure': FIG + 's6-4-race-end.svg', 'split': 0.55, 'size': 30,
         'notes': 'Use the class\'s own weight if you can show the page.'},

        {'kind': 'table', 'title': 'Predict the seconds', 'tag': 'Predict',
         'headers': ['Planner', 'Steps', 'Cost', 'Seconds you expect'],
         'widths': [3, 2, 2, 4], 'row_h': 1.0, 'size': 28,
         'rows': [
             ['BFS', '', '', ''],
             ['Dijkstra', '', '', ''],
         ],
         'notes': 'Have students read out both plans and say both times before any button is pressed.'},

        {'kind': 'bullets', 'title': 'How do you get the seconds?',
         'lead': 'Cost × the seconds for one normal block', 'lead_h': 0.7,
         'bullets': [
             'An example, with a weight of 5 and 4 seconds a block:',
             ['BFS: 7 × 4 = **28** seconds', 'Dijkstra: 5 × 4 = **20** seconds'],
             'The animation leaves out the turns, and turning takes time too. Which planner has more of '
             'them?',
         ],
         'size': 30,
         'notes': 'Dijkstra: the way around has more turns. So the real gap is usually a little smaller '
                  'than the predicted one.'},

        {'kind': 'code', 'title': 'Paste the new part (1 of 2)', 'tag': 'Activity',
         'code': '''
# --- Lesson 6-4: drive it ---
# The slow grid on the floor. One test, run twice:
# PLANNER_NAME picks BFS or Dijkstra, both plans are printed
# before the button, and the NAVIGATOR's drive_path() drives
# whichever was picked while the program times it. Nothing
# that drives changed: a path is a list, whoever planned it.
SLOW_SEGMENT = ((0, 1), (0, 2), 5)   # what you measured in 6-1
PLANNER_NAME = "BFS"                  # or "Dijkstra"
''',
         'code_size': 20,
         'notes': 'It goes at the end of the DIJKSTRA PLANNER section. It\'s one paste from the lesson '
                  'page, shown here on two slides.'},

        {'kind': 'code', 'title': 'Paste the new part (2 of 2)', 'tag': 'Activity',
         'code': '''
def test_drive_slow_grid():
    # 1. SLOW_EDGES = a list holding just SLOW_SEGMENT
    # 2. position (0, 0), heading 0, destination (0, 3)
    # 3. planner = the function PLANNER_NAME names
    # 4. compare() both plans, so the choice is on screen
    # 5. plan with planner, then board.wait_for_button()
    # 6. note the time; drive_path(); note the time again
    # 7. print PLANNER_NAME, the seconds and the step count
    pass
''',
         'code_size': 22},

        {'kind': 'code', 'title': 'Step 1 · Write the test', 'tag': 'Activity',
         'lead': 'Type your measured weight into `SLOW_SEGMENT`. Then write `test_drive_slow_grid()` from '
                 'the comments. Choose the planner like this:',
         'lead_h': 1.2,
         'code': '''
if PLANNER_NAME == "Dijkstra":
    planner = compute_dijkstra_path
else:
    planner = compute_bfs_path
''',
         'code_size': 24,
         'callout': 'No parentheses: you\'re keeping the function itself, as in Lesson 5-4. After that, '
                    '`planner(position, destination)` calls the one you chose.',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Step 1 · Read the plans first', 'tag': 'Activity',
         'bullets': [
             '`time.time()` gives the time in seconds. Keep it before the drive and after it, and '
             'subtract.',
             'Run it with the robot **on the desk**, and read the two plans',
             'Don\'t press the second button yet',
         ],
         'callout': '**Success:** the printed costs are the ones in your table',
         'tone': 'green', 'size': 30,
         'notes': 'On the XRP, time.time() counts whole seconds. That\'s good enough here.'},

        {'kind': 'steps', 'title': 'Step 2 · Drive BFS', 'tag': 'Activity',
         'steps': [
             'Leave `PLANNER_NAME = "BFS"`',
             'Put the robot on (0, 0), facing North',
             'Press the button, and write down the time',
         ],
         'size': 32,
         'notes': 'Make it an event. Run both trips one after the other, with the whole class watching '
                  'and one student on the stopwatch.'},

        {'kind': 'bullets', 'title': 'Step 3 · Drive Dijkstra', 'tag': 'Activity',
         'bullets': [
             'Change **one** line: `PLANNER_NAME = "Dijkstra"`',
             'Use the same start and the same destination',
         ],
         'callout': '**Success:** the robot that takes more steps gets there first',
         'tone': 'green', 'size': 32},

        {'kind': 'bullets', 'title': 'How close were your predictions?', 'tag': 'Activity',
         'bullets': [
             'If they\'re off by a few seconds, what did you leave out?',
             '**Both runs took the same path?** Look at the printed plans. Is your weight 4 or more? Is '
             'it in `SLOW_SEGMENT`?',
         ],
         'size': 32,
         'notes': 'What they left out: the turns.'},

        {'kind': 'code', 'title': 'Check your test (1 of 2)', 'tag': 'Activity',
         'code': '''
def test_drive_slow_grid():
    global SLOW_EDGES
    SLOW_EDGES = [SLOW_SEGMENT]
    position = (0, 0)
    heading = 0
    destination = (0, 3)

    if PLANNER_NAME == "Dijkstra":
        planner = compute_dijkstra_path
    else:
        planner = compute_bfs_path
''',
         'code_size': 22,
         'notes': 'Show these after both runs are timed.'},

        {'kind': 'code', 'title': 'Check your test (2 of 2)', 'tag': 'Activity',
         'code': '''
    compare(position, destination)
    path = planner(position, destination)
    board.wait_for_button()

    start_time = time.time()
    position, heading = drive_path(path, position, heading)
    elapsed = time.time() - start_time
    print(PLANNER_NAME, "took", round(elapsed, 1), "seconds for", len(path), "steps")
''',
         'code_size': 16,
         'notes': 'Class versions: the drive is '
                  'navigator.drive_path(path), and there\'s nothing to keep from it. After Lesson 6-5, '
                  'PLANNER_NAME chooses between BFS() and Dijkstra().'},

        {'kind': 'check',
         'question': 'A normal block takes about 4 seconds. Dijkstra took 5 steps and 21 seconds, and BFS '
                     'took 3 steps and 29 seconds. Do the numbers make sense?',
         'options': ['No. More steps must take more time',
                     'Yes. The costs are 5 and 7, and that\'s about 20 and 28 seconds',
                     'No. BFS should always be faster',
                     'Only if the battery was changed'],
         'answer': 1,
         'explanation': 'Cost is time, counted in blocks. Steps aren\'t.'},

        {'kind': 'check',
         'question': 'How much of the driving code changed between the two runs?',
         'options': ['`drive_path()` needed the weights',
                     'None of it. It drives a list of intersections, and doesn\'t know who made the list',
                     '`turn_to()` had to know about the slow road',
                     '`track_to_intersection()` ran more slowly'],
         'answer': 1,
         'explanation': 'That\'s the split from Lesson 4-0: one part plans, and the other drives. This is '
                        'the third planner that your driver has worked with.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'Longer and faster',
              'A maps app that sends you three miles out of your way to the highway is doing this.'),
             ('Science', 'Predict, and then measure',
              'If your prediction is off, you learn what you left out.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'How did you predict the seconds?',
             'Why did the path with more steps win?',
             'Which line changed between the two runs?',
         ],
         'next': 'an optional lesson, if you built the classes. If not, this is the end of the course.',
         'notes': 'Answers: 1. The cost, times the seconds for one block. 2. Its roads cost less '
                  'altogether. 3. PLANNER_NAME. Exit ticket: "In one sentence, why did the 5-step route '
                  'win?" Lesson 6-5 is for students who built the classes. For everyone else, this is '
                  'the end of the course. The robot now plans by time.'},
    ],
}
