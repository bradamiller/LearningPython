def code_check(question, code, options, answer, explanation, split=0.5, code_size=22, lead_h=0.9):
    """A knowledge check whose question has a program in it: the options on the
    left, the program on the right, then the same slide with the answer."""
    marked = [f'{"ABCDEF"[i]}.  {o}' for i, o in enumerate(options)]
    slide = {'kind': 'bullets', 'title': 'Check your understanding', 'lead': question,
             'lead_h': lead_h, 'size': 26, 'code': code, 'code_size': code_size, 'split': split}
    shown = [f'**{o}   ✓**' if i == answer else o for i, o in enumerate(marked)]
    return [
        {**slide, 'bullets': marked, 'notes': f'Answer: {"ABCDEF"[answer]}. {explanation}'},
        {**slide, 'title': 'Answer', 'bullets': shown, 'callout': explanation, 'tone': 'green'},
    ]


SQUARE_BLOCKS = [
    {'name': 'repeat_4', 'alt': 'repeat 4 times', 'children': [
        {'name': 'straight', 'alt': 'Straight cm 20'},
        {'name': 'turn', 'alt': 'Turn Deg 90'},
    ]},
]

DECK = {
    'module': 1, 'lesson': 10,
    'doc': 'module-01-driving/lesson-10-python-loops',
    'title': 'Python Loops',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write a `for` loop that repeats robot commands',
             'Predict what `range()` counts and how many times a loop runs',
             'Use indentation to choose which lines repeat',
             'Use the loop\'s counter in a message and in a move',
             'Put one loop inside another',
         ],
         'notes': '50 to 60 minutes. The Repeat block drew a square with two blocks instead of eight. '
                  'Python does the same job with a for loop, and its counter lets the program change '
                  'what it does on each pass.'},

        # ---- From Repeat to for
        {'kind': 'bullets', 'title': 'From Repeat to `for`',
         'bullets': [
             'The **Repeat** block drew a square with two blocks instead of eight',
             'Python does the same job with a `for` **loop**',
         ],
         'split': 0.46, 'size': 28,
         'figure': SQUARE_BLOCKS,
         'notes': 'This is the square from Lesson 1-2. Ask what the robot does before you show the '
                  'Python.'},

        {'kind': 'code', 'title': 'The same square in Python',
         'lead': 'Which line is each block? Which lines will run more than once?',
         'code': 'for side in range(4):\n'
                 '    drivetrain.straight(20)\n'
                 '    drivetrain.turn(90)',
         'code_size': 32,
         'notes': 'On the lesson page this is an animation: press One line a few times and watch '
                  'which line runs. Then press Run.'},

        {'kind': 'bullets', 'title': 'The loop keeps count',
         'bullets': [
             '`range(4)` counts four times',
             '`side` is a variable that holds the count',
             'Here the robot has finished two sides, and is about to do the next one',
         ],
         'split': 0.42,
         'figure': './decks/m1/fig/s1-10-loop-mid.svg',
         'notes': 'A moment from the animation. Let students say the count along with it. Don\'t say '
                  'what numbers range(4) gives yet: the check after the next activity asks.'},

        {'kind': 'steps', 'title': 'Try it: other shapes', 'tag': 'Try it',
         'steps': [
             'Change `range` and `turn` to draw a **triangle**',
             'Change them to draw a **hexagon**',
             'What does the robot draw if you only change `range`?',
         ],
         'size': 28,
         'notes': 'Students do this on the lesson page, with the choices under the program.'},

        {'kind': 'figure', 'title': 'Check your shapes',
         'figure': './decks/m1/fig/s1-10-shapes.svg',
         'caption': 'If you only change `range`, the robot stops early or drives over its own path '
                    'again. The turn has to be 360 divided by the number of sides.'},

        {'kind': 'check',
         'question': 'Watch `side` while the square runs. What values does `range(4)` give it?',
         'options': ['1, 2, 3, 4', '0, 1, 2, 3, 4', '0, 1, 2, 3', '4, 3, 2, 1'],
         'answer': 2,
         'explanation': '`range(4)` starts at 0 and stops before 4. That is still four numbers, so '
                        'the loop runs four times.'},

        # ---- Which lines repeat?
        {'kind': 'bullets', 'title': 'Two more syntax rules',
         'lead': 'Lesson 1-8 promised two more. A loop needs both.',
         'bullets': [
             '**Rule 4, colons:** a line that starts a block of code ends with a `:`',
             '**Rule 5, indentation:** the lines that belong to the block start with four spaces',
         ],
         'split': 0.48,
         'code': 'for side in range(4):\n'
                 '    drivetrain.straight(20)\n'
                 '    drivetrain.turn(90)',
         'code_size': 22,
         'notes': 'Python stops with an IndentationError if the first line after the colon isn\'t '
                  'indented. Break it on purpose in XRP Code, so they see the message once before '
                  'they meet it alone.'},

        {'kind': 'code', 'title': 'Predict: which lines repeat?',
         'lead': 'All three lines are indented now. What will change if only the first two are? If '
                 'only the first one is? Say what the robot will do.',
         'lead_h': 1.15,
         'code': 'for side in range(4):\n'
                 '    drivetrain.straight(20)\n'
                 '    drivetrain.turn(90)\n'
                 '    print("beep")',
         'code_size': 30,
         'notes': 'On the lesson page this is an animation: choose 3, 2 or 1 line under Indent, and '
                  'press Run. Get a prediction for each one first.'},

        {'kind': 'figure', 'title': 'What happened?',
         'figure': './decks/m1/fig/s1-10-indent.svg',
         'caption': 'Lines that aren\'t indented wait until the loop is over',
         'notes': 'Three lines indented: drive, turn and beep, four times. Two lines: the robot still '
                  'draws the square, but prints one beep at the end. One line: it drives 20 cm four '
                  'times in a straight line, then turns once and prints once.'},

        {'kind': 'check',
         'question': 'Which part of this line is missing?   `for side in range(4)`',
         'options': ['Quotes around the 4', 'A capital F', 'A semicolon', 'A colon at the end'],
         'answer': 3,
         'explanation': 'A line that starts a block ends with a colon. Without it, Python stops with '
                        'a syntax error.'},

        # ---- Printing the counter
        {'kind': 'code', 'title': 'Predict: what does the counter print?',
         'lead': 'The variable after `for` can have any name. When it only counts, many programs call '
                 'it `i`. What are the first and last numbers this prints?',
         'lead_h': 1.15,
         'code': 'for i in range(4):\n'
                 '    print(i)\n'
                 '    drivetrain.straight(20)\n'
                 '    drivetrain.turn(90)',
         'code_size': 30,
         'notes': 'The counter is an ordinary variable, so you can print it. On the lesson page this '
                  'is an animation: press Run and watch the shell.'},

        {'kind': 'bullets', 'title': 'It prints 0 to 3',
         'lead': 'Two other print lines:',
         'lead_h': 0.7,
         'bullets': [
             '`print("Side", i + 1, "of 4")`',
             '`print(f"Side {i + 1} of 4")`',
             'What does each one print?',
             'Which of the three would you want to read while the robot drives?',
         ],
         'split': 0.7,
         'code': '0\n1\n2\n3',
         'code_size': 30,
         'notes': 'On the lesson page, the choices under the program switch the print line. Have '
                  'students try all three before the next slide.'},

        {'kind': 'bullets', 'title': 'An f-string',
         'lead': 'The comma and the f-string print the same thing here.',
         'bullets': [
             '`f"Side {i + 1} of 4"` is called an **f-string**',
             'Put an `f` before the quote',
             'Python replaces anything in `{ }` with its value',
             'The rest prints exactly as you typed it',
         ],
         'split': 0.62,
         'code': 'Side 1 of 4\n'
                 'Side 2 of 4\n'
                 'Side 3 of 4\n'
                 'Side 4 of 4',
         'code_size': 26,
         'callout': 'Why `i + 1`? `range(4)` counts 0, 1, 2, 3, but people count sides 1, 2, 3, 4.',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Why use an f-string?',
         'lead': 'It looks like the message it prints, and it never adds a space that you didn\'t type:',
         'code': 'print(i + 1, "/", 4)     # 1 / 4\n'
                 'print(f"{i + 1}/4")      # 1/4',
         'code_size': 30,
         'callout': 'With commas, you can\'t print `1/4`',
         'tone': 'teal'},

        {'kind': 'check',
         'question': '`i` is 2. What does this print?   `print("Side {i + 1}")`',
         'options': ['Side 2', 'Side 3', 'Side {i + 1}', 'An error message'],
         'answer': 2,
         'explanation': 'There is no f before the quote, so the braces are ordinary characters. With '
                        '`f"Side {i + 1}"` it prints Side 3.'},

        # ---- Using the counter to change the move
        {'kind': 'code', 'title': 'Predict: use the counter in the move',
         'lead': 'This loop drives the same 20 cm every time, so the robot goes around one square '
                 'twice. What will the path look like with `i * 10`? With `10 + i * 5`?',
         'lead_h': 1.15,
         'code': 'for i in range(8):\n'
                 '    drivetrain.straight(20)\n'
                 '    drivetrain.turn(90)',
         'code_size': 32,
         'notes': 'Have students sketch both paths. On the lesson page this is an animation: choose '
                  'what goes in straight, and press Run.'},

        {'kind': 'figure', 'title': 'What did the counter do?',
         'figure': './decks/m1/fig/s1-10-grow.svg',
         'caption': '`i` is one bigger on every pass, so each side is longer than the last, and the '
                    'square opens into a spiral',
         'notes': 'With i * 10 the first side is 0 cm, because i starts at 0. The robot just turns. '
                  '10 + i * 5 starts at 10 cm and grows by 5 each time.'},

        *code_check(
            'How far does the robot drive on the last pass?',
            'for i in range(3):\n'
            '    drivetrain.straight(15 + i * 10)',
            ['15 cm', '25 cm', '35 cm', '45 cm'], 2,
            '`i` is 0, 1, 2, so the last pass is 15 + 2 * 10 = 35 cm.',
            split=0.4, lead_h=1.4),

        # ---- A loop inside a loop
        {'kind': 'code', 'title': 'Predict: a loop inside a loop',
         'lead': 'The inside loop\'s lines are indented twice. `square` counts to 2 and `side` counts '
                 'to 4. How many times will the robot drive forward?',
         'lead_h': 1.15,
         'code': 'for square in range(2):\n'
                 '    for side in range(4):\n'
                 '        drivetrain.straight(20)\n'
                 '        drivetrain.turn(90)\n'
                 '    drivetrain.turn(45)',
         'code_size': 28,
         'notes': 'A loop can repeat anything, even another loop. Students often expect 6, from 4 + 2. '
                  'On the lesson page this is an animation: step through the first inside loop with '
                  'One line, and have the class call out both counters. Stop when side runs out and '
                  'square changes.'},

        {'kind': 'bullets', 'title': 'Check your counts',
         'bullets': [
             'The robot drives forward 8 times: 4 sides in each of 2 squares',
             'Every time `square` goes up by one, the inside loop starts again and `side` goes back '
             'to 0',
         ],
         'split': 0.36,
         'figure': './decks/m1/fig/s1-10-nested.svg',
         'callout': '**Try it:** which number of squares makes a complete flower?',
         'tone': 'orange',
         'notes': 'If anyone still says 6, count the lines in the trail. On the lesson page, the '
                  'squares slider changes the number.'},

        {'kind': 'figure', 'title': 'Eight squares make the whole flower',
         'figure': './decks/m1/fig/s1-10-nested-8.svg',
         'caption': '8 turns of 45 degrees is 360'},

        *code_check(
            'How many times does this program print?',
            'for row in range(3):\n'
            '    for seat in range(5):\n'
            '        print(row, seat)',
            ['3', '5', '8', '15'], 3,
            'The inside loop prints 5 times, and the outside loop runs it 3 times. 3 times 5 is 15.',
            code_size=24),

        # ---- Activity
        {'kind': 'bullets', 'title': 'Activity · Draw a nest of squares', 'tag': 'Activity',
         'bullets': [
             'Draw four squares that all start from the same corner, each one bigger than the last: '
             '**20, 25, 30 and 35 cm**',
             'Use a marker on a whiteboard panel, or watch the robot on the floor',
         ],
         'callout': '**Step 1:** start with one square. Setup lines from Lesson 1-8, wait for the '
                    'button, then a loop that draws one 20 cm square. Run it.',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Activity · Plan the four', 'tag': 'Activity · Step 2',
         'lead': 'Which part of your program has to run four times? What has to change each time? Fill '
                 'in the blanks before you type:',
         'lead_h': 1.15,
         'code': 'board.wait_for_button()\n'
                 '\n'
                 'for square in range(____):\n'
                 '    size = ____\n'
                 '    # draw one square',
         'code_size': 28,
         'callout': '**Predict** the total distance the robot will drive',
         'tone': 'orange',
         'notes': 'Stuck on the size formula? Make a two-column table, square beside size: 0 and 20, '
                  '1 and 25, 2 and 30. The pattern shows by the third row.'},

        {'kind': 'bullets', 'title': 'Activity · Build it and run it', 'tag': 'Activity · Step 3',
         'lead': '**You\'ve succeeded when:**',
         'lead_h': 0.8,
         'bullets': [
             'the robot draws four squares without stopping between them',
             'all four share the same corner',
             '`straight` appears only once in your program',
         ],
         'callout': '**Challenge:** draw the biggest square first and shrink from there',
         'tone': 'orange',
         'notes': 'Four separate loops: it works, so ask how they\'d draw forty. One square four '
                  'times: the size line is above the outside loop, so it only ran once. Corners that '
                  'don\'t meet: small turn errors add up as the squares grow. The code is fine. '
                  'Challenge: size = 35 - square * 5, or range(3, -1, -1) to count down.'},

        {'kind': 'code', 'title': 'Check your nest',
         'lead': 'The setup lines stay at the top. Below them:',
         'lead_h': 0.7,
         'code': 'board.wait_for_button()\n'
                 '\n'
                 'for square in range(4):\n'
                 '    size = 20 + square * 5\n'
                 '    for side in range(4):\n'
                 '        drivetrain.straight(size)\n'
                 '        drivetrain.turn(90)',
         'code_size': 26,
         'callout': 'The robot drives 4 sides of each size: 4 x (20 + 25 + 30 + 35) = 440 cm',
         'tone': 'teal',
         'notes': 'Show this only after students have their own version running.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Farming', 'Planting a field', 'One loop for the rows, and one inside it for the seeds '
                                             'in each row.'),
             ('Screens', 'Drawing a picture', 'A loop over the rows of pixels, with a loop inside it '
                                              'over the pixels in that row.'),
             ('Printing', '3D printers', 'The printer repeats a path for every layer, and the layer '
                                         'number sets the height.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What numbers does `range(5)` count?',
             'How does Python know which lines are inside the loop?',
             'Name two things you can do with the loop\'s counter.',
             'One loop is inside another. Which one finishes first?',
         ],
         'next': 'Lesson 1-11, Python functions',
         'notes': '1. 0, 1, 2, 3, 4. It stops before 5. 2. They\'re indented, and they come after a '
                  'line that ends in a colon. 3. Print it, or use it in arithmetic to change a move. '
                  '4. The inside loop. It runs all the way through on every pass of the outside one. '
                  'Exit ticket: write a loop that draws a hexagon with 20 cm sides. Look for range(6), '
                  'the colon, both lines indented, and a turn of 60. Next: Lesson 1-11 puts loops '
                  'like these inside Python functions.'},
    ],
}
