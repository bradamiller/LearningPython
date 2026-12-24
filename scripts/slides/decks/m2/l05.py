DECK = {
    'module': 2, 'lesson': 5,
    'doc': 'module-02-line-tracking/lesson-05-proportional-control',
    'title': 'Proportional Control',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Work out how far the robot is from where it should be, and on which side',
             'Turn that into steering',
             'Write the loop that follows the line',
             'Tune one number until the robot drives smoothly',
         ],
         'notes': '75 to 90 minutes, longer than one period. A good place to stop is after Step 2 '
                  'of the activity, when the robot first follows the line. The big step: students '
                  'go from "do this, then that" to "look, adjust, look, adjust".'},

        {'kind': 'bullets', 'title': 'Small turns and big turns', 'size': 32, 'tag': 'Talk about it',
         'lead': 'Think about riding a bike along a painted line.',
         'bullets': [
             'If you drift a little, what do your hands do?',
             'If you drift a lot?',
             'What would happen if you always turned the handlebars all the way?',
         ],
         'notes': 'Stay with the bike for as long as they need it. Listen for: a small drift gets '
                  'a small turn, a big drift gets a big one, and always turning all the way makes '
                  'you swerve.'},

        {'kind': 'bullets', 'title': 'What the robot has to answer', 'size': 32,
         'lead': 'A small mistake gets a small turn. A big mistake gets a big one.\n'
                 'Many times every second, the robot needs to know:',
         'lead_h': 1.6,
         'bullets': [
             'How far off am I, and on which side?',
             'How hard should I steer, and which way?',
         ],
         'notes': 'These two questions are the two halves of the lesson.'},

        {'kind': 'figure', 'title': 'How far off am I?', 'tag': 'Decide first',
         'figure': './decks/m2/fig/s2-5-three-places.svg', 'still': True,
         'caption': 'The left sensor (purple) rides the **edge** of the tape. In each place: what '
                    'does it read, and which way should the robot steer?',
         'notes': 'On the lesson page this is an animation: drag the robot across the tape and '
                  'watch the reading. Have them decide on the steering before anyone presses Show '
                  'the steering. The robot rides the edge, not the middle of the tape: a sensor in '
                  'the middle can\'t tell left from right.'},

        {'kind': 'figure', 'title': 'What it reads, and which way to steer',
         'figure': './decks/m2/fig/s2-5-three-places-steer.svg', 'still': True,
         'caption': 'Small on the white side, about 0.5 on the edge, big on the tape',
         'notes': 'On the lesson page, press Show the steering and drag the robot from side to '
                  'side. The arrow bends more when the sensor is farther from the edge.'},

        {'kind': 'bullets', 'title': 'Setpoint and error', 'size': 32,
         'bullets': [
             'The reading we **want** is the **setpoint**. At the edge it\'s about 0.5',
             'How far the robot is from it is the **error**',
         ],
         'callout': 'error = setpoint - reading',
         'tone': 'teal',
         'notes': 'Students use their own reading at the edge of the tape, not 0.5 exactly.'},

        {'kind': 'table', 'title': 'What does the error tell you?', 'tag': 'Try it',
         'lead': 'The setpoint is 0.5. Work out the three errors.',
         'headers': ['The robot is', 'Reading', 'Error', 'Steer'],
         'widths': [3, 2, 2, 2], 'row_h': 0.8, 'size': 24,
         'rows': [
             ['on the white side', '0.2', '____', 'right'],
             ['on the edge', '0.5', '____', 'straight'],
             ['on the tape', '0.8', '____', 'left'],
         ],
         'callout': 'What does the sign of the error say? What does its size say?',
         'notes': 'Give them a minute with a partner before the next slide.'},

        {'kind': 'figure', 'title': 'The sign and the size of the error',
         'figure': '/img/lesson-m2-05/line-error-sim-still.svg', 'still': True,
         'caption': 'The **sign** says which side. The **size** says how far.',
         'notes': 'More than 0: on the white side, steer right. 0: on the edge, drive straight. '
                  'Less than 0: on the tape, steer left.'},

        {'kind': 'check',
         'question': 'The setpoint is 0.5 and the left sensor reads 0.65. What is the error, and '
                     'where is the sensor?',
         'options': ['0.15, on the white side', '-0.15, over the tape',
                     '-0.15, on the white side', '1.15, over the tape'],
         'answer': 1,
         'explanation': '0.5 - 0.65 = -0.15. The reading is bigger than the setpoint, so the sensor '
                        'is too far onto the tape.'},

        {'kind': 'code', 'title': 'How hard should I steer?',
         'lead': 'In Lesson 1-6 the Arcade block took two numbers: Straight and Turn. It\'s the '
                 'same in Python:',
         'code': 'drivetrain.arcade(0.3, 0.15)     # straight, turn',
         'code_size': 26,
         'callout': 'A plus turn bends **left**. A minus turn bends **right**.',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'The gain: `KP`', 'size': 32,
         'bullets': [
             'The error is a good start for the turn, but it might be too strong or too weak',
             'So the program multiplies it by a number that **you** choose: the **gain**',
         ],
         'callout': 'correction = error x KP',
         'tone': 'teal',
         'notes': 'Why KP? Engineers write it K with a small p, for proportional. It\'s a setting, '
                  'so it\'s in capitals like THRESHOLD.'},

        {'kind': 'bullets', 'title': 'Which way will it turn?', 'size': 32, 'tag': 'Think about it',
         'bullets': [
             'The robot is on the white side, so the error is more than 0',
             'It has to steer **right**',
             'What happens if you give `correction` straight to `arcade()`?',
             'How could you fix that?',
         ],
         'notes': 'If they\'re stuck, go back to the rule: a plus turn bends left. Decide before '
                  'the next slide.'},

        {'kind': 'bullets', 'title': 'Put a minus sign in front', 'size': 32,
         'bullets': [
             'A plus number bends the robot **left**, which is the wrong way here',
             'With a minus sign in front of the correction, every turn goes the other way',
         ],
         'callout': 'There is no `if`: the sign of the error does the deciding',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'The error is 0.2 and KP is 0.5. Then you change KP to 1.0. What happens to '
                     'the steering?',
         'options': ['It turns twice as hard', 'It turns half as hard', 'It turns the other way',
                     'Nothing, because the error is the same'],
         'answer': 0,
         'explanation': 'The correction goes from 0.1 to 0.2. The same mistake gets a stronger '
                        'turn.'},

        {'kind': 'code', 'title': 'Add to the LINE SENSOR section', 'tag': 'Activity',
         'lead': 'The setting goes under `THRESHOLD`. The function goes under '
                 '`is_either_on_line()`.',
         'code': 'SETPOINT = 0.5           # YOUR reading at the edge of the tape\n'
                 '\n'
                 'def get_error():\n'
                 '    # return how far the left sensor is from SETPOINT\n'
                 '    pass',
         'code_size': 22},

        {'kind': 'code', 'title': 'Start a new section above `RUN`', 'tag': 'Activity',
         'code': '# ===== LINE TRACKING =====\n'
                 '# Drives the robot along the line using the LINE SENSOR\n'
                 '# functions above. Starts with the proportional follower: read\n'
                 '# the error, scale it by KP, steer with arcade(). Grows over\n'
                 '# the module into following to a cross, parking on it, and\n'
                 '# turning to the next line.\n'
                 'BASE_EFFORT = 0.3        # forward speed while following\n'
                 'KP = 0.5                 # gain -- you will tune this\n'
                 '\n'
                 'def test_follow():\n'
                 '    # loop until someone stops the robot:\n'
                 '    #     find the error\n'
                 '    #     work out the correction\n'
                 '    #     steer\n'
                 '    #     time.sleep(0.01)\n'
                 '    pass',
         'code_size': 17,
         'notes': 'Students copy this from the lesson page. The sleep keeps the loop from running '
                  'faster than it needs to.'},

        {'kind': 'steps', 'title': 'Step 1 · Test the error by hand',
         'steps': [
             'Write `get_error()`',
             'Add it to the print line in `test_sensors()`',
             'Slide the robot across the edge of the tape',
         ],
         'callout': 'More than 0 on the white side, close to 0 on the edge, less than 0 on the '
                    'tape. If it isn\'t, fix it now.',
         'notes': 'The robot can\'t steer with a wrong error, so don\'t let anyone skip this.'},

        {'kind': 'steps', 'title': 'Step 2 · Write the loop',
         'steps': [
             'Turn the comments in `test_follow()` into Python',
             'Put the left sensor on the **left** edge of the tape, with the tape to its right',
             'Run it. **You\'ve succeeded when** the robot follows the edge for a whole lap',
         ],
         'callout': 'Drives off right away? Look at the minus sign. Spins? Look at the order of the '
                    'two values in `arcade()`.',
         'notes': 'The side matters: the robot follows the edge that has white on its left and '
                  'tape on its right. On the other edge every turn goes the wrong way.'},

        {'kind': 'code', 'title': 'Check your function and loop', 'tag': 'After you\'ve run yours',
         'code': 'def get_error():\n'
                 '    return SETPOINT - get_left()\n'
                 '\n'
                 'def test_follow():\n'
                 '    while True:\n'
                 '        error = get_error()\n'
                 '        correction = error * KP\n'
                 '        drivetrain.arcade(BASE_EFFORT, -correction)\n'
                 '        time.sleep(0.01)',
         'code_size': 24,
         'notes': 'Show this only once their own robots follow the line. A good place to stop for '
                  'the day.'},

        {'kind': 'table', 'title': 'Step 3 · Tune KP', 'tag': 'Activity',
         'lead': 'Run your robot with each value. **Predict** before you press the button.',
         'headers': ['KP', 'What does it do on the curve?'],
         'widths': [1.5, 7], 'row_h': 0.8, 'size': 24,
         'rows': [['0.2', '____'], ['0.5', '____'], ['1.0', '____']],
         'callout': 'Then find the best value for your robot. My KP: ______',
         'tone': 'teal',
         'notes': 'There\'s no single right KP. Collect the class\'s values on the board: they\'ll '
                  'differ, and that\'s the point. Keep BASE_EFFORT at 0.3 or lower until tracking '
                  'is steady.'},

        {'kind': 'figure', 'title': 'Too low, about right, too high',
         'figure': '/img/lesson-m2-05/kp-sim-still.svg', 'still': True,
         'caption': '**Too low:** the curve gets away from it. **Too high:** it steers too hard, '
                    'goes too far, and weaves.',
         'notes': 'Show it after their own tables are filled in. On the lesson page this is an '
                  'animation: open "Compare with the animation", pick a KP and press Run, then '
                  'change the speed. The best value depends on your floor, your tape and your '
                  'speed.'},

        {'kind': 'check',
         'question': 'Your robot follows well at BASE_EFFORT 0.3. At 0.5 it drifts off on the '
                     'curve. What would you try first?',
         'options': ['Raise KP a little', 'Lower KP a little', 'Set KP to 0', 'Change THRESHOLD'],
         'answer': 0,
         'explanation': 'It isn\'t steering hard enough for the speed. More gain gives a stronger '
                        'turn for the same error.'},

        {'kind': 'code', 'title': 'Print only some of the passes', 'tag': 'Predict',
         'lead': 'The loop runs about a hundred times a second. Nobody can read that. `%` gives the '
                 '**remainder**: what\'s left over after dividing.',
         'lead_h': 1.1,
         'code': 'for count in range(11):\n'
                 '    if count % 3 == 0:\n'
                 '        print(count)',
         'code_size': 28,
         'callout': 'Which numbers will this print?',
         'notes': 'On the lesson page this is an animation: run it with % 3, then with % 2 and '
                  '% 5.'},

        {'kind': 'bullets', 'title': 'How `%` works',
         'bullets': [
             '`7 % 3` is 1: 3 goes into 7 twice, with 1 left over',
             'When nothing is left over, the remainder is 0',
             'That happens on every third number',
         ],
         'split': 0.68,
         'code': '0\n3\n6\n9',
         'code_size': 32,
         'notes': 'The box shows what the program prints. Ask what % 5 would print: 0, 5, 10.'},

        {'kind': 'steps', 'title': 'Step 4 · Watch your robot\'s numbers',
         'steps': [
             'A `while True` loop doesn\'t count for you, so make your own counter',
             'Print the error and the correction on every 50th pass',
             'What do the numbers do when the robot weaves?',
         ],
         'notes': 'The counter is a line they know from Lesson 1-9: loop_count = loop_count + 1. '
                  'It needs to start at 0 before the loop.'},

        {'kind': 'code', 'title': 'Check your loop', 'tag': 'After you\'ve run yours',
         'code': 'def test_follow():\n'
                 '    loop_count = 0\n'
                 '    while True:\n'
                 '        error = get_error()\n'
                 '        correction = error * KP\n'
                 '        drivetrain.arcade(BASE_EFFORT, -correction)\n'
                 '\n'
                 '        loop_count = loop_count + 1\n'
                 '        if loop_count % 50 == 0:\n'
                 '            print(f"error={error:.2f} correction={correction:.2f}")\n'
                 '\n'
                 '        time.sleep(0.01)',
         'code_size': 17,
         'callout': '`:.2f` rounds to two decimal places. When the robot weaves, the sign keeps '
                    'changing.',
         'tone': 'teal'},

        {'kind': 'check',
         # the spaces make the question long enough for the smaller text the code needs
         'question': ('What does this print?\n`for i in range(12):`\n`    if i % 5 == 0:`\n'
                      '`        print(i)`').ljust(215),
         'options': ['5, 10', '0, 5, 10', '1, 2, 3, 4', '0, 5, 10, 15'],
         'answer': 1,
         'explanation': '0 % 5 is 0, so 0 is in the list. range(12) stops before 12, so 15 is never '
                        'reached.'},

        {'kind': 'cards',
         'cards': [
             ('Cars', 'Cruise control', 'The farther the car is below its set speed, the harder it '
                                        'presses the gas.'),
             ('Flying', 'Drones', 'A drone tilts back in proportion to how far the wind has pushed '
                                  'it.'),
             ('Cars', 'Lane keeping', 'The car steers gently when it drifts a little, and harder '
                                      'when it drifts a lot.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What does the sign of the error tell the robot? What does its size tell it?',
             'Your robot weaves from side to side. Is `KP` too high or too low?',
             'Why does this program need no `if`?',
         ],
         'next': 'Lesson 2-6 uses both sensors',
         'notes': '1. The sign says which side it\'s on. The size says how far off it is. 2. Too '
                  'high. 3. The sign of the error turns the robot the right way by itself.\n'
                  'Exit ticket: the setpoint is 0.5, the reading is 0.2, and KP is 0.5. What are '
                  'the error and the correction, and which way does the robot steer? (0.3, 0.15, '
                  'right.)'},
    ],
}
