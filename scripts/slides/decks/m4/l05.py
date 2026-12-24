"""Module 4, Lesson 4-5 · Turning.

Stills of the page's animations: scripts/figures/stills/m4b.js.
"""

FIG = './decks/m4/fig/s4-5-'

DECK = {
    'module': 4, 'lesson': 5,
    'doc': 'module-04-manhattan/lesson-05-turning',
    'title': 'Turning',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Work out how many times the robot has to turn',
             'Write a loop that turns until the robot faces the right way',
             'Make a number go 0, 1, 2, 3 and back to 0',
         ],
         'notes': '35 to 45 minutes. The robot stays on the desk. The driver knows which way to '
                  'face, and the turn_to() stub jumps straight there. A real robot turns one corner '
                  'at a time.'},

        # --- How many turns? ---
        {'kind': 'bullets', 'title': 'How many turns?', 'tag': 'Try it',
         'bullets': [
             'This robot only turns **clockwise**, a quarter turn at a time, until it faces the '
             'way it wants to go',
             'Click the first path in order: (1, 0), (2, 0), (2, 1), (2, 2), (2,\u00a03)',
             '**Before each click,** write down how many quarter turns it will make',
         ],
         'size': 30},
        {'kind': 'figure', 'title': 'Before each click: how many quarter turns?', 'tag': 'Try it',
         'figure': FIG + 'turns-start.svg',
         'caption': 'The path: (1, 0), (2, 0), (2, 1), (2, 2), (2, 3)',
         'notes': 'On the lesson page this is an animation: click the next intersection. Have the '
                  'class call out each number before you click. The red needle is the way the robot '
                  'faces now, and the green one is the way it wants to face.'},
        {'kind': 'figure', 'title': 'The turns are 1, 0, 3, 0, 0', 'tag': 'Try it',
         'caption': 'The third move: from East, clockwise to North, is **three** quarter turns: '
                    'South, West, North',
         'figure': '/img/lesson-m4-05/turn-to-sim-still.svg',
         'notes': 'The picture is the third move, just before it turns. Have students stand up, turn '
                  'clockwise a quarter at a time, and call out their heading: 0, 1, 2, 3, 0.'},
        {'kind': 'steps', 'title': 'Now turn the robot by hand first', 'tag': 'Try it',
         'steps': [
             'Press **Start over**',
             'Turn the robot by hand once',
             'Click (1, 0) again',
         ],
         'size': 28,
         'callout': 'What **changed**, and what **stayed the same**?',
         'tone': 'teal',
         'notes': 'On the lesson page, press Start over, then Turn it by hand, then click (1, 0). '
                  'This is aimed at the usual mix-up. "Face East" is a direction on the grid. "Turn '
                  'right" depends on where the robot points now.'},
        {'kind': 'figure', 'title': 'What changed: the number of turns', 'tag': 'Try it',
         'figure': FIG + 'by-hand.svg',
         'caption': '**Same:** the way it has to face. That only depends on where the next '
                    'intersection is.\n**Changed:** the number of turns. That also depends on which '
                    'way the robot faces now.'},

        # --- After West comes North ---
        {'kind': 'code', 'title': 'After West comes North', 'tag': 'Try it',
         'lead': 'Every quarter turn adds 1 to the heading. That goes wrong somewhere.',
         'lead_h': 0.7,
         'code': '''heading = 2
for quarter_turn in range(3):
    heading = heading + 1
    print(heading)''',
         'code_size': 28,
         'callout': '**Predict** what it prints. Then predict it with '
                    '`heading = (heading + 1) % 4`, and starting from 0 and 3',
         'tone': 'teal',
         'notes': 'On the lesson page this is an animation: choose line 3 and the starting '
                  'heading, then run it. Have students write down all six predictions first.'},
        {'kind': 'table', 'title': 'Check your six predictions', 'tag': 'Try it',
         'headers': ['Start', 'heading + 1', '(heading + 1) % 4'],
         'widths': [1, 2, 2],
         'rows': [['0', '1, 2, 3', '1, 2, 3'],
                  ['2', '3, 4, 5', '3, 0, 1'],
                  ['3', '4, 5, 6', '0, 1, 2']],
         'row_h': 0.85, 'size': 28},
        {'kind': 'bullets', 'title': 'What % 4 does',
         'bullets': [
             '3 + 1 is 4, and there\'s **no heading 4**',
             '`%` gives the remainder, as it did in Lesson 2-5',
             'The remainder of 4 divided by 4 is 0, so after West comes North',
             'For 1, 2 and 3 nothing changes',
         ],
         'size': 30},
        {'kind': 'check',
         'question': 'The robot faces South, which is 2. It makes three quarter turns clockwise. '
                     'What is its heading now?',
         'options': ['5', '1, East', '3, West', '0, North'],
         'answer': 1,
         'explanation': '2, then 3, then 0, then 1. Each turn adds 1, and 3 is followed by 0.'},

        # --- Activity · Write turn_to() ---
        {'kind': 'code', 'title': 'Write turn_to()', 'tag': 'Activity',
         'code': '''def fake_turn_clockwise():
    """STUB for turn_clockwise(): print instead of
    turning. Lesson 4-6 swaps in the real one."""
    print("turning clockwise")

def turn_to(current_heading, desired_heading):
    """Turn clockwise a quarter turn at a time until
    current_heading is desired_heading; return the new
    heading."""
    # while current_heading is not desired_heading:
    #     fake_turn_clockwise()
    #     current_heading goes up by 1, wrapping 3 back to 0
    # return current_heading
    pass''',
         'code_size': 18,
         'notes': 'The first function goes next to fake_track_to_intersection(). The second goes in '
                  'place of the turn_to() stub. More support: point at the lines in the turning '
                  'animation as they light up. They match the comments in the outline.'},
        {'kind': 'steps', 'title': 'Write it and run it', 'tag': 'Activity',
         'steps': [
             'Write `turn_to()` from its outline',
             '**On paper:** how many `turning clockwise` lines will the second delivery print, '
             'from (2,\u00a03) to (1,\u00a00)? The robot starts it facing North',
             'Set the run line to `test_delivery()` and run it',
         ],
         'size': 23,
         'callout': '**You\'ve succeeded when** it prints 77 lines and ends with '
                    '`new position: (0,\u00a00) heading:\u00a0S`',
         'tone': 'green',
         'notes': 'Show students where Stop is before anyone runs a loop without the % 4.'},
        {'kind': 'table', 'title': 'If it goes wrong', 'tag': 'Activity',
         'headers': ['What you see', 'Where to look'],
         'widths': [1, 1.4],
         'rows': [['`turning clockwise` never stops',
                   'Press Stop. Either the heading never changes inside the loop, or it counts '
                   'past 3'],
                  ['It stops with a `TypeError` after a turn',
                   '`turn_to()` didn\'t hand the new heading back']],
         'row_h': 1.2, 'size': 24},
        {'kind': 'figure', 'title': 'The second delivery turns 6 times', 'tag': 'Activity',
         'figure': FIG + 'delivery-2.svg',
         'notes': 'Three turns to face West, and three more to face South. On the lesson page this '
                  'is an animation, inside "Check your run, line by line": press One line and '
                  'compare with your own printout.'},
        {'kind': 'code', 'title': 'Check your turn_to()', 'tag': 'Activity',
         'code': '''def turn_to(current_heading, desired_heading):
    """Turn clockwise a quarter turn at a time until
    current_heading is desired_heading; return the new
    heading."""
    while current_heading != desired_heading:
        fake_turn_clockwise()
        current_heading = (current_heading + 1) % 4
    return current_heading''',
         'code_size': 21,
         'callout': 'Already facing the right way? The condition is False the first time, so it '
                    'doesn\'t turn',
         'tone': 'teal',
         'notes': 'Three turns to go left is on purpose. It\'s the simplest rule that always works. '
                  'Students will notice. Agree with them: Lesson 4-6 has a challenge about it. The '
                  'whole program, in one file that runs with no robot, is in the page\'s teacher '
                  'mode.'},
        {'kind': 'bullets', 'title': 'Challenge · The fewest turns', 'tag': 'Activity',
         'bullets': [
             'The five deliveries take **26** quarter turns',
             'Visit the same four stops in another order, and still come home to (0, 0) at the end',
             'What\'s the **fewest** turns you can find?',
         ],
         'size': 30,
         'notes': '10 turns, with (1, 0), (2, 2), (2, 3), (3, 1) and then (0, 0). In the delivery '
                  'animation, My own stops counts the turns for any order.'},
        {'kind': 'check',
         'question': 'A robot spins at its first corner and never stops. What\'s the most likely '
                     'mistake?',
         'options': ['The planner made the wrong path',
                     'The loop in `turn_to()` never changes `current_heading`',
                     '`HEADING_NAMES` is in the wrong order',
                     'The robot started in the wrong place'],
         'answer': 1,
         'explanation': 'The loop ends when current_heading is the heading it wants. If '
                        'current_heading never changes, that never happens.'},

        {'kind': 'cards', 'cards': [
            ('Clocks', 'After 12 comes 1',
             'A clock counts around and starts again, just as a heading does. Programs use `%` for '
             'both.'),
            ('Delivery trucks', 'Turning one way',
             'Some delivery companies plan routes that avoid left turns across traffic, even when '
             'the route is a bit longer.'),
        ]},

        {'kind': 'wrapup',
         'questions': [
             'How does `turn_to()` know when to stop?',
             'Why does the program need `% 4`?',
             'Why does this robot turn three times to face left?',
         ],
         'next': 'Lesson 4-6, the program goes on the robot',
         'notes': 'Answers: 1. Its loop ends when the heading is the one it wants. 2. So that the '
                  'heading after 3 is 0. There\'s no heading 4. 3. It only turns clockwise. Exit '
                  'ticket: the robot faces West and has to face South. How many quarter turns does '
                  'it make? (Three.)'},
    ],
}
