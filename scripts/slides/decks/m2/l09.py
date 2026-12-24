DECK = {
    'module': 2, 'lesson': 9,
    'doc': 'module-02-line-tracking/lesson-09-final-project',
    'title': 'Final Project',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Plan a program as a short list of your own functions',
             'Build it one tested step at a time',
             'Find out why a robot does the wrong thing, and fix it',
             'Show your robot and explain how it works',
         ],
         'notes': 'Plan on several days: plan, build, test, show. Students have written and tested '
                  'every part of this already. Now they put the parts together and make them work '
                  'every time.'},

        {'kind': 'steps', 'title': 'The mission', 'tag': 'Project',
         'lead': 'Your robot has to:', 'lead_h': 0.6, 'size': 24,
         'steps': [
             'follow the taped circle to the cross',
             'turn around there',
             'do that **four times** in all',
             'stop, and print that it\'s done',
         ],
         'notes': 'Two turns without help already show that they\'ve got it. Four is the goal.'},

        {'kind': 'figure', 'title': 'A finished mission',
         'figure': '/img/lesson-m2-10/final-project-reverse.svg',
         'crop': (0.0, 0.08, 0.6, 1.0),
         'caption': 'The robot meets the cross once on every lap',
         'notes': 'The picture plays as a loop. On the lesson page the same animation has a panel '
                  'that names each stage.'},

        {'kind': 'cards', 'title': 'When that works, choose one to add',
         'cards': [
             ('Option A', 'Every time', 'Make it reliable. It has to finish the mission five times '
                                        'in a row.'),
             ('Option B', 'Show off', 'Count the laps, and use the LED at every turn.'),
             ('Option C', 'Lost and found', 'If the robot loses the line, it finds it again by '
                                            'itself.'),
         ]},

        {'kind': 'code', 'title': 'Plan before you build', 'tag': 'Activity',
         'lead': 'Paste this in at the end of the LINE TRACKING section:',
         'lead_h': 0.7,
         'code': '# --- Final project ---\n'
                 '# Lap the circle, turning around at the cross, four times.\n'
                 '# It is a list of calls to the driving functions above.\n'
                 '\n'
                 'def test_reversal():\n'
                 '    # one lap and one turn: the part that repeats\n'
                 '    pass\n'
                 '\n'
                 'def test_final_project():\n'
                 '    # your plan goes here\n'
                 '    pass',
         'code_size': 20},

        {'kind': 'steps', 'title': 'Write your plan first',
         'steps': [
             'Write your plan inside `test_final_project()` as comments, one step on each line',
             'Do it **before** you write any Python',
             'Which steps already have a function?',
         ],
         'notes': 'If a plan is long, ask which of its steps one of their functions already does.'},

        {'kind': 'code', 'title': 'One possible plan', 'tag': 'After you\'ve written yours',
         'code': 'four times:\n'
                 '    follow the line to the cross\n'
                 '    print which lap this is\n'
                 '    turn around\n'
                 '\n'
                 'print that the mission is done',
         'code_size': 26,
         'callout': 'If yours is much longer, look for something that one of your functions already '
                    'does',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'A student\'s plan has the step: check both sensors to see if there is a cross. '
                     'What would you tell them?',
         'options': ['Good, the project needs that', '`track_to_intersection()` already does it',
                     'Only one sensor is needed', 'Use a timer instead'],
         'answer': 1,
         'explanation': 'The project says what to do. How the robot finds the cross is inside a '
                        'function that you\'ve tested.'},

        {'kind': 'steps', 'title': 'Build it in steps',
         'steps': [
             '**Stop on the cross.** Run `test_track()`',
             '**Turn there.** Run `test_turn()`',
             '**One lap, one turn.** Write `test_reversal()` and run it',
             '**The mission.** Write `test_final_project()` under your plan',
         ],
         'callout': 'Don\'t go on until the step you\'re on works three times in a row',
         'notes': 'Hold teams to the order of the four steps. If they built the LineTrack class, '
                  'they should use it here, with tracker. in front of every driving call. The '
                  'solution is in the page\'s teacher mode, to get a team unstuck. Putting it '
                  'together is the graded work, so there\'s no student version.'},

        {'kind': 'table', 'title': 'Keep a list of what you changed', 'tag': 'Activity',
         'headers': ['What the robot did', 'What I changed', 'Did it help?'],
         'widths': [4, 4, 2.4], 'row_h': 0.95, 'size': 24,
         'rows': [['____', '____', '____'], ['____', '____', '____'], ['____', '____', '____']],
         'notes': 'Almost every fix is a number: THRESHOLD if it misses the cross, the 60 degrees if '
                  'a turn stops at once, and BASE_EFFORT or KP if it weaves or overshoots. Tell '
                  'students that this is the engineering.'},

        {'kind': 'check',
         'question': 'Your robot drives across the cross without stopping, about one time in four. '
                     'What should you look at first?',
         'options': ['Rewrite `track_to_intersection()`',
                     'The speed, and what the sensors read on the cross', 'The number of laps',
                     '`TURN_EFFORT`'],
         'answer': 1,
         'explanation': 'It works most of the time, so the code is probably fine. The robot may be '
                        'too fast to notice the strip, or the threshold may be too high for that '
                        'piece of tape.'},

        {'kind': 'bullets', 'title': 'Show it and reflect', 'tag': 'Activity',
         'lead': 'Show your robot to the class. Then write a few sentences on each of these:',
         'bullets': [
             'What was the hardest problem, and how did you find out what caused it?',
             'Which number did you change the most?',
             '`test_final_project()` is only a few lines long. Where is the rest of the work?',
         ],
         'notes': 'Score planning, testing, how it runs, and the explanation about equally, 50 points '
                  'in all. Reward a good list of changes as much as a perfect run.'},

        {'kind': 'bullets', 'title': 'Wrap-up', 'size': 30,
         'bullets': [
             'You started this module by reading **one number** from a sensor',
             'Now your robot follows a line, finds a crossing and turns on it',
             'Every move ends because it **saw** something',
         ],
         'callout': 'Next: in Module 3 it drives across a whole grid of lines with the same functions',
         'tone': 'teal',
         'notes': 'Module 3 uses track_to_intersection() to drive from one intersection of a grid to '
                  'the next.'},
    ],
}
