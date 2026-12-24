DECK = {
    'module': 1, 'lesson': 7,
    'doc': 'module-01-driving/lesson-07-blockly-challenges',
    'title': 'Blockly Challenges & Synthesis',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Plan a program before you start dragging blocks',
             'Build a longer program from small functions',
             'Find and fix problems by testing one part at a time',
         ],
         'notes': '60 minutes or more. There is nothing new to learn today. They use loops, '
                  'functions, parameters and motor control on two challenges with many right '
                  'answers. Have ready: a taped course for Challenge 1 (the map gives the '
                  'distances), tape measures, and tape for a parking space.'},

        # ---- Challenge 1
        {'kind': 'figure', 'title': 'Challenge 1 · Precision navigation',
         'figure': '/img/lesson-07/course-map.svg',
         'caption': 'Deliver a package: follow the course, stop within **30 cm** of the target, '
                    'then signal that you arrived.',
         'notes': 'Seen from above. The robot starts facing up the page, with the point halfway '
                  'between its wheels on the start mark. Each turn is measured from the way the '
                  'robot is already facing. The dashed red circle is the 30 cm stop zone. For a '
                  'harder goal, use 15 cm.'},

        {'kind': 'steps', 'title': 'Plan, build, fix',
         'steps': [
             '**Plan:** on paper, list the moves in order, with a distance or an angle for each. '
             'Which way does Turn `90` go? You\'ll need both directions here.',
             '**Build and test one part at a time.** Get the first drive and turn right before you '
             'add the next one.',
             '**Fix the first thing that\'s wrong.** Everything after it is off because of it.',
         ],
         'callout': 'Done when the robot stops in the circle three times in a row',
         'tone': 'green',
         'notes': 'Look at each team\'s paper plan before they build. Teams that build all five '
                  'moves at once struggle the most. Check the turns on paper: a positive Turn goes '
                  'left, so the first corner is -90 and the second is 45.'},

        {'kind': 'bullets', 'title': 'Stuck on how to organize it?',
         'tag': 'Only if stuck',
         'bullets': [
             'Put the whole route in **one function**, called "navigate course":',
             ['first leg', 'first corner', 'second leg', 'second corner', 'final leg'],
             'The main program is short',
             'The numbers you\'ll tune are all in one place',
         ],
         'notes': 'Skip this slide unless teams are stuck after planning on paper. On the lesson '
                  'page it is in a reveal box, drawn as blocks: Straight, Turn, Straight, Turn, '
                  'Straight inside one function.'},

        {'kind': 'check',
         'question': 'Your robot stops about 15 cm past the target every time. What\'s the best '
                     'fix?',
         'options': ['Give up and start over',
                     'Shorten the final Straight distance by roughly 15 cm and re-test',
                     'Increase the effort to 1.0', 'Add more turns'],
         'answer': 1,
         'explanation': 'It misses by the same amount every time, so take that amount off the last '
                        'drive. If it missed by a different amount each time, you\'d look at the '
                        'floor and the wheels instead.'},

        # ---- Challenge 2
        {'kind': 'cards', 'title': 'Challenge 2 · Creative design',
         'cards': [
             ('Option A', 'Multi-shape artist', 'Use your polygon function to draw a pattern with '
                                                'at least three different shapes.'),
             ('Option B', 'Precision parking', 'Mark a parking space on the floor. Drive in, turn, '
                                               'and stop in the middle of it.'),
             ('Option C', 'Robot choreography', 'A 30-second dance with curves, spins and the LED '
                                                'that tells a story.'),
         ],
         'notes': 'Pick one, or invent your own.'},

        {'kind': 'steps', 'title': 'Start with one sentence',
         'steps': [
             'Write **one sentence** that says what your robot will do.',
             'List the **functions** you\'ll need. Say each one in words, like you did in Lesson '
             '1-3.',
             'Build and test **one function at a time**. Then put them together.',
         ],
         'notes': 'Stop the building early enough for two or three teams to show their robots. '
                  'Ask: what was your goal, which functions did you make, and what was hardest? '
                  'Value the planning and the testing over a perfect run.'},

        {'kind': 'check',
         'question': 'Your creative program is one giant stack of 40 blocks and it\'s hard to '
                     'debug. What\'s the best move?',
         'options': ['Delete it and pick an easier project',
                     'Break it into small named functions and test each one on its own',
                     'Add more blocks until it works', 'Run it faster'],
         'answer': 1,
         'explanation': 'When you test one small function, you know where the problem is.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Space', 'Driving a Mars rover', 'Rover drivers send a whole day\'s moves at once, '
                                               'then check where the rover actually stopped before '
                                               'planning the next drive.'),
             ('Warehouses', 'Shelf-carrying robots', 'They drive set routes across the floor and '
                                                     'have to stop on exactly the right spot to '
                                                     'pick up a shelf.'),
             ('Navigation', 'Dead reckoning', 'Before GPS, navigators used heading, speed and time, '
                                              'then corrected at a landmark. Your robot drives the '
                                              'same way.'),
         ],
         'height': 4.2,
         'notes': 'Ask which of these is most like Challenge 1.'},

        {'kind': 'wrapup',
         'questions': [
             'Why test one part at a time?',
             'Which of your functions could you use again in another program?',
             'What was annoying about building a big program out of blocks?',
         ],
         'next': 'Lesson 1-8, Hello, Python',
         'notes': 'Answers: 1. You know where the problem is, and a mistake early on throws off '
                  'everything after it. 2. Their own answer. 3. This one leads into Python: big '
                  'block programs are hard to read and slow to change. Assess both challenges: '
                  'Challenge 1 stops within 30 cm, and Challenge 2 works and comes with a few '
                  'sentences on what they built, which functions they made, and what was hardest. '
                  'Score planning, building, testing and reflection equally.'},
    ],
}
