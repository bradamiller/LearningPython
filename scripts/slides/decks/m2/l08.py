DECK = {
    'module': 2, 'lesson': 8,
    'doc': 'module-02-line-tracking/lesson-08-line-tracking-functions',
    'title': 'Line-Tracking Functions',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain why a turn can start without looking, but has to end on a sensor',
             'Write two turning functions, and test each one',
             'Drive a course with a short list of your own functions',
         ],
         'notes': '50 to 60 minutes. The robot can follow a line to a cross. Today it learns to turn '
                  'there until it finds the next line. Say the rule out loud: nothing stops because '
                  'a clock ran out. Following ends on a cross, and turning ends on a line.'},

        {'kind': 'code', 'title': 'When should a turn stop?',
         'lead': 'This stops after 90 degrees, whether there\'s a line there or not:',
         'code': 'drivetrain.turn(-90)',
         'code_size': 32,
         'callout': 'A robot that starts a little crooked ends up a little crooked, and it may miss '
                    'the line',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'How could it stop on the line?', 'tag': 'Talk about it',
         'size': 32,
         'bullets': [
             'The robot\'s center is on the cross',
             'How could it turn right and stop **exactly on the next line**?',
             'What would you check, and when?',
         ],
         'notes': 'Listen for: keep turning until a sensor sees tape. Someone may notice that a '
                  'sensor sees tape before the turn even starts. Don\'t settle it yet.'},

        {'kind': 'code', 'title': 'A plan with four steps', 'tag': 'Predict',
         'lead': 'Here\'s one plan. You can change the number in Step 1.',
         'code': '1. Turn 60 degrees without looking\n'
                 '2. Start spinning\n'
                 '3. Does a sensor see tape?\n'
                 '       No: keep spinning\n'
                 '4.     Yes: stop',
         'code_size': 26,
         'callout': 'What if Step 1 turned only 10 degrees? Or 120?',
         'notes': 'On the lesson page this is an animation: choose 10, 60 or 120 degrees and one of '
                  'the two floors, predict, then run it.'},

        {'kind': 'figure', 'title': 'Two floors', 'tag': 'Predict',
         'figure': './decks/m2/fig/s2-8-two-floors.svg', 'still': True,
         'caption': 'The robot turns right. Where does it stop on each floor?',
         'notes': 'Left: the short strip on their circle. Right: a long cross street, as on the grid '
                  'in Module 3.'},

        {'kind': 'table', 'title': 'Where does each version stop?', 'tag': 'Predict',
         'headers': ['Step 1 turns', 'On your short cross', 'On a long cross street'],
         'widths': [2, 3, 3], 'row_h': 0.9, 'size': 24,
         'rows': [['10 degrees', '____', '____'], ['60 degrees', '____', '____'],
                  ['120 degrees', '____', '____']],
         'callout': 'Predict all six, and then run them',
         'notes': 'Run all six in the animation on the lesson page before the next two slides.'},

        {'kind': 'figure', 'title': 'On your short cross',
         'figure': './decks/m2/fig/s2-8-stops-short.svg', 'still': True,
         'caption': 'The sensors swing past the ends of the cross, so the robot turns until it finds '
                    'the **circle** again, behind it',
         'notes': '10 degrees isn\'t enough: a sensor is still on the line that the robot was '
                  'following, so "does a sensor see tape?" is True right away.'},

        {'kind': 'figure', 'title': 'On a long cross street',
         'figure': './decks/m2/fig/s2-8-stops-long.svg', 'still': True,
         'caption': 'After 60 degrees, both sensors are off the old line and haven\'t reached the '
                    'next one',
         'notes': '120 degrees is too far on a grid: the sensors have already passed the cross '
                  'street. In Module 3 the cross streets are long, and the same function makes a '
                  'quarter turn.'},

        {'kind': 'check',
         'question': 'Step 1 turns 60 degrees without looking. Why is it fine if the robot really '
                     'turns 55 or 65?',
         'options': ['The motors fix it at the end', 'A sensor decides where the turn ends, not Step 1',
                     'The robot starts over', 'It isn\'t fine'],
         'answer': 1,
         'explanation': 'Step 1 only has to get the sensors off the old line. After that the robot '
                        'keeps turning until it sees the next one.'},

        {'kind': 'code', 'title': 'Add to the LINE TRACKING section', 'tag': 'Activity',
         'code': '# --- Turn to the next line ---\n'
                 '# The two turns spin on the cross until a LINE SENSOR\n'
                 '# function sees the next line, so no turn depends on a\n'
                 '# timer. With these, every program from here to Module 5 is\n'
                 '# a list of calls to this section.\n'
                 'TURN_EFFORT = 0.25       # how hard to spin\n'
                 '\n'
                 'def turn_clockwise():\n'
                 '    # 1. turn right without looking, to get off this line\n'
                 '    # 2. start spinning right, and leave the motors on\n'
                 '    # 3. wait until a sensor sees a line\n'
                 '    # 4. stop\n'
                 '    pass\n'
                 '\n'
                 'def turn_counterclockwise():\n'
                 '    # the mirror image\n'
                 '    pass',
         'code_size': 16.5,
         'notes': 'It goes at the end of the section. The two tests on the next slide are part of '
                  'the same paste on the lesson page.'},

        {'kind': 'code', 'title': 'Two tests for the same section', 'tag': 'Activity',
         'code': 'def test_turn():\n'
                 '    # follow to the cross, then turn\n'
                 '    track_to_intersection()\n'
                 '    turn_clockwise()\n'
                 '\n'
                 'def test_course():\n'
                 '    # follow, turn around, and follow back to the cross\n'
                 '    track_to_intersection()\n'
                 '    turn_clockwise()\n'
                 '    track_to_intersection()\n'
                 '    print("Done!")',
         'code_size': 21},

        {'kind': 'steps', 'title': 'Step 1 · Turn it into Python',
         'lead': 'Before you type, find a line of Python for each step of the plan:',
         'steps': [
             '`turn()` takes a second value, the effort. Which sign turns right?',
             'Which command from Lesson 2-5 can turn the robot without driving it forward?',
             'A loop that does nothing but check. What goes in a loop that has nothing to do?',
             'You know this one already',
         ],
         'notes': 'Step 2 is where students get stuck. Ask what Straight and Turn would have to be '
                  'in the Lesson 1-6 animation for the robot to spin on the spot. Step 3: pass. '
                  'More support: give them turn_clockwise() and have them write the other one.'},

        {'kind': 'steps', 'title': 'Step 2 · Test turn_clockwise()',
         'steps': [
             'Run `test_turn()`',
             'Watch the robot stop at the cross and turn',
         ],
         'callout': '**You\'ve succeeded when** the robot turns around and ends up facing back along '
                    'the circle',
         'tone': 'green'},

        {'kind': 'table', 'title': 'If the turn goes wrong', 'tag': 'Step 2',
         'headers': ['What you see', 'What to check'],
         'widths': [4, 6], 'row_h': 0.95, 'size': 24,
         'rows': [
             ['It hardly moves', 'A sensor was still on the old line. Which number do you change?'],
             ['It stops a quarter of the way around', 'The cross is too long. Trim it to about 10 cm'],
             ['It never stops', 'Pick it up, and check what your loop is waiting for'],
         ],
         'notes': 'Leaving out the first turn is worth trying on purpose. The robot stops before it '
                  'moves.'},

        {'kind': 'steps', 'title': 'Step 3 · Write the other turn',
         'steps': [
             'Write `turn_counterclockwise()`. What has to change, and what stays the same?',
             'Change `test_turn()` to use it',
             'Test it',
         ]},

        {'kind': 'code', 'title': 'Check your two functions', 'tag': 'After you\'ve tested both',
         'code': 'def turn_clockwise():\n'
                 '    drivetrain.turn(-60, TURN_EFFORT)\n'
                 '    drivetrain.arcade(0, -TURN_EFFORT)\n'
                 '    while not is_either_on_line():\n'
                 '        pass\n'
                 '    drivetrain.stop()\n'
                 '\n'
                 'def turn_counterclockwise():\n'
                 '    drivetrain.turn(60, TURN_EFFORT)\n'
                 '    drivetrain.arcade(0, TURN_EFFORT)\n'
                 '    while not is_either_on_line():\n'
                 '        pass\n'
                 '    drivetrain.stop()',
         'code_size': 17,
         'callout': '`pass` does nothing. The motors are already on, so the loop only has to wait.',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Step 4 · Drive a course',
         'steps': [
             'Run `test_course()`',
             'Try `BASE_EFFORT` at 0.4. If the robot weaves, go back to 0.3',
         ],
         'callout': 'Look at `test_course()` again. How many lines of it read a sensor or set a '
                    'motor?',
         'notes': 'None. The functions do all of that.'},

        {'kind': 'bullets', 'title': 'Challenge: `turn_around()`', 'tag': 'Challenge', 'size': 32,
         'bullets': [
             'Write `turn_around()`',
             'On your circle it needs only **one** call',
             'Why could it still be worth having a function for it?',
         ],
         'notes': 'The name says what you mean. On a grid, turning around takes two turns, and '
                  'turn_around() is the only place that would have to change.'},

        {'kind': 'check',
         'question': 'Which list of calls drives to the cross, turns around, and comes back to the '
                     'same cross?',
         'options': ['turn_clockwise(), track_to_intersection()',
                     'track_to_intersection(), turn_clockwise(), track_to_intersection()',
                     'track_to_intersection(), track_to_intersection()',
                     'track_to_intersection(), turn_clockwise()'],
         'answer': 1,
         'explanation': 'Follow, turn, follow. Each function finishes with the robot in the right '
                        'place for the next one to start.'},

        {'kind': 'table', 'title': 'Your toolkit',
         'lead': 'Three driving functions. Every robot program from here to Module 5 uses them.',
         'headers': ['Function', 'What ends it'],
         'widths': [5, 4], 'row_h': 0.95, 'size': 26,
         'rows': [
             ['`track_to_intersection()`', 'a cross, and then 8.75 cm'],
             ['`turn_clockwise()`', 'a line'],
             ['`turn_counterclockwise()`', 'a line'],
         ]},

        {'kind': 'cards',
         'cards': [
             ('Cars', 'Parking by itself', 'The car stops when its sensors see the curb, not after '
                                           'a number of seconds.'),
             ('Elevators', 'Stopping level', 'A sensor at each floor tells the elevator when it\'s '
                                             'there.'),
             ('Printers', 'Loading paper', 'The rollers turn until a sensor feels the edge of the '
                                           'page.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why does the turn start without looking?',
             'What ends the turn?',
             'On your circle one turn faces the robot back the way it came. Why isn\'t it a quarter '
             'turn?',
         ],
         'next': 'Lesson 2-9 is the module\'s project',
         'notes': '1. A sensor is still on the old line, so the robot has to get off it before it '
                  'starts to look. 2. A sensor sees tape. 3. The cross is too short for the sensors '
                  'to touch, so the next line they find is the circle behind.\n'
                  'Exit ticket: what would happen without the first turn? (The robot would stop '
                  'before it moved, because a sensor may still be on tape.)'},

        {'kind': 'code', 'title': 'The LineTrack class', 'tag': 'Optional extension',
         'lead': 'A car **has an** engine. `LineTrack` **has a** `LineSensor` and **has a** '
                 'drivetrain. One object holding another is called **composition**.',
         'lead_h': 1.1,
         'code': 'class LineTrack:\n'
                 '    def __init__(self):\n'
                 '        self.sensor = LineSensor()           # has-a LineSensor\n'
                 '        self.drivetrain = DifferentialDrive.get_default_differential_drive()\n'
                 '        self.base_effort = 0.4\n'
                 '        self.kp = 0.5\n'
                 '        self.turn_effort = 0.25',
         'code_size': 18,
         'callout': 'Move your three functions in. Put `self.` in front of every sensor call, '
                    'drivetrain call and setting.',
         'tone': 'teal',
         'notes': 'For students who built the LineSensor class in Lesson 2-7; not graded. The whole '
                  'skeleton is on the lesson page and replaces the section\'s settings and three '
                  'functions; the test functions stay. get_error() becomes self.sensor.get_error(), '
                  'and KP becomes self.kp. The finished methods are in a closed box on the page.'},

        {'kind': 'code', 'title': 'From here on, use your class', 'tag': 'Optional extension',
         'lead': 'Same three functions, same names, with `tracker.` in front:',
         'code': 'tracker = LineTrack()\n'
                 '\n'
                 'tracker.track_to_intersection()\n'
                 'tracker.turn_clockwise()\n'
                 'tracker.track_to_intersection()',
         'code_size': 26,
         'callout': 'When Lesson 3-1 says `track_to_intersection()`, you write '
                    '`tracker.track_to_intersection()`',
         'tone': 'teal',
         'notes': 'test_course(), with tracker. in front of each call, is the check that nothing '
                  'else changed. LineTrack makes its own LineSensor, so the line sensor = '
                  'LineSensor() is only needed for test_sensors().'},
    ],
}
