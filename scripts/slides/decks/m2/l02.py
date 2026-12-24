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


SPIRAL = '''side = 10
while side < 25:
    drivetrain.straight(side)
    drivetrain.turn(90)
    side = side + 5
print("Done. side is", side)'''

DECK = {
    'module': 2, 'lesson': 2,
    'doc': 'module-02-line-tracking/lesson-02-drive-to-the-edge',
    'title': 'Drive to the Edge and Stop',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write a `while` loop that repeats until something changes',
             'Compare two values and predict `True` or `False`',
             'Drive the robot and check a sensor at the same time',
             'Find out why a loop never ends, and fix it',
         ],
         'notes': '50 to 60 minutes. Each group needs a taped circle on the floor or on a '
                  'whiteboard panel, and its threshold from Lesson 2-1. Expect about a third of '
                  'the class to write a loop that never ends. That\'s the lesson, so don\'t warn '
                  'them.'},

        {'kind': 'bullets', 'title': 'Talk about it: how many times?',
         'bullets': [
             'You put the robot somewhere inside a taped circle, and it has to stop at the tape',
             'You could drive 1 cm on every pass of a `for` loop',
             'What number would you put in the blank?',
         ],
         'split': 0.52,
         'code': 'for i in range(____):',
         'code_size': 24,
         'notes': 'Let students suggest numbers, then ask what happens if the robot starts '
                  'somewhere else in the circle.'},

        {'kind': 'bullets', 'title': 'Why is that hard?',
         'bullets': [
             'You don\'t know how far away the tape is, so you don\'t know how many passes it takes',
             'A `for` loop needs a count before it starts',
         ],
         'callout': 'This job needs a loop that keeps going **until something happens**.',
         'tone': 'green'},

        {'kind': 'code', 'title': 'A loop that checks before every pass',
         'lead': 'That loop is called `while`. This one draws longer and longer sides.',
         'lead_h': 0.7,
         'code': SPIRAL, 'code_size': 24,
         'callout': '**Predict:** how long is the last side? What number does the last line print?',
         'tone': 'teal',
         'notes': 'Have students write down both numbers. On the lesson page this is an animation: '
                  'press One line to go a line at a time, or change the limit and the amount it grows.'},

        {'kind': 'figure', 'title': 'The last side is 20 cm, and it prints 25',
         'figure': './decks/m2/fig/s2-2-spiral.svg',
         'caption': 'The sides are 10, 15 and 20. Then `side` is 25, and `25 < 25` is `False`.',
         'notes': 'This is the end of the run in the animation on the lesson page. Go '
                  'through it one line at a time with anyone who said 25 for the last side.'},

        {'kind': 'table', 'title': 'Change a number, and predict again',
         'headers': ['Line 2', 'Line 5', 'Last side', 'It prints'],
         'widths': [3.6, 3.6, 2, 2],
         'row_h': 0.85, 'size': 24,
         'rows': [['`while side < 20:`', '`side = side + 5`', '____', '____'],
                  ['`while side < 30:`', '`side = side + 5`', '____', '____'],
                  ['`while side < 25:`', '`side = side + 10`', '____', '____']],
         'callout': '`side` starts at 10 every time.', 'tone': 'teal',
         'notes': 'Students can check each one in the animation on the lesson page by changing the '
                  'limit or the amount it grows.'},

        {'kind': 'table', 'title': 'When does it check?',
         'headers': ['Line 2', 'Line 5', 'Last side', 'It prints'],
         'widths': [3.6, 3.6, 2, 2],
         'row_h': 0.75, 'size': 24,
         'rows': [['`while side < 20:`', '`side = side + 5`', '15 cm', '20'],
                  ['`while side < 30:`', '`side = side + 5`', '25 cm', '30'],
                  ['`while side < 25:`', '`side = side + 10`', '20 cm', '30']],
         'callout': 'Python checks **before every pass**. `True`: the whole loop body runs. '
                    '`False`: the loop is over.',
         'tone': 'green',
         'notes': 'In the last row, side gets bigger than the limit during a pass, and the loop '
                  'only finds out at the next check.'},

        *check_code('How many times does this loop print?',
                    '''n = 1
while n < 10:
    print(n)
    n = n * 2''',
                    ['3', '4', '9', '10'], 1,
                    'It prints 1, 2, 4 and 8. Then `n` is 16, and `16 < 10` is `False`.',
                    code_size=26),

        {'kind': 'table', 'title': 'True or False?',
         'lead': 'The part after `while` is a question with two possible answers. **Predict** each one.',
         'headers': ['', '`left` is 0.2', '`left` is 0.5', '`left` is 0.8'],
         'widths': [3, 2, 2, 2],
         'row_h': 0.8, 'size': 24,
         'rows': [[f'`left {op} 0.5`', '____', '____', '____'] for op in ('<', '>', '==', '!=')],
         'notes': 'Students can guess what == and != mean from the animation on the lesson page, '
                  'which prints the answer for any pair they pick.'},

        {'kind': 'table', 'title': 'Check your answers',
         'headers': ['', '`left` is 0.2', '`left` is 0.5', '`left` is 0.8'],
         'widths': [3, 2, 2, 2],
         'row_h': 0.8, 'size': 24,
         'rows': [['`left < 0.5`', '**True**', 'False', 'False'],
                  ['`left > 0.5`', 'False', 'False', '**True**'],
                  ['`left == 0.5`', 'False', '**True**', 'False'],
                  ['`left != 0.5`', '**True**', 'False', '**True**']],
         'notes': 'The middle column is the one to talk about: 0.5 is not less than 0.5.'},

        {'kind': 'table', 'title': 'Comparisons in Python',
         'headers': ['Python', 'Means'],
         'widths': [2, 6],
         'row_h': 0.75, 'size': 24,
         'rows': [['`<`  and  `>`', 'less than, greater than'],
                  ['`<=`  and  `>=`', 'less than or equal, greater than or equal'],
                  ['`==`', 'equal to'],
                  ['`!=`', 'not equal to']],
         'callout': 'One `=` stores a value. Two of them ask a question.',
         'tone': 'orange'},

        {'kind': 'check',
         'question': 'Your threshold is 0.5 and white floor reads about 0.2. Which comparison is '
                     'True while the robot is still on the floor?',
         'options': ['`left > 0.5`', '`left < 0.5`', '`left == 0.5`', '`left = 0.5`'],
         'answer': 1,
         'explanation': '0.2 < 0.5 is True. On the tape the reading is about 0.8, and then it\'s '
                        'False.'},

        {'kind': 'bullets', 'title': 'Driving while you look',
         'bullets': [
             '`straight(30)` doesn\'t give the program back until the robot has driven 30 cm, so '
             'nothing can check a sensor on the way',
             '`set_effort()` only **starts** the motors. The next line runs right away.',
             'The motors stay on until you stop them',
         ],
         'split': 0.5,
         'code': '''# left effort, right effort
drivetrain.set_effort(0.3, 0.3)

drivetrain.stop()''',
         'code_size': 20,
         'notes': 'Students used the block version of this command in Lesson 1-5.'},

        *check_code('What does the robot do when it runs these two lines?',
                    '''drivetrain.set_effort(0.3, 0.3)
drivetrain.stop()''',
                    ['Drives 30 cm and stops', 'Barely moves', 'Drives for 0.3 seconds',
                     'Drives until it sees tape'], 1,
                    '`set_effort` starts the motors and moves on at once, so `stop` runs a tiny '
                    'moment later.'),

        {'kind': 'code', 'title': 'Your threshold goes into `robot.py`', 'tag': 'Activity',
         'lead': 'Put it just above `get_left()`:',
         'lead_h': 0.8,
         'code': 'THRESHOLD = 0.5          # use YOUR number',
         'code_size': 26,
         'callout': 'Capital letters tell the reader that it\'s a setting, and that the program '
                    'won\'t change it.',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Paste above `RUN`: drive until the line', 'tag': 'Activity',
         'code': '''def test_drive_to_line():
    # start inside the circle
    # drive forward for as long as the left sensor sees floor
    # stop the motors
    # print the reading that ended the loop
    pass''',
         'code_size': 22,
         'notes': 'The outline leaves out reading the sensor again on purpose. Don\'t point it out.'},

        {'kind': 'steps', 'title': 'Step 1 · Write it and run it',
         'steps': [
             'Turn the comments into Python',
             'Set the run line to `test_drive_to_line()`',
             'Point the robot at the tape. **Keep a hand near it** the first time.',
         ],
         'callout': '**You\'ve succeeded when** the robot stops at the tape from three different '
                    'distances.',
         'tone': 'green',
         'notes': 'More support: give them the first line, left = get_left(), and the while line.'},

        {'kind': 'bullets', 'title': 'If something goes wrong', 'tag': 'Activity',
         'bullets': [
             '**It stops right away:** what did the sensor read? Print it.',
             '**It never stops:** good, now you have a real bug to find. Pick the robot up.',
         ],
         'callout': 'Which line of your program changes the value that `while` checks?',
         'tone': 'orange',
         'notes': 'Stops right away: the threshold is too low, or the robot started on the tape. '
                  'Never stops: ask the question on the slide before students open the animation '
                  'on the lesson page.'},

        {'kind': 'code', 'title': 'Which program stops at the tape?',
         'code': '''# Program A
left = get_left()
while left < THRESHOLD:
    drivetrain.set_effort(0.3, 0.3)
drivetrain.stop()
print("Line!")

# Program B
left = get_left()
while left < THRESHOLD:
    drivetrain.set_effort(0.3, 0.3)
    left = get_left()
drivetrain.stop()
print("Line!")''',
         'code_size': 19,
         'notes': 'Show this after students have looked for the bug in their own program. Ask what '
                  'left is after ten passes in each program. On the '
                  'lesson page both are in one animation: choose where the sensor is read, and watch the variable left.'},

        {'kind': 'figure', 'title': 'Program A never stops',
         'figure': './decks/m2/fig/s2-2-edge-two.svg',
         'caption': 'A reads the sensor only once, so `left` never changes, and the question never '
                    'changes its answer.',
         'notes': 'A loop that can\'t end is called an infinite loop. B reads the sensor again on '
                  'every pass.'},

        {'kind': 'code', 'title': 'Fixing an infinite loop',
         'lead': 'A loop that can\'t end is called an **infinite loop**. Read the sensor again on '
                 'every pass, or read it in the `while` line itself:',
         'lead_h': 1.2,
         'code': '''while get_left() < THRESHOLD:
    drivetrain.set_effort(0.3, 0.3)
drivetrain.stop()''',
         'code_size': 24,
         'callout': 'Now there\'s no variable to forget.',
         'tone': 'green',
         'notes': 'Both ways are fine. Most loops in this course read the sensor in the while line.'},

        {'kind': 'steps', 'title': 'Step 2 · Whichever sensor gets there first',
         'steps': [
             'If the robot meets the tape at an angle, the right sensor may get there first. Make '
             'the robot stop when **either** sensor finds the tape.',
             'Say it in words first: "keep driving while ..."',
             'Put `and` between two questions in one `while` line. Then both have to be `True` for '
             'the loop to go on.',
         ],
         'callout': '**You\'ve succeeded when** it stops at the tape from both sides, at an angle.',
         'tone': 'green',
         'notes': 'Words that work: keep driving while the left sensor sees floor and the right '
                  'sensor sees floor.'},

        {'kind': 'code', 'title': 'Check your test',
         'code': '''def test_drive_to_line():
    while get_left() < THRESHOLD and get_right() < THRESHOLD:
        drivetrain.set_effort(0.3, 0.3)
    drivetrain.stop()
    print("Line detected!", get_left(), get_right())''',
         'code_size': 22,
         'callout': 'Most loops in this course read the sensors in the `while` line.',
         'tone': 'green',
         'notes': 'Show this only after students have run theirs. A version with variables is just '
                  'as good if it works. The teacher copy, with both versions, is in the page\'s '
                  'teacher mode.'},

        {'kind': 'bullets', 'title': 'Challenge · How fast can it go?', 'tag': 'Activity',
         'bullets': [
             'What\'s the highest effort that still stops on the tape?',
             'What happens above it, and why?',
         ],
         'notes': 'The robot coasts, and the loop only checks once per pass. At high effort it can '
                  'roll over the tape between two checks.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Home', 'Heating', 'The furnace runs while the room is colder than the setting.'),
             ('Garage', 'Garage doors',
              'The motor runs until a switch at the end of the track is pressed.'),
             ('Games', 'Game loops',
              'Draw, check the buttons, repeat, while the player is still in the game.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'When do you use `while` instead of `for`?',
             'When does Python check the comparison?',
             'Your robot never stops. What do you look for first?',
         ],
         'next': 'in Lesson 2-3 the robot turns around at the tape and keeps going',
         'notes': 'Answers: 1. When you don\'t know how many passes it will take. 2. Before every '
                  'pass. 3. Something in the loop has to change what the while line checks. Is the '
                  'sensor read again?\n\n'
                  'Exit ticket: write a loop that turns the robot on the spot until the right '
                  'sensor sees tape. (while get_right() < THRESHOLD: around '
                  'drivetrain.set_effort(-0.3, 0.3), then stop().)'},
    ],
}
