DECK = {
    'module': 1, 'lesson': 5,
    'doc': 'module-01-driving/lesson-05-motors-and-effort',
    'title': 'Motors and Effort',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Predict how the robot moves from what each wheel is doing',
             'Drive each motor yourself with **Set effort**',
             'Explain the difference between **effort** and **speed**',
             'Say which blocks finish on their own, and what stops the motors after the others',
         ],
         'notes': '50 to 60 minutes. The XRP has no steering wheel. It has two motors, one for '
                  'each drive wheel, and every move it makes comes from those two. You need a '
                  'second floor surface for the activity: carpet, a mat or a towel.'},

        # ---- Two wheels, every move
        {'kind': 'figure', 'title': 'Predict: where will the robot go?',
         'figure': './decks/m1/fig/s1-5-cases-predict.png',
         'caption': 'You\'re looking down at the robot. The arrows show which way each side drives. '
                    'A longer arrow means faster.',
         'notes': 'Every student commits to an answer for all four cases before you go on. On the '
                  'lesson page each case is an animation: press Drive it.'},

        {'kind': 'figure', 'title': 'What each case does',
         'figure': './decks/m1/fig/s1-5-cases-drive.png',
         'caption': 'Steering by driving two wheels differently is called **differential drive**.',
         'notes': 'Case 1 drives straight. Case 2 curves right, toward its slower wheel. Case 3 '
                  'swings around the stopped left wheel. Case 4 spins on the spot. On the lesson '
                  'page these are animations: press Drive it on each one.'},

        {'kind': 'check',
         'question': 'You want the robot to curve to the left. What should the wheels do?',
         'options': ['Both go the same speed',
                     'The left wheel goes faster than the right',
                     'The right wheel goes faster than the left',
                     'Both go backward'],
         'answer': 2,
         'explanation': 'The robot curves toward its slower wheel. Case 2 curved right because the '
                        'right wheel was slower.'},

        # ---- Set effort
        {'kind': 'figure', 'title': 'Driving each wheel: Set effort',
         'figure': [{'name': 'set_effort'}],
         'caption': 'One number for the **left** wheel and one for the **right**. **Effort** is how '
                    'hard the motor pushes.',
         'notes': 'Until now, Straight and Turn ran both motors for them. This block lets them '
                  'set each motor themselves.'},

        {'kind': 'figure', 'title': 'Effort goes from -1 to 1',
         'figure': '/img/lesson-06/effort-scale.svg',
         'caption': 'A minus sign means backward. A bigger number means the motor pushes harder.',
         'notes': 'Ask: what would -0.5 on both wheels do? (Drive backward.)'},

        {'kind': 'table', 'title': 'Can you find all six moves?',
         'tag': 'Try it',
         'lead': 'On the lesson page, move the two sliders. Write down a pair of efforts for each '
                 'move.',
         'headers': ['Move', 'Left effort', 'Right effort'],
         'widths': [2, 1, 1],
         'rows': [['Straight', '', ''], ['Backward', '', ''], ['Curve left', '', ''],
                  ['Curve right', '', ''], ['Swing around one wheel', '', ''],
                  ['Spin in place', '', '']],
         'notes': 'Give them two or three minutes before anyone explains anything. The animation '
                  'on the lesson page checks off each move as they make it. Swing around one '
                  'wheel is the one students miss: one slider has to be exactly 0.'},

        {'kind': 'figure', 'title': 'One way to make each move',
         'tag': 'Check',
         'figure': './decks/m1/fig/s1-5-six-moves.svg',
         'notes': 'Other numbers work too. Ask who found two different ways to swing around one '
                  'wheel. There are four: either wheel at 0, and the other forward or backward. '
                  'The robot in the animation is a model. Real motors never match perfectly, so '
                  'equal efforts drift a little on the floor.'},

        {'kind': 'check',
         'question': 'Set effort is left 0.4 and right -0.4. What does the robot do?',
         'options': ['Drives slowly forward', 'Drives backward', 'Curves gently to the right',
                     'Spins in place to the right'],
         'answer': 3,
         'explanation': 'The left wheel pushes forward and the right wheel pushes backward just as '
                        'hard, so the robot turns on the spot toward its right.'},

        # ---- Effort is not speed
        {'kind': 'figure', 'title': 'Predict: which gauge will move?',
         'figure': '/img/lesson-06/effort-vs-speed-on-a-hill.svg',
         'still': True, 'frame': 0.0,
         'caption': 'The robot drives over the hill twice. First it holds its **effort**, then it '
                    'holds its **speed**. Which gauge will move each time?',
         'notes': 'On the lesson page this is an animation with two buttons: Effort control and '
                  'Speed control. Take predictions before you press either one.'},

        {'kind': 'frames', 'title': 'Effort is not speed',
         'figure': '/img/lesson-06/effort-vs-speed-on-a-hill.svg',
         'frames': [(0.42, 'Effort held: the **speed** changes'),
                    (0.8, 'Speed held: the **effort** changes')],
         'callout': 'Effort is how hard the motor pushes. Speed is what comes out of it.',
         'notes': 'Dots are dropped at equal time steps: close together means slow, far apart '
                  'means fast. Set effort holds the push steady and lets the speed change. On the '
                  'lesson page, press each button to see the whole run.'},

        # ---- Which blocks finish?
        {'kind': 'cards', 'title': 'Which blocks finish?',
         'cards': [
             ('Finish', 'Straight and Turn', 'They do a job, stop the motors, and then let the '
                                             'next block run.'),
             ('Doesn\'t finish', 'Set effort', 'It only starts the motors. The program goes '
                                               'straight on to the next block with the motors '
                                               'still running.'),
         ],
         'height': 3.4,
         'notes': 'This is the idea to hold on to today: Set effort starts the motors, and '
                  'something else has to stop them.'},

        {'kind': 'bullets', 'title': 'What stops the motors after Set effort?',
         'bullets': [
             'A **Stop motors** block runs',
             'Another block sets a new effort',
             'The program ends',
         ],
         'split': 0.5,
         'figure': [
             {'name': 'wait_for_button_press'},
             {'name': 'set_effort'},
             {'name': 'sleep', 'note': 'motors keep running'},
         ],
         'callout': 'Here, the motors run while the program sleeps. Then the program ends.',
         'tone': 'teal',
         'notes': 'Any one of the three stops them. Nobody needs Stop motors as the last block, '
                  'because the motors stop when the program ends.'},

        {'kind': 'check',
         'question': 'A program has two blocks: Wait for button press, then Set effort 0.5, 0.5. '
                     'What happens when you press the button?',
         'options': ['The robot drives forward until it hits something',
                     'The robot barely moves', 'The robot drives 50 cm',
                     'The robot drives for half a second'],
         'answer': 1,
         'explanation': 'Set effort starts the motors and the program moves on. There are no more '
                        'blocks, so the program ends, and that stops the motors.'},

        # ---- Activity
        {'kind': 'bullets', 'title': 'Activity · Which one stops in the same place?',
         'lead': 'You need the robot to drive 50 cm and stop. Build both programs:',
         'bullets': [
             '**Timed:** Wait for button press, Set effort `0.5` on both sides, then Sleep',
             ['Change the seconds until it drives about 50 cm'],
             '**Straight:** Wait for button press, then one Straight block, 50 cm',
         ],
         'callout': 'Mark a start line, so you can measure every run from the same place',
         'tone': 'teal',
         'notes': 'Step 1 on the page. Sleep is only a stand-in. The robot has nothing to sense '
                  'with yet, so time is all it has. This test is the reason Module 2 stops the '
                  'robot with a sensor.'},

        {'kind': 'table', 'title': 'Now move to another floor',
         'tag': 'Activity',
         'lead': '**Predict:** will it still drive 50 cm on carpet, a mat or a different floor? '
                 'Then run each program three times on both floors.',
         'headers': ['Program', 'First floor (cm)', 'Second floor (cm)'],
         'widths': [1, 1.6, 1.6],
         'row_h': 0.85,
         'size': 24,
         'rows': [['Timed', '____   ____   ____', '____   ____   ____'],
                  ['Straight', '____   ____   ____', '____   ____   ____']],
         'callout': 'Which program is closer to 50 cm on both floors? What do you think it knows '
                    'that the other one doesn\'t?',
         'tone': 'orange',
         'notes': 'No second floor? Put a towel down, or run once with fresh batteries and once '
                  'with tired ones. The timed program misses by a different amount each time. '
                  'Straight stays close. They\'ve succeeded when they have all twelve numbers and '
                  'can say which program they\'d trust to stop at the edge of a table.'},

        {'kind': 'check',
         'question': 'You drive with Set effort at 0.5 on a smooth floor, then on thick carpet. '
                     'What changes?',
         'options': ['Nothing: 0.5 is 0.5', 'The robot is slower on the carpet',
                     'The robot raises its effort on the carpet',
                     'The robot is faster on the carpet'],
         'answer': 1,
         'explanation': 'The motors push just as hard on both, but the carpet pushes back more, so '
                        'the robot moves more slowly.'},

        # ---- How Straight knows when it's done
        {'kind': 'figure', 'title': 'How Straight knows when it\'s done',
         'figure': '/img/lesson-06/encoder-sim-still.svg',
         'caption': 'Each motor has an **encoder**, a sensor that counts as the wheel turns.',
         'notes': 'On the lesson page this is an animation: press Spin the wheel or Turn once and '
                  'watch the count. The drawing has only 12 slots so they can see them. The real '
                  'XRP encoder uses a magnet instead of light and counts 585 pulses per wheel '
                  'turn.'},

        {'kind': 'figure', 'title': 'Predict: how far does one turn roll the robot?',
         'figure': './decks/m1/fig/s1-5-roll-start.svg',
         'caption': 'The paint goes all the way around the tire. Where will the wheel be after one '
                    'turn?',
         'notes': 'Have students point to the spot. On the lesson page this is an animation: press '
                  'Roll 1 turn.'},

        {'kind': 'figure', 'title': 'One turn: the distance around the tire',
         'figure': './decks/m1/fig/s1-5-roll-one-turn.svg',
         'caption': 'On an XRP, one turn is about 19 cm. So Straight can turn a distance into a '
                    'count.',
         'notes': 'The wheel lays its whole tire flat on the floor in one turn. The distance '
                  'around it is its circumference.'},

        {'kind': 'figure', 'title': 'Predict: where will it stop?',
         'figure': './decks/m1/fig/s1-5-straight-start.svg',
         'caption': 'Straight, 30 cm, run three times: effort 0.3, then 0.5, then 0.8. Does a harder '
                    'push change where it stops?',
         'notes': 'On the lesson page this is an animation: pick 30 cm and an effort, then press '
                  'Run. One box fills for each pulse.'},

        {'kind': 'figure', 'title': 'All three stop at the flag',
         'figure': './decks/m1/fig/s1-5-straight-three-efforts.svg',
         'caption': 'One dot for each run. Straight stops when the count is reached, at any effort.',
         'notes': 'A higher effort only gets there sooner. On the lesson page each run leaves a dot '
                  'where it stopped. Watch the time too.'},

        {'kind': 'check',
         'question': 'A robot has wheels that roll 20 cm for every turn. How does Straight know '
                     'when it has gone 50 cm?',
         'options': ['It waits a set number of seconds',
                     'It counts until each wheel has turned two and a half times',
                     'It measures the floor with the rangefinder',
                     'It counts one turn for each centimeter'],
         'answer': 1,
         'explanation': '50 ÷ 20 = 2.5 turns. The encoder counts them, so it doesn\'t matter how '
                        'long they take.'},

        {'kind': 'check',
         'question': 'The wheels slip on a dusty floor. What happens to a Straight block?',
         'options': ['The robot stops short, because the wheels turned without moving it as far',
                     'The robot drives too far', 'Nothing: the encoder sees the slip',
                     'Straight never finishes'],
         'answer': 0,
         'explanation': 'An encoder counts wheel turns, not distance on the floor. A slipping '
                        'wheel still counts.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Mobility', 'Power wheelchairs', 'Two driven wheels, each with its own motor. They '
                                               'turn in a doorway by spinning in place.'),
             ('Construction', 'Skid-steer loaders', 'The wheels never swivel. The driver turns by '
                                                    'running the left and right sides '
                                                    'differently.'),
             ('Space', 'Mars rovers', 'Perseverance counts wheel turns to estimate how far it has '
                                      'driven, and checks with its cameras in case the wheels '
                                      'slipped.'),
         ],
         'height': 4.2,
         'notes': 'Ask which of today\'s ideas each one uses: two wheels, or counting turns.'},

        {'kind': 'wrapup',
         'questions': [
             'How does a robot with no steering wheel turn?',
             'What is the difference between effort and speed?',
             'What happens to the motors when a `Straight` block finishes? What about `Set '
             'effort`?',
         ],
         'next': 'Lesson 1-6, Curves and Circles',
         'notes': 'Answers: 1. It runs its two wheels differently and curves toward the slower '
                  'one. 2. Effort is how hard the motor pushes. Speed is how fast the robot goes '
                  'as a result, and it depends on the floor, slope, battery and load. 3. Straight '
                  'stops the motors when its count is reached. Set effort leaves them running '
                  'until something stops them. Exit ticket: write two efforts that spin the robot '
                  'in place to the left. (Left minus, right plus, same size: -0.5 and 0.5.)'},
    ],
}
