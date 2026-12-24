DECK = {
    'module': 1, 'lesson': 12,
    'doc': 'module-01-driving/lesson-12-python-final-project',
    'title': 'Python Final Project',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Plan a program before you write it',
             'Build it from small functions, and test each one',
             'Write notes in your code that help the next person',
             'Show your work and say what you learned',
         ],
         'notes': 'Plan on several days. This is their own project: they plan, build and test a Python '
                  'program with the loops, functions and parameters they know. Teams of two or three '
                  'work well if they trade jobs: one types, one tests, one writes the notes.'},

        {'kind': 'cards', 'title': 'Activity · Pick your project', 'tag': 'Activity',
         'height': 4.6,
         'cards': [
             ('Option A', 'Polygon artist', 'Draw a picture or a pattern with your shape library from '
                                            'Lesson 1-11.'),
             ('Option B', 'Precision navigation', 'A delivery robot that makes at least three stops on '
                                                  'a course you lay out, and then comes home.'),
             ('Option C', 'Sensor behavior', '(Harder) Use the rangefinder, so the robot tells you how '
                                             'far away things are at each stop.'),
             ('Option D', 'Your own idea', 'A robot dance, a maze run, or something nobody has thought '
                                           'of. Check it with your teacher first.'),
         ],
         'notes': 'Option C needs the rangefinder\'s setup lines, which students wrote on paper in '
                  'Lesson 1-8. Reacting to a sensor (stopping at a wall, following a line) waits for '
                  'Module 2.'},

        # ---- Plan before you code
        {'kind': 'steps', 'title': 'Activity · Plan before you code',
         'lead': 'Do this on paper:',
         'lead_h': 0.6,
         'steps': [
             '**The idea:** one or two sentences that say what your robot will do',
             '**The functions:** a list of the ones you\'ll need, with their parameters',
             '**The steps in English:** what the program does, in order. This is called '
             '**pseudocode**',
         ],
         'size': 26,
         'notes': 'Have teams turn in the paper plan before they code.'},

        {'kind': 'code', 'title': 'Pseudocode',
         'lead': 'The steps in English:',
         'code': 'Program:\n'
                 '    set up the robot\n'
                 '    for each shape in my design:\n'
                 '        draw the shape\n'
                 '        move to the next spot\n'
                 '    say that it\'s done',
         'code_size': 28, 'width': 9},

        {'kind': 'check',
         'question': 'Your plan has five functions. What\'s the best way to start?',
         'options': ['Write the whole thing, then run it once at the end',
                     'Write and test one small function at a time, then combine them',
                     'Copy a classmate\'s program',
                     'Skip planning and improvise'],
         'answer': 1,
         'explanation': 'When something goes wrong, you know which function to look at.'},

        # ---- How to lay out your program
        {'kind': 'code', 'title': 'Your starting file, top half',
         'lead': 'What the project is, then the setup lines:',
         'lead_h': 0.7,
         'code': '"""\n'
                 'Module 1 Final Project: <your project name>\n'
                 'Team: <names>\n'
                 'What it does: <one or two sentences>\n'
                 '"""\n'
                 '\n'
                 'from XRPLib.differential_drive import DifferentialDrive\n'
                 'from XRPLib.board import Board\n'
                 '\n'
                 'drivetrain = DifferentialDrive.get_default_differential_drive()\n'
                 'board = Board.get_default_board()',
         'code_size': 20,
         'notes': 'Students can copy the whole file from the lesson page. It is split over two slides '
                  'to fit.'},

        {'kind': 'bullets', 'title': 'Your starting file, bottom half',
         'bullets': [
             'The functions here are empty, so put in yours',
             'Functions go above, and the lines that run go at the bottom',
             'Someone who opens your file can read the last few lines to see what the program does',
         ],
         'split': 0.42,
         'code': '# ===== FUNCTIONS =====\n'
                 'def polygon(sides, side_length):\n'
                 '    """Draw one shape with equal sides."""\n'
                 '    # your lines from Lesson 1-11\n'
                 '\n'
                 'def next_spot(distance):\n'
                 '    """Move to where the next shape starts."""\n'
                 '    # your lines\n'
                 '\n'
                 '# ===== RUN =====\n'
                 'board.wait_for_button()\n'
                 '\n'
                 'print("Starting...")\n'
                 'polygon(4, 20)\n'
                 'next_spot(30)\n'
                 'print("Done!")',
         'code_size': 18},

        # ---- Two kinds of notes
        {'kind': 'bullets', 'title': 'Two kinds of notes',
         'bullets': [
             'A **comment** starts with `#`. Use it to say **why** a line is the way it is',
             'A **docstring** goes in triple quotes, as the first thing in a function or a file. Use '
             'it to say what the function is **for**, in one sentence',
         ],
         'split': 0.44,
         'code': 'def polygon(sides, side_length):\n'
                 '    """Draw one shape with equal sides."""\n'
                 '    # your lines from Lesson 1-11',
         'code_size': 18,
         'callout': 'Everyone who uses your function looks at the docstring first',
         'tone': 'teal',
         'notes': 'One clear sentence for each function is enough. On a computer, help(polygon) prints '
                  'the docstring. The robot\'s version of Python leaves docstrings out to save memory, '
                  'so it won\'t.'},

        {'kind': 'code', 'title': 'Which comment would help you in six months?',
         'code': 'drivetrain.turn(93)     # turn 93 degrees\n'
                 'drivetrain.turn(93)     # 90 comes up short on this floor',
         'code_size': 26,
         'notes': 'The second one: it says why. Give students one test for a comment: does it say '
                  'something that the code can\'t? Then write # turn 90 degrees above '
                  'drivetrain.turn(90), and change the 90 to 120. What does the comment say now? A '
                  'wrong comment is worse than none.'},

        {'kind': 'check',
         'question': 'Which is the best docstring for `calculate_angle(sides)`?',
         'options': ['`"""This is a function."""`', '`"""Divide 360 by sides."""`',
                     '`"""Return the turn for a shape with this many equal sides."""`',
                     '`"""Written on Tuesday."""`'],
         'answer': 2,
         'explanation': 'It says what you get when you call it. The code already shows the division.'},

        # ---- Build, test, and polish
        {'kind': 'steps', 'title': 'Activity · Build, test, and polish',
         'steps': [
             '**Build** one function. **Test** it alone, with a few different values',
             '**Add** it to the program and run everything so far',
             '**Print** messages so you can see where the program is',
             '**Clean up:** a docstring for each function, clear names, and no leftover test lines',
         ],
         'size': 25,
         'notes': 'Turn numbers like 93 are fine in a project. Robots and floors differ. Score '
                  'planning, building, testing, notes and reflection about equally, 50 points in all. '
                  'Reward good testing, not only a perfect run.'},

        {'kind': 'check',
         'question': 'You run the same program three times, and the robot stops in three different '
                     'places. What should you look at?',
         'options': ['The spelling of the function names', 'The floor, the wheels and the batteries',
                     'The order of the functions in the file', 'The colons'],
         'answer': 1,
         'explanation': 'The program is the same every time, so whatever changed isn\'t in the code. '
                        'Did the wheels slip? Was the robot still when you reset it?'},

        # ---- Show it and reflect
        {'kind': 'bullets', 'title': 'Activity · Show it and reflect', 'tag': 'Activity',
         'lead': 'Show your robot to the class. Then write a few sentences on each of these:',
         'bullets': [
             'What did you build?',
             'Which of your functions are you happiest with, and why?',
             'What was the hardest bug, and how did you find it?',
             'What would you add if you had more time?',
         ]},

        {'kind': 'bullets', 'title': 'Wrap-up',
         'bullets': [
             'You started this module by dragging one Straight block',
             'Now you can plan, write and test a Python program of your own',
         ],
         'callout': 'Next, in Module 2, your robot gets to see: it will read a sensor and decide what '
                    'to do',
         'tone': 'teal'},
    ],
}
