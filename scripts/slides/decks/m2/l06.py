DECK = {
    'module': 2, 'lesson': 6,
    'doc': 'module-02-line-tracking/lesson-06-two-sensor-following',
    'title': 'Two-Sensor Line Following',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Work out the error from two sensors',
             'Predict which way the robot has drifted from the sign of the error',
             'Change what a function does without changing the program that calls it',
             'Compare two versions of a program on the robot',
         ],
         'notes': '50 to 60 minutes. The robot followed the edge with one sensor. Today it uses '
                  'both and follows the middle.'},

        {'kind': 'bullets', 'title': 'Two readings, one error', 'size': 32, 'tag': 'Talk about it',
         'bullets': [
             'Now the tape runs **between** the sensors',
             'When the robot is centered, each sensor sits on one edge of the tape',
             'The robot has two readings, left and right',
         ],
         'callout': 'How could it turn them into **one** number: 0 in the middle, and more than 0 on '
                    'one side?',
         'notes': 'Let pairs find a way of their own before the next slide.'},

        {'kind': 'bullets', 'title': 'One way to do it: subtract them', 'size': 32,
         'bullets': [
             'When both sensors see the same, it\'s 0',
             'There\'s no setpoint to choose',
         ],
         'callout': 'error = left - right',
         'tone': 'teal'},

        {'kind': 'figure', 'title': 'Which way should it steer?', 'tag': 'Decide first',
         'figure': './decks/m2/fig/s2-6-three-places.svg', 'still': True,
         'caption': 'Watch the error on each side. Which way should the robot steer?',
         'notes': 'On the lesson page this is an animation: drag the robot and watch the error. '
                  'Have them decide for each side before anyone presses Show the steering. Don\'t '
                  'mention the minus sign from Lesson 2-5: working out that the error now means '
                  'something different is the lesson.'},

        {'kind': 'figure', 'title': 'Steer toward the tape',
         'figure': '/img/lesson-m2-06/line-error-sim-two-still.svg', 'still': True,
         'caption': 'The sensor that sees tape is on the side the line is on',
         'notes': 'On the lesson page, press Show the steering. If the line is on the robot\'s '
                  'left, the robot itself has drifted right.'},

        {'kind': 'bullets', 'title': 'Two more places where the error is 0', 'size': 32, 'tag': 'Think about it',
         'bullets': [
             'In the middle of the line, the error is 0',
             'There are two more places where it\'s 0. Where are they?',
         ],
         'notes': 'If they\'re stuck, have them drag the robot in the animation far to one side.'},

        {'kind': 'bullets', 'title': 'When 0 is not the middle', 'size': 32,
         'bullets': [
             '**Both sensors on the floor:** the robot has lost the line',
             '**Both sensors on tape:** a second line crosses this one',
         ],
         'callout': 'You\'ll use the second one in Lesson 2-7',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'The left sensor reads 0.2 and the right reads 0.7. Where is the robot?',
         'options': ['It has drifted right of the line', 'It has drifted left of the line',
                     'It is centered', 'It is on a crossing line'],
         'answer': 1,
         'explanation': 'The right sensor sees tape, so the line is to the right of the robot. That '
                        'means the robot itself is too far left.'},

        {'kind': 'steps', 'title': 'Step 1 · Rewrite `get_error()`',
         'steps': [
             'Change the body of `get_error()` so that it uses both sensors',
             'Delete `SETPOINT`, because nothing needs it now',
             'Test it by hand with `test_sensors()`',
         ],
         'notes': 'get_error() is in the LINE SENSOR section.'},

        {'kind': 'table', 'title': 'Step 1 · What does your error say?', 'tag': 'Activity',
         'lead': 'Slide the robot across the tape and fill this in:',
         'headers': ['The tape is under', 'The error is', 'The robot should steer'],
         'row_h': 0.9, 'size': 24,
         'rows': [['the left sensor', '____', '____'], ['the right sensor', '____', '____']],
         'notes': 'Left sensor: more than 0, steer left. Right sensor: less than 0, steer right. '
                  'They need this table for Step 2.'},

        {'kind': 'code', 'title': 'Step 2 · Does the loop still work?', 'tag': 'Predict',
         'lead': 'You put this minus sign there for the **old** error. Look at your table, and '
                 'remember that a plus turn bends **left**.',
         'lead_h': 1.2,
         'code': 'drivetrain.arcade(BASE_EFFORT, -correction)',
         'code_size': 28,
         'callout': 'Should the minus sign stay or go? Decide with your partner.',
         'notes': 'Don\'t tell them. Half the class will leave it in, and their robots will steer '
                  'away from the line. Send them back to the table in Step 1.'},

        {'kind': 'steps', 'title': 'Step 2 · Test it on the robot',
         'steps': [
             'Put the robot down with the tape **between** the sensors, and run it',
             'Turn it around and run it in the other direction',
         ],
         'callout': '**You\'ve succeeded when** the robot follows the middle of the tape for a whole '
                    'lap, in both directions',
         'tone': 'green',
         'notes': 'One direction works and the other doesn\'t: the two sensors read differently on '
                  'the same tape. Check that the front of the robot sits level.'},

        {'kind': 'bullets', 'title': 'The minus sign goes', 'size': 32, 'tag': 'After you\'ve tested',
         'bullets': [
             'When the tape is under the left sensor, the error is more than 0',
             'The robot has to steer **left**',
             'A plus turn already bends left, so there\'s nothing to flip',
         ]},

        {'kind': 'code', 'title': 'Check your function and loop', 'tag': 'After you\'ve tested',
         'code': 'def get_error():\n'
                 '    return get_left() - get_right()\n'
                 '\n'
                 'def test_follow():\n'
                 '    while True:\n'
                 '        error = get_error()\n'
                 '        correction = error * KP\n'
                 '        drivetrain.arcade(BASE_EFFORT, correction)\n'
                 '        time.sleep(0.01)',
         'code_size': 24,
         'notes': 'Students who added the loop counter in Lesson 2-5 can keep it.'},

        {'kind': 'bullets', 'title': 'Step 3 · Tune it again', 'size': 32, 'tag': 'Activity',
         'bullets': [
             'The new error can be about **twice as big** as the old one',
             'What does that do to the steering?',
             'Find the best `KP` for two sensors',
         ],
         'callout': 'My KP for two sensors: ______',
         'tone': 'teal',
         'notes': 'A bigger error gives a bigger correction with the same KP, so most robots steer '
                  'harder and need a smaller KP.'},

        {'kind': 'table', 'title': 'Step 4 · Race the two versions', 'tag': 'Activity',
         'lead': 'For the one-sensor version, put back `SETPOINT`, the old `get_error()`, the minus '
                 'sign and your old `KP`.',
         'headers': ['BASE_EFFORT', 'One sensor', 'Two sensors'],
         'row_h': 0.75, 'size': 24,
         'rows': [['0.3', '____', '____'], ['0.4', '____', '____'], ['0.5', '____', '____']],
         'callout': 'Then put the two-sensor version back. The rest of the course uses it.',
         'tone': 'teal',
         'notes': 'What usually happens: one sensor gets lost first as the speed goes up. If it '
                  'drifts to the wrong side of the tape, it can\'t tell. With two sensors, the '
                  'readings always say which side the line is on, until both are off it.'},

        {'kind': 'check',
         'question': 'You rewrote `get_error()`. Why didn\'t the line `error = get_error()` in the '
                     'loop have to change?',
         'options': ['Python updates it for you',
                     'The loop only needs the answer, not how the function found it',
                     'The loop makes its own error', 'It did have to change'],
         'answer': 1,
         'explanation': 'The loop asks how far off the robot is. How that gets worked out is the '
                        'function\'s job, so you can change it in one place.'},

        {'kind': 'cards',
         'cards': [
             ('You', 'Two ears', 'You know where a sound comes from because it\'s a little louder '
                                 'in one ear.'),
             ('Solar', 'Following the sun', 'Two light sensors side by side tell a solar panel '
                                            'which way to turn.'),
             ('Robots', 'Bigger line followers', 'Racing robots use eight sensors or more, and the '
                                                 'same idea.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What\'s the error when the robot is centered? Why?',
             'The error is more than 0. Which way has the robot drifted?',
             'What did you change to go from one sensor to two, and what stayed the same?',
         ],
         'next': 'Lesson 2-7 teaches the robot to notice a crossing line',
         'notes': '1. 0, because both sensors see the same. 2. To the right. The left sensor found '
                  'the tape, so the line is on the left. 3. The body of get_error() and the minus '
                  'sign changed, and KP was tuned again. The rest of the loop stayed.\n'
                  'Exit ticket: both sensors read 0.8. What\'s the error, and what might be under '
                  'the robot? (0, and a crossing line.)'},
    ],
}
