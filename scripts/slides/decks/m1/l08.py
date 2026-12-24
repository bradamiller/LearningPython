START = '''from XRPLib.differential_drive import DifferentialDrive
from XRPLib.board import Board

drivetrain = DifferentialDrive.get_default_differential_drive()
board = Board.get_default_board()

board.wait_for_button()

print("Driving forward...")
drivetrain.straight(30)
print("Done!")
'''

DECK = {
    'module': 1, 'lesson': 8,
    'doc': 'module-01-driving/lesson-08-hello-python',
    'title': 'Hello, Python',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Match a block to the Python that does the same thing',
             'Read an error message and fix the line it names',
             'Set up the robot at the top of a Python program',
             'Write a program that drives the robot and prints messages',
         ],
         'notes': '50 to 60 minutes. They write programs they already know how to build, but type '
                  'them. People use Python for games, websites, science and AI, and a big program '
                  'is easier to read as text than as a tall stack of blocks.'},

        # ---- The same program, two ways
        {'kind': 'figure', 'title': 'The same program, two ways',
         'figure': [
             {'name': 'wait_for_button_press', 'note': 'board.wait_for_button()'},
             {'name': 'straight_cm30', 'note': 'drivetrain.straight(30)'},
             {'name': 'turn', 'note': 'drivetrain.turn(90)'},
             {'name': 'straight', 'note': 'drivetrain.straight(20)'},
         ],
         'caption': 'Each block has a line of Python that does the same job.',
         'notes': 'On the lesson page this is an animation: press Run, and press the robot\'s '
                  'button when it waits. The Python lines light up beside their blocks.'},

        {'kind': 'bullets', 'title': 'Predict: change one number',
         'bullets': [
             'This is what the program drives now',
             'What will it do with a Turn of `-90`?',
             'What about a first Straight of `-30`?',
         ],
         'split': 0.55,
         'figure': './decks/m1/fig/s1-8-pairs-run.svg',
         'notes': 'On the lesson page, pick a Turn or a first Straight and run it again. Change '
                  'only one at a time.'},

        {'kind': 'figure', 'title': 'A minus sign works the same as in the block',
         'figure': './decks/m1/fig/s1-8-pairs-changes.svg',
         'notes': 'The green dot is where the robot started. On the right, it backs up 30 cm, turns '
                  'left, and drives 20 cm.'},

        {'kind': 'check',
         'question': 'Which line drives the robot 45 cm backward?',
         'options': ['`drivetrain.straight(45)`', '`drivetrain.straight(-45)`',
                     '`drivetrain.turn(-45)`', '`drivetrain.back(45)`'],
         'answer': 1,
         'explanation': '`straight` drives, and a minus sign means backward, just like in the '
                        'block.'},

        {'kind': 'table', 'title': 'Three parts: drivetrain.turn(90)',
         'headers': ['Part', 'What it is'],
         'widths': [1, 2.6],
         'row_h': 0.8, 'size': 24,
         'rows': [
             ['`drivetrain`', 'the part of the robot you\'re using'],
             ['`turn`', 'what you want it to do'],
             ['`90`', 'the **argument**, the value you\'re passing, always in parentheses'],
         ],
         'callout': 'Some commands need no value, like `board.wait_for_button()`.\nThe parentheses '
                    'still have to be there. They tell Python to **do** it.',
         'tone': 'teal',
         'notes': 'Leaving off empty parentheses is a common mistake: Python does nothing and '
                  'shows no error.'},

        # ---- Errors
        {'kind': 'bullets', 'title': 'When Python can\'t read your line',
         'bullets': [
             'Blocks only snap together when they fit',
             'In Python you can type anything, so everyone makes mistakes',
             'When Python gets stuck it prints an **error message**: what\'s wrong, and on which '
             'line',
             '`print()` shows a message in the **shell**, the box under your program',
         ],
         'notes': 'Reading an error is the skill in this part.'},

        {'kind': 'bullets', 'title': 'Predict: which line 2 will Python accept?',
         'bullets': [
             'The program works as it is',
             'Try each of these as line 2:',
             ['`Print("Driving")`', '`print "Driving"`', '`print(Driving)`'],
         ],
         'split': 0.52,
         'code': 'print("Ready")\nprint("Driving")\nprint("Done")\n',
         'code_size': 22,
         'notes': 'On the lesson page this is an animation: pick a version of line 2 and press '
                  'Run. Have them read all the messages before you go on. Ask "which line, and '
                  'what does it say?"'},

        {'kind': 'table', 'title': 'Python accepts none of them',
         'headers': ['Line 2', 'What the shell shows', 'Why'],
         'widths': [1.35, 1.95, 1.7],
         'row_h': 1.15, 'size': 19,
         'rows': [
             ['`Print("Driving")`', '`Ready`\n`NameError: name \'Print\' isn\'t defined`',
              'Capital letters matter. Python knows `print`, not `Print`.'],
             ['`print(Driving)`', '`Ready`\n`NameError: name \'Driving\' isn\'t defined`',
              'Text needs quotes. Without them, Python looks for something named Driving.'],
             ['`print "Driving"`', '`SyntaxError: invalid syntax`',
              'No parentheses. Python checks the whole file first, so even `Ready` didn\'t '
              'print.'],
         ],
         'notes': 'Ask why Ready printed for two of them and not for the third.'},

        {'kind': 'steps', 'title': 'The first three of Python\'s five rules',
         'tag': ' ',
         'steps': [
             '**Lowercase:** names have to match exactly, and most are lowercase.',
             '**Parentheses:** they go after the name of a command, even when they\'re empty.',
             '**Quotes:** they go around text.',
         ],
         'callout': 'The last two are for programs with loops. You\'ll get those in Lesson 1-10.',
         'tone': 'teal',
         'notes': 'They just found these three by breaking them. If someone asks, the other two '
                  'are colons and indentation.'},

        {'kind': 'check',
         'question': 'Python says: NameError: name \'Drivetrain\' isn\'t defined. What do you fix?\n'
                     '`Drivetrain.straight(20)`',
         'options': ['Add quotes around Drivetrain', 'Change the capital D to a small d',
                     'Take out the parentheses', 'Change 20 to a smaller number'],
         'answer': 1,
         'explanation': 'A NameError means Python doesn\'t know that name. Your program made a name '
                        'that starts with a small d, so the capital one is a different name.'},

        # ---- Setting up the robot
        {'kind': 'figure', 'title': 'Setting up the robot',
         'figure': '/img/lesson-08/library-shelf.svg',
         'caption': 'The robot\'s commands live in **XRPLib**, a **library**: tested code that other '
                    'people wrote for you to use.',
         'notes': 'One thing was missing from the programs so far: Python doesn\'t know what '
                  'drivetrain is until you tell it. Think of a shelf with one book for each part of '
                  'the robot. Take down only the ones you need.'},

        {'kind': 'code', 'title': 'Two steps to set up, then use it',
         'lead': 'Anything after a `#` is a **comment**. Python ignores it. Comments are for people.',
         'lead_h': 0.75,
         'code': '''# 1. take the book off the shelf
from XRPLib.differential_drive import DifferentialDrive

# 2. give your robot's wheels a name
drivetrain = DifferentialDrive.get_default_differential_drive()

# 3. use them
drivetrain.straight(30)
''',
         'code_size': 20,
         'callout': 'Steps 1 and 2 go at the top, **once**. Step 3 is your program, and you use it '
                    'as often as you like.',
         'tone': 'teal',
         'notes': 'On the lesson page each comment sits at the end of its line. These three steps come back with every new sensor: same thing, new name.'},

        {'kind': 'bullets', 'title': 'Set up the rangefinder',
         'tag': 'Try it',
         'lead': 'On paper, write all three steps for it.',
         'lead_h': 0.8,
         'bullets': [
             'Its book is in `XRPLib.rangefinder`',
             'The book is called `Rangefinder`',
             'Its command in step 2 is `get_default_rangefinder()`',
             'It measures with `distance()`',
         ],
         'notes': 'Leave the previous slide\'s code on the board for them to copy the pattern '
                  'from.'},

        {'kind': 'code', 'title': 'Every part of the robot works this way',
         'tag': 'Check',
         'code': '''from XRPLib.rangefinder import Rangefinder
rangefinder = Rangefinder.get_default_rangefinder()

rangefinder.distance()
''',
         'code_size': 22,
         'callout': 'Only the names change',
         'tone': 'teal',
         'notes': 'Look for capital R in Rangefinder in the first two lines and a small r in the '
                  'name they made. On the lesson page this is in a reveal box.'},

        {'kind': 'check',
         'question': 'This program drives twice. How many times should the import line appear?\n'
                     '`drivetrain.straight(30)`  then  `drivetrain.straight(-30)`',
         'options': ['Once, at the top', 'Twice, before each straight', 'Once, at the bottom',
                     'Not at all'],
         'answer': 0,
         'explanation': 'Setting up happens once. After that you can use the drivetrain anywhere '
                        'below it.'},

        # ---- Activity
        {'kind': 'bullets', 'title': 'Activity · Write your first Python program',
         'tag': 'Step 1',
         'bullets': [
             'In XRP Code, choose **File → New File → MICROPYTHON**',
             'Name it `lesson_1_8_first_drive.py`',
             'Type the program on the next slide instead of copying it. You\'ll remember it '
             'better.',
         ],
         'callout': 'Type `Diff` and press Tab: the editor finishes the word. Type `drivetrain.` '
                    'and it lists everything the drivetrain can do.',
         'tone': 'teal',
         'notes': 'Check that everyone picked MICROPYTHON and not a Blockly file.'},

        {'kind': 'code', 'title': 'Type this in',
         'tag': 'Step 2',
         'code': START,
         'code_size': 17,
         'callout': '**Predict:** what will show in the shell **before** you press the robot\'s '
                    'button? What will show **after**?',
         'tone': 'orange',
         'notes': 'Take predictions first. Then put the robot on the floor and click RUN. Without '
                  'the wait_for_button line, the robot drives off as soon as they click RUN, '
                  'usually off the desk.'},

        {'kind': 'table', 'title': 'What the shell shows',
         'tag': 'Check',
         'headers': ['When', 'In the shell'],
         'widths': [1.3, 1.5],
         'row_h': 0.85, 'size': 24,
         'rows': [
             ['Before the button', 'nothing'],
             ['You press the button', '`Driving forward...`'],
             ['The 30 cm drive ends', '`Done!`'],
         ],
         'callout': 'Every `print()` comes after `board.wait_for_button()`',
         'tone': 'teal',
         'notes': 'Python runs one line at a time, in order. Done! waits until the drive is '
                  'finished.'},

        {'kind': 'bullets', 'title': 'Drive an L',
         'tag': 'Step 3',
         'bullets': [
             'Change your program so that the robot drives an **L**',
             'Print a message **before** each move',
             'A correct run prints this',
         ],
         'split': 0.58,
         'code': 'First side\nTurning\nSecond side\nDone!\n',
         'code_size': 24,
         'callout': 'Done when the L has a square corner and each message appears just before its move',
         'tone': 'green',
         'notes': 'Encourage a print() before every move. It is how they find out where a program '
                  'is when something goes wrong.'},

        {'kind': 'code', 'title': 'Check your L',
         'tag': 'After yours runs',
         'lead': 'Everything above `board.wait_for_button()` stays the same. Below it:',
         'code': '''print("First side")
drivetrain.straight(30)
print("Turning")
drivetrain.turn(90)
print("Second side")
drivetrain.straight(30)
print("Done!")
''',
         'code_size': 22,
         'notes': 'Show this only after their own programs run. Other distances are fine, and so is '
                  'a turn of -90.'},

        {'kind': 'steps', 'title': 'Challenge · Break it on purpose',
         'steps': [
             'Put **one** mistake in your program',
             'Trade with a partner',
             'Who can find it from the **error message** alone?',
         ],
         'notes': 'Good ones to try: a capital letter, a missing quote, a missing parenthesis, a '
                  'misspelled name.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('AI', 'Chatbots', 'Most AI systems are built and trained with Python.'),
             ('Science', 'Black holes', 'The first picture of a black hole was put together with '
                                        'Python libraries.'),
             ('Web', 'Instagram', 'Its servers run on Python.'),
         ],
         'height': 3.4,
         'notes': 'Ask what a library saved the black hole scientists from doing.'},

        {'kind': 'wrapup',
         'questions': [
             'What do the parentheses tell Python?',
             'What\'s the first thing you do when you see an error message?',
             'Which lines go at the top of every robot program, and why only once?',
         ],
         'next': 'Lesson 1-9, Variables and Expressions',
         'notes': 'Answers: 1. To run the command. Any values it needs go inside. 2. Read it: which '
                  'line, and what does it say? 3. The imports and the lines that name the '
                  'drivetrain and the board. They set the robot up, and that only has to happen '
                  'once. Exit ticket: write the line that turns the robot 45 degrees to the right. '
                  '(drivetrain.turn(-45))'},
    ],
}
