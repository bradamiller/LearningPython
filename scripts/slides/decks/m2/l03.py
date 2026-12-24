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
    'module': 2, 'lesson': 3,
    'doc': 'module-02-line-tracking/lesson-03-bounce-driving',
    'title': 'Bounce Driving',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Use `if` and `else` to choose between two actions',
             'Write a loop that keeps running until you stop it',
             'Join two questions with `and` or `or`',
             'Write a function that answers yes or no',
         ],
         'notes': '50 to 60 minutes. Last time the robot stopped at the tape and the program was '
                  'over. Today it turns around and keeps going, bouncing inside the circle until '
                  'someone stops it.'},

        {'kind': 'code', 'title': 'One of two things',
         'lead': 'On every pass your robot has a choice: is there tape here, or not? Python makes a '
                 'choice with `if` and `else`.',
         'lead_h': 1.1,
         'code': '''for side in range(4):
    if side < 2:
        drivetrain.straight(30)
    else:
        drivetrain.straight(15)
    drivetrain.turn(90)''',
         'code_size': 23,
         'callout': '**Predict:** which sides are long, and which are short? Why does the robot '
                    'turn at the end of every side?',
         'tone': 'teal',
         'notes': 'Have students sketch the shape. Remind them that side counts 0, 1, 2, 3. On the '
                  'lesson page this is an animation: press One line to go a line at a time.'},

        {'kind': 'bullets', 'title': 'Two long sides, then two short ones',
         'bullets': [
             'Sides 0 and 1: `side < 2` is `True`',
             'Sides 2 and 3: `side < 2` is `False`',
             'The robot turns after every one',
         ],
         'split': 0.42,
         'figure': './decks/m2/fig/s2-3-branch-less.svg',
         'notes': 'This is the end of the run in the animation on the lesson page. The green dot is '
                  'where the robot started.'},

        {'kind': 'code', 'title': 'Two other questions',
         'lead': 'The rest of the program stays the same. **Predict** the shape for each new line 2:',
         'lead_h': 0.9,
         'code': '''    if side == 3:


    if side > 5:''',
         'code_size': 28, 'width': 6.5,
         'notes': 'Students sketch both shapes, then choose the same questions in the animation on '
                  'the lesson page.'},

        {'kind': 'figure', 'title': 'What did you see?',
         'figure': './decks/m2/fig/s2-3-branch-two.svg',
         'caption': '`side == 3`: only the last side is long. `side > 5` is never `True`, so all '
                    'four sides are short.'},

        {'kind': 'bullets', 'title': 'One part or the other',
         'bullets': [
             'Python runs the `if` part when the answer is `True`, and the `else` part when it\'s '
             '`False`',
             'It never runs both',
             'The turn isn\'t indented under either one, so it happens on every pass',
         ],
         'split': 0.52,
         'code': '''for side in range(4):
    if side < 2:
        drivetrain.straight(30)
    else:
        drivetrain.straight(15)
    drivetrain.turn(90)''',
         'code_size': 19},

        *check_code('What does this print?',
                    '''temperature = 15
if temperature > 20:
    print("warm")
else:
    print("cold")
print("done")''',
                    ['warm, done', 'cold', 'cold, done', 'warm, cold, done'], 2,
                    '`15 > 20` is `False`, so the `else` part runs. The last line isn\'t indented, '
                    'so it always runs.', code_size=24),

        {'kind': 'bullets', 'title': 'Step 1 · Say it in words', 'tag': 'Activity',
         'lead': 'The robot should drive, turn around when it meets the tape, and never stop. With '
                 'a partner, finish this on paper:',
         'lead_h': 1.1,
         'bullets': [
             'Over and over:',
             ['if ____________, then ____________.',
              'Otherwise, ____________.'],
         ],
         'notes': 'One that works: over and over, if the sensor sees tape, then stop and turn '
                  'around. Otherwise, drive forward. Don\'t show it before pairs have written '
                  'theirs.'},

        {'kind': 'code', 'title': 'A loop that runs until you stop the robot', 'tag': 'Activity',
         'code': 'while True:',
         'code_size': 32,
         'callout': '**Think about it:** why does that never end?',
         'tone': 'teal',
         'notes': 'The loop goes on while its question is True, and True never changes. It isn\'t a '
                  'mistake: robots run a loop like this the whole time they\'re on.'},

        {'kind': 'code', 'title': 'Paste above `RUN`: the bounce', 'tag': 'Activity',
         'lead': 'Turn your sentence into Python. Use the left sensor for now.',
         'lead_h': 0.8,
         'code': '''def test_bounce():
    # loop until someone stops the robot:
    #     decide: is the left sensor on tape?
    #     do one thing if it is, and another if it isn't
    pass''',
         'code_size': 23,
         'notes': 'More support: write if alone first, and stop at the tape. Then add the else.'},

        {'kind': 'steps', 'title': 'Step 2 · Write it and run it',
         'steps': [
             'Write `test_bounce()`, and set the run line to `test_bounce()`',
             'Start the robot inside the circle',
             'To stop it, press **reset** on the robot, or **Stop** in XRP Code',
         ],
         'callout': '**You\'ve succeeded when** the robot bounces at least five times without help.',
         'tone': 'green',
         'notes': 'Do you need stop() before the turn? turn() works without it, but the robot turns '
                  'more cleanly if it stops first. Let students compare.'},

        {'kind': 'bullets', 'title': 'If something goes wrong', 'tag': 'Activity',
         'bullets': [
             '**It drives through the tape:** which way does your comparison point? Tape gives a '
             '**big** number.',
             '**It turns and turns without driving:** what does the sensor read on the floor? '
             'Print it.',
         ],
         'notes': 'It turns and turns: the threshold is below the floor reading, so everything '
                  'looks like tape. Send them back to their Lesson 2-1 numbers.'},

        {'kind': 'figure', 'title': 'A working bounce',
         'figure': './decks/m2/fig/s2-3-bounce-two.svg',
         'caption': 'Only one of the two parts runs on each pass.',
         'notes': 'Show this once most robots bounce. On the lesson page this is an animation '
                  'inside "Watch a working bounce": press Run, or One line to see which line runs.'},

        {'kind': 'bullets', 'title': 'Step 3 · Look at the path', 'tag': 'Activity',
         'bullets': [
             'Let the robot run for a minute',
             'Which parts of the circle does it never visit?',
             'Write down why. You\'ll fix that in Lesson 2-4.',
         ],
         'notes': 'It always turns 180 degrees, so it goes back the way it came.'},

        {'kind': 'table', 'title': 'Two questions at once',
         'lead': 'Go home if the battery is low **or** something is too close. **Predict** all eight '
                 'answers:',
         'headers': ['`battery < 20`', '`distance < 10`', '`or`', '`and`'],
         'row_h': 0.72, 'size': 24,
         'rows': [['False', 'False', '____', '____'],
                  ['True', 'False', '____', '____'],
                  ['False', 'True', '____', '____'],
                  ['True', 'True', '____', '____']],
         'notes': 'The robot only looks with its left eye. Ask: what if the right sensor gets to the '
                  'tape first? Students used and in Lesson 2-2. There\'s also or. This robot has '
                  'nothing to do with tape. Fill in the or column first, then the '
                  'and column. On the lesson page this is an animation: change battery, distance '
                  'and the word between them.'},

        {'kind': 'table', 'title': 'Check your table',
         'headers': ['`battery < 20`', '`distance < 10`', '`or`', '`and`'],
         'row_h': 0.72, 'size': 24,
         'rows': [['False', 'False', 'False', 'False'],
                  ['True', 'False', '**True**', 'False'],
                  ['False', 'True', '**True**', 'False'],
                  ['True', 'True', '**True**', '**True**']],
         'callout': '`or`: one `True` is enough. `and`: both have to be `True`. There\'s also `not`, which '
                    'turns `True` into `False`, and `False` into `True`.',
         'tone': 'green'},

        {'kind': 'check',
         'question': 'The robot should keep driving only while BOTH sensors see floor. Which word '
                     'goes between the two questions?',
         'options': ['`or`', '`and`', '`not`', '`else`'],
         'answer': 1,
         'explanation': 'Both have to be True for the robot to go on. As soon as one sensor sees '
                        'tape, the answer is False.'},

        {'kind': 'code', 'title': 'Use both eyes  Step 1 · A yes-or-no function',
         'tag': 'Activity',
         'lead': 'You\'ll ask "is either sensor on tape?" many times, so give it a name. Paste this '
                 'into LINE SENSOR, under `get_right()`:',
         'lead_h': 1.15,
         'code': '''def is_either_on_line():
    # return True when AT LEAST ONE sensor is on tape
    pass''',
         'code_size': 23,
         'callout': 'A function can return `True` or `False` like any other value. Names of '
                    'yes-or-no functions start with `is_`.',
         'tone': 'teal',
         'notes': 'Common slip: get_left() or get_right() > THRESHOLD runs, but it\'s always True, '
                  'because any number that isn\'t 0 counts as True. Each side of the or needs its '
                  'own full comparison.'},

        {'kind': 'code', 'title': 'Step 2 · Test it by hand', 'tag': 'Activity',
         'lead': 'Add one more thing to the print line in `test_sensors()`, and slide the robot '
                 'over the tape:',
         'lead_h': 0.8,
         'code': '''print("Left:", get_left(), "  Right:", get_right(), "  On line:", is_either_on_line())''',
         'code_size': 22,
         'callout': 'When should it say `True`? Try the left sensor alone, the right one alone, '
                    'and both.',
         'tone': 'teal',
         'notes': 'It should say True in '
                  'all three places, and False on the floor. Test by hand before the robot drives.'},

        {'kind': 'steps', 'title': 'Step 3 · Bounce with it',
         'steps': [
             'Use `is_either_on_line()` in `test_bounce()`',
             'Let the robot meet the tape at different angles',
         ],
         'callout': '**You\'ve succeeded when** it bounces no matter which sensor gets there first.',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Check your code',
         'code': '''def is_either_on_line():
    return get_left() > THRESHOLD or get_right() > THRESHOLD

def test_bounce():
    while True:
        if is_either_on_line():
            drivetrain.stop()
            drivetrain.turn(180)
        else:
            drivetrain.set_effort(0.3, 0.3)''',
         'code_size': 22,
         'notes': 'Show this only after students have run theirs on the robot. An if that returns '
                  'True and an else that returns False also works. Show them that the comparison is '
                  'already the answer.'},

        {'kind': 'bullets', 'title': 'Challenge · Count the bounces', 'tag': 'Activity',
         'bullets': ['Count the bounces and print the number each time'],
         'notes': 'The solution is in the teacher copy, in the page\'s teacher mode.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Cars', 'Automatic brakes',
              'If something is too close, brake. Otherwise, let the driver drive.'),
             ('Safety', 'Smoke alarms', 'If there\'s smoke or the battery is low, make a noise.'),
             ('Doors', 'Automatic doors', 'If either sensor sees someone, open.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'How many parts of an `if`/`else` run on each pass?',
             'What\'s the difference between `and` and `or`?',
             'Why does your robot keep visiting the same two places?',
         ],
         'next': 'Lesson 2-4 makes every turn different',
         'notes': 'Answers: 1. Exactly one. 2. and needs both answers to be True. or needs at least '
                  'one. 3. It always turns 180 degrees, so it goes back the way it came.\n\n'
                  'Exit ticket: write a line that is True when the left sensor sees tape and the '
                  'right one doesn\'t. (get_left() > THRESHOLD and get_right() < THRESHOLD)'},
    ],
}
