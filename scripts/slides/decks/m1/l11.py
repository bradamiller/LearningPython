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
    'module': 1, 'lesson': 11,
    'doc': 'module-01-driving/lesson-11-python-functions',
    'title': 'Python Functions',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Define a function in Python and call it',
             'Follow a program as it goes into a function and comes back',
             'Return a value from a function and use it',
             'Explain why a variable made inside a function can\'t be used outside it',
         ],
         'notes': '60 to 75 minutes. Students made their own blocks in Lessons 1-3 and 1-4. Today they '
                  'make their own functions in Python, and some of them hand back an answer.'},

        # ---- Into the function and back
        {'kind': 'bullets', 'title': 'A function in Python',
         'lead': 'Here\'s a function you know:',
         'lead_h': 0.7,
         'bullets': [
             'The first line starts with `def`, for define, and ends with a colon',
             'The lines inside are indented, just like in a loop',
         ],
         'split': 0.44,
         'code': 'def square(side_length):\n'
                 '    for side in range(4):\n'
                 '        drivetrain.straight(side_length)\n'
                 '        drivetrain.turn(90)',
         'code_size': 22},

        {'kind': 'code', 'title': 'Predict: into the function and back',
         'lead': 'Which line runs right after the first one? Where does the program go after `square` '
                 'is finished?',
         'lead_h': 1.0,
         'code': 'def square(side_length):\n'
                 '    for side in range(4):\n'
                 '        drivetrain.straight(side_length)\n'
                 '        drivetrain.turn(90)\n'
                 '\n'
                 'square(20)\n'
                 'drivetrain.straight(30)\n'
                 'square(15)',
         'code_size': 26,
         'notes': 'On the lesson page this is an animation: press One line and watch the dashed box '
                  'while the function runs. What\'s in it, and when does it go away? Stop on the first '
                  'line inside the function and ask what the lighter highlight means: the line that '
                  'made the call is still waiting. That idea carries the whole lesson.'},

        {'kind': 'figure', 'title': 'What did you see?',
         'figure': './decks/m1/fig/s1-11-call.svg',
         'caption': 'The value in the call goes into `side_length`. When the function is finished, its '
                    'variables are gone.',
         'notes': 'At def, Python only learns the name. Nothing moves. At the call, Python jumps into '
                  'the function. When the function is finished, the program carries on after the '
                  'call.'},

        {'kind': 'bullets', 'title': 'The `def` goes above the call',
         'bullets': [
             'At `def`, Python only learns the name',
             'At the call, Python jumps into the function',
             'After it, the program carries on from the call',
         ],
         'callout': 'Python reads from top to bottom, so the `def` has to come **above** the first '
                    'call',
         'tone': 'teal',
         'notes': '"Called before it\'s defined" is the most common first error. The fix is to move the '
                  'def up.'},

        *code_check(
            'This program stops with a `NameError` at line 1. Why?',
            'zigzag(20)\n'
            '\n'
            'def zigzag(cm):\n'
            '    drivetrain.straight(cm)',
            ['`zigzag` needs a capital letter', 'The call comes before the def',
             '`cm` has no value', 'There has to be a loop in it'], 1,
            'At line 1, Python hasn\'t reached the `def` yet, so it doesn\'t know the name `zigzag`. '
            'Move the `def` above the call.',
            lead_h=1.4),

        # ---- A function that hands back an answer
        {'kind': 'bullets', 'title': 'A function that hands back an answer',
         'bullets': [
             '`square` does something',
             'Some functions work something out and hand it back',
             'The word for that is `return`',
         ],
         'split': 0.5, 'size': 28,
         'code': 'def halfway(cm):\n'
                 '    return cm / 2',
         'code_size': 26},

        {'kind': 'code', 'title': 'Predict: what will `middle` hold?',
         'lead': 'The robot drives to the middle and comes back. What will `middle` hold after line 4?',
         'code': 'def halfway(cm):\n'
                 '    return cm / 2\n'
                 '\n'
                 'middle = halfway(60)\n'
                 'print(middle)\n'
                 'drivetrain.straight(middle)\n'
                 'drivetrain.turn(180)\n'
                 'drivetrain.straight(middle)',
         'code_size': 26,
         'notes': 'Line 4 is middle = halfway(60). On the lesson page this is an animation: press One '
                  'line and watch where the number goes.'},

        {'kind': 'bullets', 'title': 'Where does the number go?',
         'bullets': [
             '`return` works out the value and carries it back to the line that made the call',
             'There it takes the place of `halfway(60)`',
             'So line 4 becomes `middle = 30.0`',
         ],
         'split': 0.45,
         'figure': './decks/m1/fig/s1-11-answer.svg',
         'callout': 'A `return` also ends the function. Nothing after it in the function runs.',
         'tone': 'teal'},

        *code_check(
            'What does this program print?',
            'def double(n):\n'
            '    return n * 2\n'
            '\n'
            'x = double(4) + 1\n'
            'print(x)',
            ['4', '8', '9', '10'], 2,
            '`double(4)` hands back 8. Then the program adds 1 and stores 9 in `x`.',
            code_size=26),

        # ---- What happens inside stays inside
        {'kind': 'code', 'title': 'Predict: use `far` outside the function',
         'lead': '`far` is made inside this function. What will happen if the last line is '
                 '`print(far)`?',
         'code': 'def drive_double(cm):\n'
                 '    far = cm * 2\n'
                 '    drivetrain.straight(far)\n'
                 '\n'
                 'drive_double(15)\n'
                 'print("done")',
         'code_size': 28,
         'notes': 'On the lesson page this is an animation: run it with print("done"), then change the '
                  'last line to print(far) and run it again.'},

        {'kind': 'bullets', 'title': 'Why does it stop?',
         'bullets': [
             '`far` belongs to the function. It\'s a **local variable**',
             'It goes away when the function is finished',
             'When the last line asks for it, there\'s nothing with that name',
         ],
         'split': 0.45,
         'figure': './decks/m1/fig/s1-11-local.svg',
         'callout': 'If the main program needs a value from a function, the function has to `return` it',
         'tone': 'orange'},

        {'kind': 'bullets', 'title': 'A function can look outside',
         'bullets': [
             'It doesn\'t work the same in the other direction',
             'A function **can** use a name from the main program',
         ],
         'callout': 'That\'s why every function can use the one `drivetrain` you set up at the top',
         'tone': 'teal',
         'notes': 'Don\'t say that functions can\'t see outside themselves. Every robot program proves '
                  'that wrong. The rule is: Python looks inside the function first, then outside. '
                  'Setting an outside variable from inside a function is a different matter, and Module '
                  '1 never needs it. If someone tries it, they\'ve made a new local variable with the '
                  'same name.'},

        {'kind': 'check',
         'question': 'Two different functions both have a parameter called `size`. What happens?',
         'options': ['Python stops with an error', 'The second one replaces the first',
                     'Each function has its own size, so there is no problem',
                     'They always hold the same value'],
         'answer': 2,
         'explanation': 'Parameters are local too. Each call gets its own, and they go away when the '
                        'function is finished.'},

        # ---- A value to fall back on
        {'kind': 'code', 'title': 'Predict: a value to fall back on',
         'lead': 'Most of your squares are 20 cm. It would be nice to leave the number out. The first '
                 'line has an `=` in it now. What size will `square()` draw?',
         'lead_h': 1.15,
         'code': 'def square(side_length=20):\n'
                 '    for side in range(4):\n'
                 '        drivetrain.straight(side_length)\n'
                 '        drivetrain.turn(90)\n'
                 '\n'
                 'square()',
         'code_size': 26,
         'notes': 'On the lesson page this is an animation: run square(), then try square(10) and '
                  'square(30).'},

        {'kind': 'figure', 'title': 'The 20 is a default',
         'figure': './decks/m1/fig/s1-11-default.svg',
         'caption': 'Python uses a **default** only when the call doesn\'t give a value. If a function '
                    'has several parameters, the ones with defaults go last.'},

        *code_check(
            'How long are the sides that this call drives?',
            'def rectangle(length, width=10):\n'
            '    ...\n'
            '\n'
            'rectangle(30)',
            ['30 and 30', '30 and 10', '10 and 10', 'It\'s an error: two values are needed'], 1,
            '30 goes into `length`, the first parameter. There\'s no second value, so `width` falls '
            'back to 10.',
            split=0.46, lead_h=1.4),

        # ---- Activity
        {'kind': 'bullets', 'title': 'Activity · Build a shape library', 'tag': 'Activity · Step 1',
         'lead': 'Start a new file with the setup lines from Lesson 1-8.',
         'bullets': [
             'Write `calculate_angle(sides)` so that it returns the turn for a shape with that many '
             'sides',
             'Test it with `print()` before the robot moves',
         ],
         'callout': 'Which values do you already know the answers to?',
         'tone': 'orange',
         'notes': 'If it prints None, the function printed the answer instead of returning it, or the '
                  'return is missing. They know 90 for a square, 120 for a triangle and 60 for a '
                  'hexagon.'},

        {'kind': 'code', 'title': 'Activity · Write polygon', 'tag': 'Activity · Step 2',
         'lead': 'You built this function with blocks in Lesson 1-4. Replace each comment with Python:',
         'code': 'def polygon(sides, side_length):\n'
                 '    # work out the turn with calculate_angle, and store it\n'
                 '    # once for each side:\n'
                 '        # drive one side\n'
                 '        # turn',
         'code_size': 26,
         'callout': 'Draw a square first. Then draw two other shapes, and predict what each one looks '
                    'like.',
         'tone': 'orange',
         'notes': 'If it draws one side, the two drive lines aren\'t both indented under the for. More '
                  'support: give them calculate_angle and have them write polygon.'},

        {'kind': 'bullets', 'title': 'Activity · Write calculate_perimeter', 'tag': 'Activity · Step 3',
         'lead': 'The **perimeter** is the distance around a shape. Write '
                 '`calculate_perimeter(sides, side_length)` so that it **returns** the perimeter. After '
                 'each shape, print how far the robot drove.',
         'lead_h': 1.5,
         'bullets': [
             '**You\'ve succeeded when:**',
             ['the robot draws three different shapes with one function',
              'the shell shows the right distance for each one',
              'only `calculate_angle` has a division in it'],
         ],
         'size': 26},

        {'kind': 'code', 'title': 'Check your library',
         'code': 'def calculate_angle(sides):\n'
                 '    return 360 / sides\n'
                 '\n'
                 'def polygon(sides, side_length):\n'
                 '    angle = calculate_angle(sides)\n'
                 '    for side in range(sides):\n'
                 '        drivetrain.straight(side_length)\n'
                 '        drivetrain.turn(angle)\n'
                 '\n'
                 'def calculate_perimeter(sides, side_length):\n'
                 '    return sides * side_length\n'
                 '\n'
                 'board.wait_for_button()\n'
                 'polygon(4, 20)\n'
                 'print(calculate_perimeter(4, 20))',
         'code_size': 18, 'width': 8,
         'notes': 'Show this only after students have their own version running.'},

        {'kind': 'bullets', 'title': 'Challenge: a default for polygon', 'tag': 'Activity',
         'bullets': [
             'Give `side_length` a default in `polygon`',
             'How do you call it now for a hexagon of the usual size?',
             'Check that you can still ask for another size',
         ],
         'notes': 'def polygon(sides, side_length=20):, then polygon(6), and polygon(6, 10) still '
                  'works. More challenge: use polygon in a loop to draw a pattern, like Lesson 1-10\'s '
                  'flower.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Libraries', 'XRPLib', '`straight()` is a function somebody wrote with `def`, just like '
                                     'yours.'),
             ('Teams', 'Sharing the work', 'Each person writes a few functions, and the program calls '
                                           'them all.'),
             ('Maps', 'Directions', 'One function works out the distance between two places and '
                                    'returns it to the app.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What happens at the `def` line? What happens at the call?',
             'What does `return` do?',
             'Your main program needs a number that a function worked out. How does it get it?',
         ],
         'next': 'Lesson 1-12, a project of your own',
         'notes': '1. At def, Python learns the name. At the call, it runs the function. 2. It ends '
                  'the function and hands a value back to the line that made the call. 3. The function '
                  'returns it, and the call stores it in a variable. Exit ticket: write add(a, b) so '
                  'that it returns the two numbers added together.'},
    ],
}
