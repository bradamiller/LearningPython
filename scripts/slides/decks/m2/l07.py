DECK = {
    'module': 2, 'lesson': 7,
    'doc': 'module-02-line-tracking/lesson-07-detecting-intersections',
    'title': 'Detecting Intersections',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write a function that tells a crossing from an ordinary line',
             'Test a new function by hand, and then on a moving robot',
             'Follow the line until the robot reaches a cross',
             'Stop the robot in the right place to turn',
         ],
         'notes': '75 to 90 minutes, longer than one period. A good place to stop is after the '
                  'first activity (Notice the cross).'},

        {'kind': 'bullets', 'title': 'Put a cross on your circle', 'size': 32,
         'bullets': [
             'Put a short, straight strip of tape **across** your circle\'s line, at one spot',
             'Make it about 10 cm (4 inches) long',
         ],
         'callout': 'That\'s the **cross**. It stays there for the rest of the module.',
         'tone': 'teal',
         'notes': 'The length matters in Lesson 2-8: long enough for both sensors, short enough '
                  'that the robot can spin without touching it.'},

        {'kind': 'table', 'title': 'What does a cross look like to the robot?', 'tag': 'Predict',
         'lead': 'What will each sensor see: tape or floor? What will `is_either_on_line()` say?',
         'headers': ['The robot is', 'Left', 'Right', 'Says'],
         'widths': [5, 2, 2, 2], 'row_h': 0.85, 'size': 24,
         'rows': [
             ['a little to one side of the line', '____', '____', '____'],
             ['off the line', '____', '____', '____'],
             ['on the cross', '____', '____', '____'],
         ],
         'notes': 'One side: one sensor on tape, True. Off the line: floor and floor, False. On the '
                  'cross: tape and tape, True. Don\'t show the answers yet: they check the table '
                  'after they\'ve tested by hand.'},

        {'kind': 'bullets', 'title': 'The question to ask', 'tag': 'Think about it', 'size': 32,
         'bullets': [
             'Look at your **Says** column. Can `is_either_on_line()` tell the cross from the line?',
             'What question **would** be `True` on the cross and nowhere else?',
         ],
         'notes': 'No: it says True for both. Let them say the new question in English. They write it in Python next.'},

        {'kind': 'code', 'title': 'Step 1 · Write the question', 'tag': 'Activity',
         'lead': 'Paste this into the LINE SENSOR section, under `is_either_on_line()`, and write '
                 'the body:',
         'code': 'def is_at_cross():\n'
                 '    # return True only when the robot is on a cross\n'
                 '    pass',
         'code_size': 26},

        {'kind': 'steps', 'title': 'Step 2 · Test it by hand',
         'steps': [
             'Add `is_at_cross()` to the print line in `test_sensors()`',
             'Slide the robot along the circle, off the line, and over the cross',
         ],
         'callout': '**You\'ve succeeded when** it says `True` on the cross and `False` everywhere '
                    'else on your circle',
         'tone': 'green',
         'notes': 'True on the plain circle: the threshold is too low, or the strip is crooked. '
                  'When the robot is centered, each sensor reads close to 0.5. Never True: the '
                  'strip is too short, or the robot isn\'t square to it.'},

        {'kind': 'figure', 'title': 'Check your table', 'tag': 'After you\'ve tested',
         'figure': '/img/lesson-m2-07/four-positions.svg', 'still': True,
         'caption': 'Only the cross puts **both** sensors on tape'},

        {'kind': 'code', 'title': 'Check your function', 'tag': 'After you\'ve tested',
         'code': 'def is_at_cross():\n'
                 '    return get_left() > THRESHOLD and get_right() > THRESHOLD',
         'code_size': 24},

        {'kind': 'code', 'title': 'Step 3 · Test it on a moving robot', 'tag': 'Activity',
         'lead': 'A moving robot is only over the tape for a moment. Will it notice? Paste this in '
                 'above `RUN` and write it. You did something very close to it in Lesson 2-2.',
         'lead_h': 1.1,
         'code': 'def test_cross_moving():\n'
                 '    # robot 20-30 cm from a straight line, facing it\n'
                 '    # drive forward until the robot is on a cross\n'
                 '    # stop, and print a message\n'
                 '    pass',
         'code_size': 22,
         'callout': '**You\'ve succeeded when** it stops with both sensors on the tape, from three '
                    'different distances. If it drives across, slow it down.',
         'tone': 'green',
         'notes': 'If slowing down helps, the robot was rolling past the '
                  'tape between two checks. Some students write two comparisons in the while line '
                  'instead of calling is_at_cross(). That works. Ask which version they\'d rather '
                  'read next week. The code is in the page\'s teacher mode.'},

        {'kind': 'check',
         'question': 'Why test `is_at_cross()` with a straight drive before you use it in the line '
                     'follower?',
         'options': ['The follower is too fast for testing',
                     'If something goes wrong, there is only one new thing that can be the reason',
                     'It only works on straight lines', 'It uses less battery'],
         'answer': 1,
         'explanation': 'With the follower in the program too, you\'d have to work out which half is '
                        'broken.'},

        {'kind': 'code', 'title': 'Follow until there\'s a cross', 'tag': 'Think about it',
         'lead': 'This runs forever. You have everything you need to give it an end.',
         'code': 'def test_follow():\n'
                 '    while True:\n'
                 '        error = get_error()\n'
                 '        correction = error * KP\n'
                 '        drivetrain.arcade(BASE_EFFORT, correction)\n'
                 '        time.sleep(0.01)',
         'code_size': 24,
         'callout': 'Which line has to change? Which lines can stay the same?',
         'notes': 'Only the while line has to change.'},

        {'kind': 'bullets', 'title': '`not` turns True into False', 'tag': 'Try it', 'size': 32,
         'bullets': [
             '`not` turns `True` into `False`, and `False` into `True`',
             'Write the new `while` line on paper',
         ],
         'notes': 'Give them a minute before the next slide.'},

        {'kind': 'code', 'title': 'Check your while line',
         'code': 'while not is_at_cross():',
         'code_size': 32,
         'callout': 'Read that line out loud. When does the loop stop?',
         'notes': '"While not at a cross." It stops as soon as is_at_cross() says True.'},

        {'kind': 'code', 'title': 'Add to the LINE TRACKING section', 'tag': 'Activity',
         'lead': 'Paste this in at the end of the section:',
         'lead_h': 0.65,
         'code': '# --- Follow to a cross ---\n'
                 '# track_to_intersection() is the follower from test_follow()\n'
                 '# with a reason to stop. It ends with the robot\'s center on\n'
                 '# the cross, ready to turn.\n'
                 '\n'
                 'def track_to_intersection():\n'
                 '    # follow the line until there is a cross\n'
                 '    # stop\n'
                 '    pass\n'
                 '\n'
                 'def test_track():\n'
                 '    # start on the circle, facing along it\n'
                 '    track_to_intersection()\n'
                 '    print("Done!")',
         'code_size': 18},

        {'kind': 'steps', 'title': 'Step 1 · Follow and stop',
         'steps': [
             'Write `track_to_intersection()`. Start with the loop from `test_follow()`',
             'Run `test_track()`',
         ],
         'callout': '**You\'ve succeeded when** the robot follows the circle and stops with its '
                    'sensors on the cross',
         'tone': 'green',
         'notes': 'It weaves: use the same KP they tuned in Lesson 2-6. More support: give them the '
                  'while line. Leave the robot where it stops; Step 2 needs it there.'},

        {'kind': 'bullets', 'title': 'Step 2 · Is that the right place to turn?', 'tag': 'Predict',
         'bullets': [
             'Leave the robot where it stopped. Lay a ruler along the cross strip',
             'Will the sensors be over the ruler after a quarter turn to the right?',
             'Try it by hand: keep the hole between the wheels over the same spot while you turn',
         ],
         'split': 0.55,
         'figure': './decks/m2/fig/s2-7-stopped.svg',
         'notes': 'In Module 3 the robot will turn here onto a longer line; the ruler stands in for '
                  'it. Don\'t skip the ruler: students remember the 8.75 cm when they\'ve seen why '
                  'it\'s needed. On the circle alone nothing looks wrong without it.'},

        {'kind': 'figure', 'title': 'The robot\'s center has to be on the cross',
         'tag': 'After you\'ve turned it',
         'figure': '/img/lesson-m2-09/park-turn-left-then-right.svg',
         'caption': 'The sensors are 8.75 cm in front of the point that the robot turns around',
         'notes': 'The picture plays as a loop: first the robot on the left, then the one on the '
                  'right. The left one turned as soon as its sensors saw the cross. Ask what the '
                  'right one did first. Measure the 8.75 cm if your robots are put together '
                  'differently.'},

        {'kind': 'steps', 'title': 'Step 3 · Stop in the right place',
         'steps': [
             'Add **one line** to the end of `track_to_intersection()` that puts the robot\'s '
             'center on the cross',
             'Run `test_track()` again',
             'Turn the robot by hand once more',
         ],
         'callout': '**You\'ve succeeded when** the hole between the wheels stops over the cross, '
                    'and a quarter turn puts the sensors over the ruler',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Check your function', 'tag': 'After you\'ve run yours',
         'code': 'def track_to_intersection():\n'
                 '    while not is_at_cross():\n'
                 '        correction = get_error() * KP\n'
                 '        drivetrain.arcade(BASE_EFFORT, correction)\n'
                 '    drivetrain.stop()\n'
                 '    drivetrain.straight(8.75)',
         'code_size': 24,
         'notes': 'From here to Module 6, "track to the intersection" means the robot is there, '
                  'center on the cross, ready to turn.'},

        {'kind': 'code', 'title': 'Who looks, and who steers?', 'tag': 'After Step 3',
         'code': 'while not is_at_cross():\n'
                 '    correction = get_error() * KP\n'
                 '    drivetrain.arcade(BASE_EFFORT, correction)\n'
                 'drivetrain.stop()\n'
                 'drivetrain.straight(8.75)',
         'code_size': 26,
         'callout': 'Which line looks for the cross? Which lines steer?',
         'notes': 'On the lesson page this is an animation: open "Watch it one line at a time", pick '
                  'which side of the line the robot starts on, and step through.'},

        {'kind': 'figure', 'title': 'The `while` line looks for the cross',
         'figure': './decks/m2/fig/s2-7-follow-then-stop.svg', 'still': True,
         'caption': 'The `while` line looks. The lines inside the loop only steer.',
         'notes': 'Two moments of the animation on the lesson page.'},

        {'kind': 'check',
         'question': 'Why drive 8.75 cm here instead of driving for half a second?',
         'options': ['`straight()` is faster to type',
                     'The distance is the same on any floor and with any battery. The time is not',
                     'The motors can\'t run for half a second',
                     'The robot has to pass the cross completely'],
         'answer': 1,
         'explanation': 'You measured this in Lesson 1-5. Straight counts wheel turns, so it lands '
                        'in the same place.'},

        {'kind': 'steps', 'title': 'Step 4 · There and back',
         'lead': 'Write `test_reverse()`:',
         'lead_h': 0.6,
         'steps': [
             'Follow to the cross',
             'Turn 180 degrees',
             'Follow the circle back to the cross from the other side',
         ],
         'callout': 'The robot is already at the cross. Why doesn\'t the second '
                    '`track_to_intersection()` stop right away?',
         'notes': 'Run it first, then talk about why. The code is in the page\'s teacher mode.'},

        {'kind': 'bullets', 'title': 'Why it doesn\'t stop right away', 'size': 30,
         'tag': 'After you\'ve run yours',
         'bullets': [
             'After the last 8.75 cm and the turn, the sensors are well past the strip, on plain '
             'line',
             'So the loop has something to follow',
         ],
         'callout': '**Challenge:** write `test_count()`. The robot turns around at the cross '
                    '**four times** and prints a number each time.',
         'notes': 'More challenge: follow through a number of crosses before stopping. The code for '
                  'test_count() is in the page\'s teacher mode.'},

        {'kind': 'check',
         'question': 'Your robot follows the circle, but it stops early, at a place with no cross. '
                     '`test_cross_moving()` works well. What would you look at?',
         'options': ['The code in `is_at_cross()`',
                     'What the sensors read at the place where it stopped', 'The 8.75 cm',
                     'The number of passes in the loop'],
         'answer': 1,
         'explanation': 'The cross check works, so both sensors must really have read above the '
                        'threshold there. A wide or crooked piece of tape can do it, and so can a '
                        'threshold that\'s a little low.'},

        {'kind': 'figure', 'title': 'Your sensor functions are finished',
         'figure': '/img/lesson-m2-07/sensor-toolkit-layers-2.svg', 'still': True,
         'caption': 'Only two functions know how the sensor works. If you ever changed the sensor, '
                    'you\'d fix two lines.',
         'notes': 'Look at what the driving functions ask, and what they never touch. Students use '
                  'these five names, unchanged, for the rest of the course.'},

        {'kind': 'cards',
         'cards': [
             ('Trains', 'Knowing where you are', 'Sensors beside the track tell a train when it '
                                                 'reaches a switch.'),
             ('Factories', 'Conveyor belts', 'A sensor waits for each box to pass, and then the '
                                             'machine puts a label on it.'),
             ('Watches', 'Counting steps', 'Your watch checks its motion sensor all day, waiting '
                                           'for the pattern of a step.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What do the sensors see on a cross that they don\'t see anywhere else?',
             'Which line of `track_to_intersection()` looks for the cross?',
             'Why does the robot drive a little farther after it sees the cross?',
         ],
         'next': 'in Lesson 2-8 the robot turns on the cross and finds the next line by itself',
         'notes': '1. Tape under both at the same time. 2. The while line. The lines inside the loop '
                  'only steer. 3. It turns around the point between its wheels, which is 8.75 cm '
                  'behind the sensors.\n'
                  'Exit ticket: write the while line for a loop that runs until at least one sensor '
                  'is on tape. (while not is_either_on_line():)'},

        {'kind': 'figure', 'title': 'The LineSensor class: one plan', 'tag': 'Optional extension',
         'figure': '/img/lesson-m2-07/class-and-objects.svg', 'still': True,
         'caption': 'A **class** is a blueprint that groups data and actions. Each thing built from '
                    'it is an **object**, or **instance**.',
         'notes': 'Only for students whose functions already work; not graded. Writing class House: '
                  'is like drawing the plan: nothing gets built. The parentheses in House("red") '
                  'build one. Students have used classes all along: DifferentialDrive, Reflectance '
                  'and Board.'},

        {'kind': 'code', 'title': '`__init__` and `self`', 'tag': 'Optional extension',
         'lead': '`__init__` is the **constructor**: Python runs it when you write `LineSensor()`. '
                 '`self` is the object itself.',
         'lead_h': 1.1,
         'code': 'class LineSensor:\n'
                 '    def __init__(self):\n'
                 '        self.reflectance = Reflectance.get_default_reflectance()\n'
                 '        self.threshold = 0.5\n'
                 '\n'
                 'sensor = LineSensor()     # __init__ runs now\n'
                 'print(sensor.threshold)   # 0.5',
         'code_size': 20,
         'callout': 'One object keeps the sensor, its threshold and the functions that use them '
                    'together',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'From functions to methods', 'tag': 'Optional extension',
         'lead': 'A **method** is a function inside a class. Four things change:',
         'lead_h': 1.0,
         'size': 22,
         'bullets': [
             'The functions move inside the class and get `self` first',
             '`reflectance` and `THRESHOLD` become `self.reflectance` and `self.threshold`',
             'Inside the methods, those values and calls to other methods get `self.` in front',
             'Calls from outside go through the object',
         ],
         'split': 0.5,
         'code': '# inside class LineSensor:\n'
                 '    def get_left(self):\n'
                 '        return self.reflectance.get_left()\n'
                 '\n'
                 '    def get_error(self):\n'
                 '        return self.get_left() - self.get_right()\n'
                 '\n'
                 '# outside:\n'
                 'sensor = LineSensor()\n'
                 'error = sensor.get_error()',
         'code_size': 15,
         'callout': 'Translate your five functions, then run `test_sensors()` and `test_follow()` '
                    'again: same answers, same driving',
         'tone': 'teal',
         'notes': 'Students paste the class skeleton from the lesson page in place of the LINE '
                  'SENSOR functions. Each sensor call in their tests gets sensor. in front. Classic '
                  'slips: no self in the parameter list, no self. in front of a value or method, a '
                  'method indented out of the class. The finished methods are in a closed box on '
                  'the page.'},
    ],
}
