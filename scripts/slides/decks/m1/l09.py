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


DECK = {
    'module': 1, 'lesson': 9,
    'doc': 'module-01-driving/lesson-09-variables-and-expressions',
    'title': 'Variables & Expressions',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what `=` does, and in what order',
             'Predict what a variable holds after each line of a program',
             'Choose good names for variables',
             'Predict the value of an expression, and use parentheses to change it',
         ],
         'notes': '50 to 60 minutes. The robot can stay on the desk, so keep this lesson in mind '
                  'for a day when the batteries are flat.'},

        {'kind': 'code', 'title': 'What does the `=` do?',
         'lead': 'You typed this line in Lesson 1-8, and nobody explained the `=`.',
         'code': 'drivetrain = DifferentialDrive.get_default_differential_drive()',
         'code_size': 22,
         'callout': 'Today you\'ll find out what it does. The robot can stay on the desk.',
         'tone': 'teal',
         'notes': 'If someone asks about this line at the end of the lesson: something as big as the '
                  'drivetrain doesn\'t fit in one box, so the box holds the address of where it is.'},

        # ---- A box with a name
        {'kind': 'bullets', 'title': 'A box with a name',
         'bullets': [
             'The robot\'s controller has **memory**: think of a wall of post office boxes',
             'Each box has a number on it, its address, and holds one thing',
             'The **processor**, the chip that runs your program, is the clerk',
             'Only the clerk puts things in and takes them out',
         ],
         'split': 0.56,
         'figure': '/img/lesson-09/memory-post-office.png',
         'callout': 'A **variable** is a box that your program gave a name',
         'tone': 'teal',
         'notes': 'If someone asks what the numbers are for: the processor finds a box by its '
                  'number. You get to use the name. The numbers come back in Lesson 4-2.'},

        {'kind': 'code', 'title': 'Predict: which box will change?',
         'lead': 'After each line, which box will change, and what will be in it?',
         'code': 'side_length = 30\n'
                 'robot_name = "Bolt"\n'
                 'side_length = 45',
         'code_size': 32, 'width': 8,
         'notes': 'On the lesson page this is an animation: press One line three times, and have the '
                  'class predict before each press.'},

        {'kind': 'figure', 'title': 'Predict: what will line 3 do?',
         'figure': './decks/m1/fig/s1-9-store-2.svg',
         'caption': 'Line 3 is `side_length = 45`. What if it were `side_length = 20 + 5`, or '
                    '`robot_name = "Dash"`, or `threshold = 0.5`?',
         'notes': 'Take a prediction for each of the four versions before you go on. On the lesson '
                  'page, the choices under the program change line 3.'},

        {'kind': 'figure', 'title': 'What each line 3 does',
         'figure': './decks/m1/fig/s1-9-store-all.svg',
         'caption': 'Which box changed each time?',
         'notes': 'These are the ends of the four versions in the page\'s animation. Ask what happened '
                  'to the 30 in the first two, and why the last one is different.'},

        {'kind': 'bullets', 'title': 'What did you see?',
         'bullets': [
             'A name that isn\'t on any box yet gets an empty box',
             'A name that\'s already on a box uses the same box. The new value replaces the old '
             'one, and the old one is gone',
             'With `20 + 5`, the box ends up holding 25. The processor did the adding first',
         ],
         'callout': 'Work out the right side. Then store the result in the box named on the left.',
         'tone': 'orange',
         'notes': 'So = is not the equals sign from math. It is an instruction. Say it out loud '
                  'together: right side first, then store. Have students say it back whenever they '
                  'trace a line. Most later confusion goes away if they keep that order.'},

        *code_check(
            'What is in `speed` after these lines?',
            'speed = 10\n'
            'speed = 25\n'
            'speed = 5 + 5',
            ['10', '25', '45', '5 + 5'], 0,
            'Each line replaces what was there. The last one works out 5 + 5 and stores 10.',
            code_size=28),

        # ---- The same name on both sides
        {'kind': 'code', 'title': 'The same name on both sides',
         'lead': 'In math, `count = count + 1` can\'t be true. In Python it\'s one of the most useful '
                 'lines there is. **Predict** what this prints.',
         'lead_h': 1.15,
         'code': 'count = 0\n'
                 'count = count + 1\n'
                 'count = count + 1\n'
                 'print(count)',
         'code_size': 30, 'width': 7.5,
         'notes': 'On the lesson page this is an animation: press One line and watch the processor '
                  'read the box, do the adding, and store the result.'},

        {'kind': 'bullets', 'title': 'How `count = count + 1` works',
         'bullets': [
             'The processor does the right side first',
             'It looks in the box, finds 0, and adds 1',
             'It stores the 1 back in the same box',
             'The next line does it again, so the program prints 2',
         ],
         'split': 0.5,
         'figure': './decks/m1/fig/s1-9-count.svg',
         'callout': 'Read it as "count **becomes** count plus one"',
         'tone': 'teal',
         'notes': 'Do it on the board too. Draw a box with a number inside. Read the 0, write 0 + 1 '
                  'beside it, erase the 0, and write the 1. The erasing is the point: students who get '
                  'stuck think both values are still in there.'},

        {'kind': 'code', 'title': 'Try it: three versions of line 3',
         'lead': 'Which one doesn\'t care what was in the box before?',
         'code': 'count = count + 1\n'
                 'count = count * 10\n'
                 'count = 7',
         'code_size': 30, 'width': 7.5,
         'notes': 'On the lesson page, the choices under the program change line 3. Have them predict '
                  'what each version prints.'},

        {'kind': 'table', 'title': 'Which one doesn\'t look in the box?',
         'headers': ['Line 3', 'Looks in the box?', 'Prints'],
         'rows': [
             ['`count = count + 1`', 'yes, and finds 1', '2'],
             ['`count = count * 10`', 'yes, and finds 1', '10'],
             ['`count = 7`', 'no', '7'],
         ],
         'widths': [2, 2, 1], 'row_h': 0.75, 'size': 26,
         'callout': '`count = 7` never looks in the box, so the old value doesn\'t matter',
         'tone': 'teal'},

        *code_check(
            'What does this print?',
            'total = 10\n'
            'total = total + 5\n'
            'total = total + 5\n'
            'print(total)',
            ['10', '15', '20', 'An error message'], 2,
            '10, then 10 + 5 is 15, then 15 + 5 is 20.',
            code_size=26),

        # ---- Good names
        {'kind': 'code', 'title': 'Good names',
         'lead': 'Which would you rather find in a program you didn\'t write?',
         'code': 's = 30\n'
                 'side_length = 30',
         'code_size': 32, 'width': 7.5,
         'callout': 'Pick a name that says what\'s in it. Python programmers use lowercase, with `_` '
                    'between the words: **snake case**.',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Capital letters mean something',
         'lead': 'In the setup lines, the two spellings are two different names:',
         'code': 'rangefinder = Rangefinder.get_default_rangefinder()',
         'code_size': 26,
         'callout': '`Rangefinder` is the book on the library\'s shelf. `rangefinder` is the variable '
                    'you made.',
         'tone': 'teal',
         'notes': 'The bookshelf is from Lesson 1-8: XRPLib has one book for each part of the robot.'},

        {'kind': 'check',
         'question': 'Which is the best name for the number of times the robot has turned?',
         'options': ['`t`', '`TurnCount`', '`turn_count`', '`turn count`'],
         'answer': 2,
         'explanation': 'It says what it holds, in snake case. A capitalized name looks like it came '
                        'from a library, and a name can\'t have a space in it.'},

        # ---- Which part goes first?
        {'kind': 'code', 'title': 'Predict: which part goes first?',
         'lead': 'Anything Python can work out to one value is an **expression**. Multiply is `*` and '
                 'divide is `/`. Predict all four. What do the parentheses change?',
         'lead_h': 1.15,
         'code': 'size = 20 + 2 * 5\n'
                 'size = (20 + 2) * 5\n'
                 'size = 20 - 8 / 4\n'
                 'size = 360 / 6',
         'code_size': 30, 'width': 8,
         'notes': 'On the lesson page this is an animation: choose an expression, press Run, and '
                  'watch the processor work it out one part at a time. Get all four predictions '
                  'first.'},

        {'kind': 'table', 'title': 'What Python did',
         'headers': ['Expression', 'First', 'Then'],
         'rows': [
             ['`20 + 2 * 5`', '`20 + 10`', '`30`'],
             ['`(20 + 2) * 5`', '`22 * 5`', '`110`'],
             ['`20 - 8 / 4`', '`20 - 2.0`', '`18.0`'],
             ['`360 / 6`', '`60.0`', ''],
         ],
         'row_h': 0.72, 'size': 26,
         'callout': 'Dividing always gives a number with a decimal point. The robot turns the same '
                    'for 60 and 60.0.',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'The order',
         'bullets': [
             'Parentheses first',
             'Then `*` and `/`',
             'Then `+` and `-`',
             'When it\'s a tie, left to right',
         ],
         'size': 32,
         'callout': 'Get it wrong and Python doesn\'t stop. The robot just drives with the wrong '
                    'number. When you aren\'t sure, add parentheses.',
         'tone': 'orange'},

        {'kind': 'check',
         'question': 'You want the distance around a rectangle that is 30 by 20. That\'s 100. Which '
                     'line gets it right?',
         'options': ['`around = 2 * 30 + 20`', '`around = 2 * (30 + 20)`',
                     '`around = (2 * 30) + 20`', '`around = 30 + 20 * 2`'],
         'answer': 1,
         'explanation': 'The adding has to happen first: 2 * 50 is 100. The first and third both give '
                        '80, and the last gives 70.'},

        # ---- Activity
        {'kind': 'code', 'title': 'Activity · Six expressions', 'tag': 'Activity · Step 1',
         'lead': 'Write down what you think each line prints. Then type them all in, run the '
                 'program, and compare.',
         'lead_h': 1.0,
         'code': 'print(3 + 4 * 2)\n'
                 'print((3 + 4) * 2)\n'
                 'print(10 / 4)\n'
                 'print(10 - 2 - 3)\n'
                 'print(2 * 3 + 4 * 5)\n'
                 'print(100 / 10 / 2)',
         'code_size': 24, 'width': 7,
         'callout': 'For each one you missed, write the order Python used, one part at a time',
         'tone': 'orange'},

        {'kind': 'table', 'title': 'Check your six',
         'headers': ['Line', 'Prints', 'Why'],
         'rows': [
             ['`3 + 4 * 2`', '11', '4 * 2 first'],
             ['`(3 + 4) * 2`', '14', 'the parentheses first'],
             ['`10 / 4`', '2.5', 'dividing gives a decimal'],
             ['`10 - 2 - 3`', '5', 'a tie, so left to right'],
             ['`2 * 3 + 4 * 5`', '26', '6 + 20'],
             ['`100 / 10 / 2`', '5.0', 'a tie, so left to right: 10.0 / 2'],
         ],
         'widths': [2, 1, 3], 'row_h': 0.72, 'size': 24},

        {'kind': 'code', 'title': 'Activity · Follow one box', 'tag': 'Activity · Step 2',
         'lead': 'What does this print? Write down what\'s in `count` after every line.',
         'code': 'count = 0\n'
                 'count = count + 3\n'
                 'count = count * 2\n'
                 'print(count)',
         'code_size': 30, 'width': 7.5,
         'notes': 'After each line: 0, 3, 6. It prints 6.'},

        {'kind': 'steps', 'title': 'Activity · Write your own', 'tag': 'Activity · Step 3',
         'steps': [
             'Start with `sides = 8`. Write a line that stores the turn for a shape with that many '
             'sides, and print it. Then change only the 8 and run it again.',
             'Start with `side_length = 25`. Store the distance around a square in a variable called '
             '`perimeter`, and print it.',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** both programs still work after you change the first '
                    'number',
         'tone': 'green',
         'notes': 'turn = 360 / sides gives 45.0, and perimeter = side_length * 4 gives 100.'},

        {'kind': 'code', 'title': 'Challenge: halfway between', 'tag': 'Activity',
         'lead': 'These are two sensor readings. Store the number exactly halfway between them in '
                 '`middle`. Test it with other readings too.',
         'lead_h': 1.15,
         'code': 'white = 0.25\n'
                 'black = 0.75',
         'code_size': 32, 'width': 7,
         'notes': 'middle = (white + black) / 2 gives 0.5. Without the parentheses it gives 0.625, '
                  'which looks believable. That\'s why students should test it. Lesson 2-1 uses this '
                  'same calculation with their own robot\'s readings, so don\'t hand it out.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Games', 'Score', 'Picking up a coin runs `score = score + 100`.'),
             ('Shopping', 'Checkout', 'Subtotal, discount, tax, total: each has a name so the next '
                                      'line can use it.'),
             ('Science', 'Sensors', 'A thermometer turns a raw reading into degrees with one '
                                    'expression.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What are the two things Python does with a line like `size = 20 + 5`, in order?',
             'Why does `count = count + 1` make sense in Python?',
             'How do you make Python add before it multiplies?',
         ],
         'next': 'Lesson 1-10, Python loops',
         'notes': '1. It works out the right side, then stores the result in the box named on the '
                  'left. 2. It looks up the old value, adds one, and stores the new value in the same '
                  'box. 3. Put the adding in parentheses. Exit ticket: what\'s in x at the end? x = 4, '
                  'then x = x * 2 + 1. (9) Next: Lesson 1-10 uses a variable that Python changes for '
                  'you, every time around a loop.'},
    ],
}
