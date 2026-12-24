def check_code(question, code, options, answer, explanation, code_size=20, split=0.5):
    """A knowledge check with a program beside it: the question, then the answer."""
    letters = 'ABCD'
    plain = [f'{letters[i]}.  {o}' for i, o in enumerate(options)]
    shown = [f'**{o}**' if i == answer else o for i, o in enumerate(plain)]
    base = {'kind': 'bullets', 'lead': question, 'lead_h': 1.35, 'code': code,
            'code_size': code_size, 'split': split, 'size': 24}
    return [
        dict(base, title='Check your understanding', bullets=plain,
             notes=f'Answer: {letters[answer]}. {explanation}'),
        dict(base, title='Answer', bullets=shown, callout=explanation, tone='green'),
    ]


DECK = {
    'module': 2, 'lesson': 4,
    'doc': 'module-02-line-tracking/lesson-04-random-turns',
    'title': 'Random Turns',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Get a random whole number in Python',
             'Test several versions of a program and choose the best one',
             'Change one part of a program that already works',
         ],
         'notes': '40 to 50 minutes. The bouncing robot goes back and forth along one line. Today it '
                  'explores the whole circle.'},

        {'kind': 'bullets', 'title': 'Talk about it: a different turn',
         'bullets': [
             'The robot turns 180 degrees at the tape',
             'Would always turning 100 degrees be better?',
             'What would the path look like after a few minutes?',
         ],
         'notes': 'Let students draw the path on the board, one bounce at a time.'},

        {'kind': 'bullets', 'title': 'Any fixed turn makes a pattern',
         'bullets': [
             'The robot keeps visiting the same places',
         ],
         'split': 0.5,
         'figure': '/img/lesson-m2-04/random-bounce-step1-still.svg',
         'crop': (0.0, 0.0, 0.4925, 0.83),
         'callout': 'To break the pattern, let Python choose the number.',
         'tone': 'green',
         'notes': 'The picture is one minute of always turning 180 degrees. Always turning 100 '
                  'draws another pattern, and then repeats it.'},

        {'kind': 'code', 'title': 'A different number every time',
         'lead': 'Type this into a **new file**, and run it a few times. The robot can stay on the '
                 'desk.',
         'lead_h': 0.8,
         'code': '''import random

for i in range(5):
    print(random.randint(1, 6))''',
         'code_size': 26,
         'callout': 'What\'s the smallest number you ever see? The largest? What does `randint` do '
                    'with its two values?',
         'tone': 'teal',
         'notes': 'Have everyone run it at least four times before you talk about it. Collect the '
                  'smallest and largest numbers from the whole class.'},

        {'kind': 'bullets', 'title': 'What does `randint` do?',
         'bullets': [
             '`random.randint(1, 6)` gives you one whole number from 1 to 6',
             '**Both ends count**, so it\'s like rolling a die',
             '`random` is a **module**, a set of functions that comes with Python',
             '`import` makes it ready to use, and it goes at the top of the file',
         ]},

        {'kind': 'check',
         'question': 'Which line can give 10, 11 or 12, and nothing else?',
         'options': ['`random.randint(10, 13)`', '`random.randint(10, 12)`', '`random.randint(3)`',
                     '`random.randint(9, 12)`'],
         'answer': 1,
         'explanation': 'Both ends count, so the first and last numbers you give are the smallest '
                        'and largest you can get.'},

        {'kind': 'table', 'title': 'Which turns explore best?',
         'lead': '**Predict:** which covers the most floor? Which could lose the robot? Then run each '
                 'for at least ten bounces.',
         'headers': ['Turn', 'Floor covered', 'Did it leave the circle?'],
         'widths': [3.2, 2.4, 3],
         'row_h': 0.72, 'size': 24,
         'rows': [['`turn(180)`', '____', '____'],
                  ['`randint(170, 190)`', '____', '____'],
                  ['`randint(90, 270)`', '____', '____'],
                  ['`randint(45, 315)`', '____', '____']],
         'callout': 'Compare with another group. Why aren\'t your numbers the same?',
         'tone': 'teal',
         'notes': 'On the lesson page this is an animation: press a turn to start it, and use Fast '
                  'forward. Give each group one row to run three times, and collect the '
                  'numbers on the board. The groups won\'t agree, and that\'s worth talking about: '
                  'one run of a random program doesn\'t tell you much.'},

        {'kind': 'figure', 'title': 'One run of each random turn',
         'figure': '/img/lesson-m2-04/random-bounce-ranges-still.svg',
         'caption': 'Your numbers will be different. Every run is.',
         'notes': 'Show this only after the table is filled in. These are 90-second runs of the '
                  'animation on the lesson page. turn(180) isn\'t shown: it goes back and forth '
                  'along one line.'},

        {'kind': 'bullets', 'title': 'Why do they come out that way?',
         'bullets': [
             '**Close to 180:** the robot goes almost straight back, so it covers the same strip again',
             '**Very small or very large turns:** they barely change its direction, so it can drive '
             'across the tape and out',
             '`randint(90, 270)`**:** it changes direction a lot every time, so the paths spread out',
         ],
         'callout': 'It isn\'t perfect. At a low angle to the tape, a turn near 90 can still point '
                    'the robot outward.',
         'tone': 'orange',
         'notes': 'A real robot does that too. In our model, randint(90, 270) leaves the circle in '
                  'about half of the two-minute runs. If a group wants to fix that, let them try a '
                  'narrower range on the robot.'},

        {'kind': 'steps', 'title': 'Step 1 · Copy the test',
         'steps': [
             'Put `import random` at the top of `robot.py`, with the other imports',
             'Copy `test_bounce()`, and name the copy `test_random_bounce()`',
         ],
         'callout': 'Keep the old one. Your file is a record of everything your robot has learned '
                    'to do.',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Step 2 · Change the turn',
         'steps': [
             'In the copy, pick a random turn from the range you think is best, and store it in a '
             'variable called `angle`',
             'Print it, and then turn by that much',
             'Run it',
         ],
         'callout': '**You\'ve succeeded when** almost every bounce prints a different number, and '
                    'the robot visits new parts of the circle.',
         'tone': 'green',
         'notes': 'Students change only the if part. The rest of the test stays the same.'},

        {'kind': 'code', 'title': 'Check your test',
         'code': '''def test_random_bounce():
    while True:
        if is_either_on_line():
            drivetrain.stop()
            angle = random.randint(90, 270)
            print("Turning", angle)
            drivetrain.turn(angle)
        else:
            drivetrain.set_effort(0.3, 0.3)''',
         'code_size': 24,
         'notes': 'Show this only after students have run theirs on the robot. Another range is '
                  'fine.'},

        *check_code('A student wrote this inside the `if`. The shell says Turning 140, but the '
                    'robot turns a different amount. Why?',
                    '''print("Turning", random.randint(90, 270))
drivetrain.turn(random.randint(90, 270))''',
                    ['The robot turns badly', 'Each randint picks its own number',
                     'print changes the number', '140 is not in the range'], 1,
                    'Two calls give two numbers. Store one in a variable, and use the variable twice.',
                    split=0.46),

        {'kind': 'bullets', 'title': 'Challenge · A random speed too', 'tag': 'Activity',
         'bullets': [
             'Pick a random speed after each bounce',
             '`randint` only gives whole numbers, and an effort of 1 is full speed',
             'How can you get something between 0.2 and 0.5?',
         ],
         'notes': 'Dividing by 100 is the part to find. Most students try randint(0.2, 0.5) first '
                  'and get an error. The solution is in the teacher copy, in the page\'s teacher '
                  'mode.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Cleaning', 'Robot vacuums',
              'Simple ones bounce around a room at random, just like yours.'),
             ('Games', 'New worlds', 'Random numbers build a different map every time you play.'),
             ('Weather', 'Forecasts',
              'Computers run many slightly different versions to see how sure they can be.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What can `random.randint(5, 8)` give you?',
             'Why is a random turn better than a fixed one here?',
             'Why should you run a random program more than once before you judge it?',
         ],
         'next': 'in Lesson 2-5 the robot stops bouncing off the line and starts to follow it',
         'notes': 'Answers: 1. 5, 6, 7 or 8. 2. A fixed turn makes a pattern, so the robot keeps '
                  'visiting the same places. 3. Every run is different, so one run can be lucky or '
                  'unlucky.\n\n'
                  'Exit ticket: write a line that turns the robot a random amount between 30 and 60 '
                  'degrees to the right. (drivetrain.turn(-random.randint(30, 60)))'},
    ],
}
