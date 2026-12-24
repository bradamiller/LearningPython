DECK = {
    'module': 3, 'lesson': 1,
    'doc': 'module-03-grid-driving/lesson-01-driving-on-the-grid',
    'title': 'Driving on the Grid',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain why your Module 2 functions work on a grid',
             'Predict where the robot stops from where it starts',
             'Write tests from a description of what they should do',
             'Write a function that drives a chosen number of intersections',
         ],
         'notes': '60 to 70 minutes. If you teach this over two periods, stop after '
                  'test_arrive_and_turn().'},

        # ---- What will the sensors see?
        {'kind': 'bullets', 'title': 'What will the sensors see?',
         'split': 0.55,
         'bullets': [
             'A place where two lines cross is an **intersection**',
             'The tape between two intersections is a **segment**',
         ],
         'figure': './decks/m3/fig/s3-1-grid-start.svg',
         'callout': 'The robot follows the line to an intersection. What do its two sensors see there?\n'
                    'Which function of yours drives it to the next one?',
         'tone': 'orange',
         'notes': 'Look at the grid on the floor. Give students time to decide before the next slide. '
                  'Most of them expect a new kind of floor to need a new program.'},

        {'kind': 'bullets', 'title': 'What you already have',
         'split': 0.55,
         'bullets': [
             'Both sensors see tape at once, just like on the cross you taped in Module 2',
             'So `track_to_intersection()` stops there',
             'Your two turns work there too',
         ],
         'figure': './decks/m3/fig/s3-1-sensors-on.svg',
         'crop': (0.1, 0.47, 0.72, 1.0),
         'callout': 'Each time you call `track_to_intersection()`, the robot drives to the next '
                    'intersection',
         'tone': 'green',
         'notes': 'Nothing new to tune: same tape, same floor, same functions. If the grid is on a '
                  'different surface from the circle, measure the threshold again first (Lesson 2-1).'},

        # ---- Where does it stop?
        {'kind': 'code', 'title': 'Where does it stop?',
         'lead': 'This program drives to an intersection and says so, twice. **Predict** where the '
                 'robot is when it prints each message.',
         'lead_h': 1.1, 'size': 24,
         'code': 'track_to_intersection()\n'
                 'print("First intersection")\n'
                 'track_to_intersection()\n'
                 'print("Second intersection")',
         'code_size': 24,
         'callout': 'It can start in three places. They\'re on the next slide.',
         'tone': 'teal'},

        {'kind': 'figure', 'title': 'Predict: three places to start',
         'figure': './decks/m3/fig/s3-1-starts.svg',
         'caption': 'For each start, point to where the robot is at each message.',
         'notes': 'On the lesson page this is an animation: choose a Start, then press Run or One '
                  'line. Take predictions for all three starts first.'},

        {'kind': 'figure', 'title': 'Where it stopped',
         'figure': './decks/m3/fig/s3-1-stops.svg',
         'caption': 'With its sensors on an intersection, that one counts as the first, so the robot '
                    'ends up one short.',
         'notes': 'Between two: it stops on the next two. Center on one: the same. The sensors are '
                  'already past that one, so it does not count. Sensors on one: that one is the first, '
                  'so the robot ends up one intersection short.'},

        {'kind': 'bullets', 'title': 'Every call ends the same way',
         'split': 0.55,
         'bullets': [
             'The robot\'s center is on an intersection',
             'Its sensors are past it',
         ],
         'figure': './decks/m3/fig/s3-1-count-4-start.svg',
         'crop': (0.1, 0.42, 0.72, 0.95),
         'callout': 'That\'s why you can call `track_to_intersection()` again and again',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'On the grid, a robot always stops one intersection too early. What should you '
                     'check first?',
         'options': ['Whether it started with its sensors on an intersection',
                     'Whether the battery is low',
                     'Whether the grid is big enough',
                     'Whether KP is too high'],
         'answer': 0,
         'explanation': 'The intersection under the sensors counts as the first one. Start with the '
                        'robot\'s center on an intersection, or on a segment.'},

        {'kind': 'code', 'title': 'If you built the LineTrack class',
         'lead': 'Keep using it in this module. Where a lesson says `track_to_intersection()`, write:',
         'lead_h': 0.9, 'size': 24,
         'code': 'tracker.track_to_intersection()',
         'code_size': 26,
         'callout': 'The tracker brings its own sensor and settings with it',
         'tone': 'teal',
         'notes': 'Skip this slide if nobody built the class. The turns get tracker. in front too. '
                  'drive_intersections() itself stays a function.'},

        # ---- Activity: drive to an intersection and turn
        {'kind': 'code', 'title': 'Start the GRID DRIVING section', 'tag': 'Activity',
         'lead': 'Paste this into `robot.py`, above `RUN`. From here on, a test comes with a '
                 'description, and you write it.',
         'lead_h': 0.62,
         'code': '''# ===== GRID DRIVING =====
# Drives the taped grid one intersection at a time. It uses
# only the LINE TRACKING functions, so nothing here reads a
# sensor. Every drive ends with the robot's center on an
# intersection, ready to turn or to go on.

def test_first_intersection():
    # say what it's about to do, drive to the next
    # intersection, and say that it's there
    pass

def test_arrive_and_turn():
    # drive to the next intersection, then turn right
    pass''',
         'code_size': 17},

        {'kind': 'steps', 'title': 'Step 1 · Drive to the next intersection',
         'steps': [
             'Write `test_first_intersection()`',
             'Put the robot on a segment, facing an intersection, and run it',
             'Try it from two other places',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot stops with its center on the intersection, '
                    'wherever it starts',
         'tone': 'green'},

        {'kind': 'steps', 'title': 'Step 2 · Turn there',
         'steps': [
             'Write `test_arrive_and_turn()`',
             'Before you run it, point to where the robot will face at the end',
             'Run it',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot turns on the intersection and stops facing '
                    'along the line to its right',
         'tone': 'green'},

        {'kind': 'table', 'title': 'If the turn does something else', 'tag': 'Activity',
         'headers': ['What it does', 'What to look at'],
         'widths': [1, 1.15], 'row_h': 1.1, 'size': 22,
         'rows': [
             ['It turns past that line and stops on a later one',
              'The first part of the turn is too long, or `TURN_EFFORT` is too high'],
             ['It stops as soon as it starts to turn',
              'The first part of the turn is too short, so a sensor is still on the old line'],
         ]},

        {'kind': 'code', 'title': 'Check your two tests',
         'lead': 'Your messages can say anything.',
         'lead_h': 0.7, 'size': 24,
         'code': '''def test_first_intersection():
    print("Driving to the next intersection...")
    track_to_intersection()
    print("I'm there!")

def test_arrive_and_turn():
    track_to_intersection()
    turn_clockwise()''',
         'code_size': 22,
         'notes': 'Show this after both tests have run on a robot. If you teach this lesson over two '
                  'periods, stop here.'},

        # ---- Any number of intersections
        {'kind': 'bullets', 'title': 'Any number of intersections',
         'bullets': [
             'To drive three intersections, you could write `track_to_intersection()` three times',
             'What about ten?',
             'What if the number changes?',
         ],
         'callout': 'You want one function that takes the number',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Predict: what will the shell say?',
         'lead': 'You\'ll write `drive_intersections()` soon. Here is what it should do. Each time, it '
                 'prints which intersection is next.',
         'lead_h': 1.15, 'size': 24,
         'code': 'drive_intersections(3)\nprint("Parked")',
         'code_size': 26,
         'callout': 'Where does the robot stop? What does the shell say?',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: leave count at 3 and press Run. The '
                  'function itself is hidden there, because students write it next.'},

        {'kind': 'figure', 'title': 'A count of 3',
         'figure': './decks/m3/fig/s3-1-count-3.svg',
         'caption': 'The robot stops on the third intersection, and the shell counts all three'},

        {'kind': 'bullets', 'title': 'What about a count of 4?',
         'split': 0.55,
         'lead': '`drive_intersections(4)`', 'lead_h': 0.9, 'size': 26,
         'bullets': [
             'There are only three intersections ahead',
             'What will the robot do after the third one?',
         ],
         'figure': './decks/m3/fig/s3-1-count-4-start.svg',
         'notes': 'On the lesson page, set count to 4 and press Run.'},

        {'kind': 'figure', 'title': 'The fourth call never finishes',
         'figure': './decks/m3/fig/s3-1-count-4.svg',
         'caption': 'The tape ends, and the robot never sees another crossing. The function trusts you '
                    'to give it a number that fits.',
         'notes': '"Parked" is never printed. On a real grid the robot will not stop by itself, so have '
                  'someone ready to pick it up.'},

        # ---- Activity: write drive_intersections()
        {'kind': 'code', 'title': 'Write drive_intersections()', 'tag': 'Activity',
         'lead': 'Paste this in at the end of the GRID DRIVING section:',
         'lead_h': 0.62,
         'code': '''# --- A run of intersections ---
# drive_intersections(count) is track_to_intersection() in a
# loop. With the two turns, it makes every route on the grid.

def drive_intersections(count):
    """Drive count intersections in a row, and print which
    one is next each time. Ends on the last one."""
    pass

def test_drive_run():
    # drive three intersections, then say so
    pass''',
         'code_size': 19},

        {'kind': 'bullets', 'title': 'Before you type', 'tag': 'Activity',
         'lead': 'This function comes with a **docstring** (Lesson 1-12) instead of steps. It says what '
                 'the function does. How to do it is up to you.',
         'lead_h': 1.25, 'size': 26,
         'bullets': [
             'Which part happens again and again?',
             'What kind of loop does something a set number of times?',
             'The first message says `Intersection 1 of 3`. What does a loop variable start at?',
         ],
         'notes': 'More support: have students write track_to_intersection() three times, run that, '
                  'and then mark what repeats.'},

        {'kind': 'steps', 'title': 'Write it, then test it',
         'steps': [
             'Write `drive_intersections()`, then `test_drive_run()`',
             'Start the robot with three intersections ahead of it, and run the test',
             'Change the 3 to a 2 in your test. Check that the robot and the shell both change',
         ],
         'size': 24,
         'callout': '**You\'ve succeeded when** the robot stops on the third intersection, and the '
                    'shell counted all three',
         'tone': 'green',
         'notes': 'If the count is too big, the robot leaves the end of the grid. Have someone ready to '
                  'pick it up.'},

        {'kind': 'code', 'title': 'Check your drive_intersections()',
         'code': '''def drive_intersections(count):
    """Drive count intersections in a row, and print which
    one is next each time. Ends on the last one."""
    for i in range(count):
        print("  Intersection", i + 1, "of", count)
        track_to_intersection()''',
         'code_size': 21,
         'callout': 'Does yours have an `if` for the last intersection? Try it without. Every drive '
                    'ends in the same place.',
         'tone': 'teal',
         'notes': 'Show this after students have written and tested theirs. test_drive_run() is in the '
                  'page\'s teacher mode.'},

        {'kind': 'code', 'title': 'Challenge: is it the same?', 'tag': 'Activity',
         'lead': 'The robot runs these two lines. Is that the same as `drive_intersections(3)`?',
         'lead_h': 0.9, 'size': 24,
         'code': 'drive_intersections(2)\ndrive_intersections(1)',
         'code_size': 26,
         'callout': 'Say how you know, and then test it',
         'tone': 'orange',
         'notes': 'It is the same, because every drive starts and ends in the same position on an '
                  'intersection. Only the printed messages differ.'},

        {'kind': 'check',
         'question': 'The robot starts with its center on an intersection and runs '
                     '`drive_intersections(2)`. Where does it stop?',
         'options': ['On the next intersection',
                     'On the second intersection ahead',
                     'Halfway to the third one',
                     'Just before the second one'],
         'answer': 1,
         'explanation': 'The intersection it starts on doesn\'t count, because the sensors are already '
                        'past it. Two drives end on the second one ahead.'},

        {'kind': 'check',
         'question': 'Why does `drive_intersections()` work on a grid with bigger squares, with no '
                     'changes?',
         'options': ['It counts intersections, not centimeters',
                     'The robot measures the grid when it starts',
                     'KP changes with the size of the grid',
                     'It doesn\'t. You have to change the distance'],
         'answer': 0,
         'explanation': 'No distance between intersections appears anywhere in your code. The robot '
                        'drives until its sensors find the next one.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Warehouses', 'Robots on a grid', 'Warehouse robots cross a floor of marked squares, and '
                                                'count them to find a shelf.'),
             ('Elevators', 'Counting floors', 'An elevator counts the floors as it passes them, and '
                                              'stops at yours.'),
             ('Cities', 'Counting blocks', '"Go three blocks" works in any city, however long its '
                                           'blocks are.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why did your Module 2 functions work on the grid with no changes?',
             'Where is the robot after every call to `track_to_intersection()`?',
             'What does `drive_intersections()` count, and why is that better than a distance?',
         ],
         'next': 'Lesson 3-2, adding turns and planning a route',
         'notes': 'Answers: 1. A grid intersection looks the same to the two sensors as the cross did. '
                  '2. Its center is on an intersection, and its sensors are just past it. 3. It counts '
                  'intersections. The same number works on a grid of any size.\n'
                  'Exit ticket: the robot is on an intersection with two more ahead. What happens if '
                  'you call drive_intersections(3)? (It reaches both, and then drives off the end of '
                  'the tape.)'},
    ],
}
