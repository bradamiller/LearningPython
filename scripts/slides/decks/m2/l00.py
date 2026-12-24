DECK = {
    'module': 2, 'lesson': 0,
    'doc': 'module-02-line-tracking/lesson-00-overview',
    'title': 'Line Tracking',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Describe what the robot will do by the end of Module 2',
             'Explain the difference between a move that ends after a distance and a move that '
             'ends when a sensor sees something',
             'Name the one program file you\'ll keep for the rest of the course',
         ],
         'notes': '15 to 20 minutes, no coding yet. This deck shows where the module goes, so keep '
                  'it short. If students ask how the robot follows the line, "that\'s Lesson 2-5" '
                  'is the whole answer. Each lesson lets them run into a problem first, and a '
                  'preview here would give that away.'},

        {'kind': 'bullets', 'title': 'From following orders to looking',
         'bullets': [
             'In Module 1 your robot did exactly what it was told: drive 20 cm, turn 90 degrees, '
             'repeat',
             'Bump it, and it carries on with the plan and ends up somewhere else',
             'In this module it starts to **look**',
         ],
         'notes': 'Ask who saw their Module 1 robot end up in the wrong place, and why.'},

        {'kind': 'figure', 'title': 'Your Module 2 project',
         'figure': '/img/lesson-m2-10/final-project-reverse.svg',
         'crop': (0.0, 0.08, 0.62, 1.0),
         'caption': 'Follow the circle, find the strip of tape across the line, turn around there. '
                    'Four times.',
         'notes': 'Nobody tells the robot how far to drive or how long to turn. Come back to this '
                  'at the start of Lesson 2-9.'},

        {'kind': 'bullets', 'title': 'Talk about it: the tape moves',
         'bullets': [
             'Your program drives 50 cm to reach a line of tape',
             'Then someone moves the tape 10 cm farther away',
             'What happens?',
             'What would the robot need to get it right?',
         ],
         'notes': 'Give pairs a minute before you take answers. In Lesson 1-0 the class decided '
                  'that a robot has to sense, think and act. In Module 1 the XRP mostly acted.'},

        {'kind': 'bullets', 'title': 'The robot stops 10 cm short',
         'bullets': [
             'The program only knows the number 50',
             'If it could see the tape, it could drive **until** it got there, wherever that is',
         ],
         'callout': 'The robot stops on something it senses, not on a clock.',
         'tone': 'green',
         'notes': 'That\'s the rule for the rest of the course. The same program then works on '
                  'another floor, or with tired batteries.'},

        {'kind': 'check',
         'question': 'Which of these moves is ended by a sensor?',
         'options': ['Drive for three seconds', 'Drive 50 cm',
                     'Drive until there is tape under the robot', 'Turn 90 degrees'],
         'answer': 2,
         'explanation': 'The other three end where the program says, whatever the floor looks like. '
                        'This one ends where the tape really is.'},

        {'kind': 'cards', 'title': 'One file for the whole course: robot.py',
         'height': 3.4,
         'cards': [
             ('Part 1', 'LINE SENSOR', 'Small functions that **look at the tape**.'),
             ('Part 2', 'LINE TRACKING', 'Functions that **drive on the tape**. They ask Part 1 '
                                         'what it sees.'),
         ],
         'notes': 'Until now every lesson started a new program. From Lesson 2-1 on students keep '
                  'one file, robot.py, and add a little to it each time. Module 2 builds these two '
                  'parts. They drive the robot in Modules 3, 4 and 5 too, so each one is tested '
                  'before anything is built on it.'},

        {'kind': 'table', 'title': 'What the robot learns to do',
         'headers': ['Lesson', 'What the robot learns to do'],
         'widths': [4.2, 7.2],
         'row_h': 0.54,
         'size': 20,
         'rows': [['**2-1** The Reflectance Sensor', 'Tell the tape from the floor'],
                  ['**2-2** Drive to the Edge', 'Stop when it reaches the line'],
                  ['**2-3** Bounce Driving', 'Turn back every time it meets the line'],
                  ['**2-4** Random Turns', 'Explore instead of repeating itself'],
                  ['**2-5** Proportional Control', 'Follow the line'],
                  ['**2-6** Two-Sensor Following', 'Follow it more smoothly'],
                  ['**2-7** Detecting Intersections', 'Notice a cross in the tape, and stop there'],
                  ['**2-8** Line-Tracking Functions', 'Turn on the cross and find the next line'],
                  ['**2-9** Final Project', 'Put it all together']],
         'notes': 'Don\'t read the list aloud. Point out that each lesson adds one thing the robot '
                  'can do.'},

        {'kind': 'wrapup',
         'questions': [
             'What will the robot do by the end of the module?',
             'What ends each move in this module?',
             'What is `robot.py`?',
         ],
         'next': 'the two sensors under the robot, and the start of robot.py',
         'notes': 'Answers: 1. Follow the circle, turn around at the cross four times, and stop. '
                  '2. Something the sensors see. 3. The one program file students keep from Lesson '
                  '2-1 on.\n\n'
                  'Materials: Lesson 2-1 needs a strip of black electrical tape on a white surface '
                  '(a whiteboard panel works well). From Lesson 2-2 on, students work inside a taped '
                  'circle, and from Lesson 2-7 the circle needs a 10 cm strip across it.'},
    ],
}
