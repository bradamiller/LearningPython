CROP = (0.0, 0.085, 0.61, 1.0)      # the floor, without the figure's title and blocks

DECK = {
    'module': 1, 'lesson': 2,
    'doc': 'module-01-driving/lesson-02-drawing-shapes',
    'title': 'Drawing Shapes',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Build a program one step at a time and run it after each change',
             'Make the robot draw a square',
             'Find a shorter way to write a program that does the same thing many times',
             'Work out the turn for any shape with equal sides',
         ],
         'notes': '50 to 60 minutes, Blockly. Students work out the square, the shortcut and the '
                  'angle rule themselves. Answers come on the slide after the question, so wait '
                  'before you move on.'},

        {'kind': 'bullets', 'title': 'Today your robot draws',
         'bullets': [
             'Put a marker in its marker holder and drive on a whiteboard panel',
             'Or watch the path it takes on the floor',
         ],
         'callout': 'Change your program a little, run it, and watch what the robot does',
         'tone': 'teal',
         'notes': 'Give each robot about 1 m square.'},

        {'kind': 'bullets', 'title': 'Step 1 · Drive straight', 'tag': 'Activity',
         'bullets': [
             'Start a new project',
             'Make the robot wait for its button, then drive 20 cm',
         ],
         'notes': 'Say "find a block that drives straight" rather than naming it, so students '
                  'search the palette. They\'ll need that again soon.'},

        {'kind': 'bullets', 'title': 'Step 2 · Add a turn', 'tag': 'Activity',
         'bullets': [
             'Make the robot turn 90 degrees after it drives',
             '**Predict** before you press the button:',
             ['Where will the robot stop?', 'Which way will it face?'],
         ],
         'notes': 'Take predictions, let students run it, then show the next slide.'},

        {'kind': 'frames', 'title': 'Step 2: one side and one corner',
         'figure': '/img/lesson-02/l2-step2.svg', 'crop': CROP,
         'frames': [(0.4, '**Straight:** 20 cm forward'),
                    (0.8, '**Turn:** a quarter turn, in place')],
         'notes': 'Show this after students have run their own. The robot stops 20 cm from its '
                  'start mark, facing a quarter turn away from where it began. The lesson page has '
                  'this under "See step 2 run".'},

        {'kind': 'bullets', 'title': 'Step 3 · Make a square', 'tag': 'Activity',
         'bullets': [
             'Make the robot draw a whole square and stop where it started, facing the same way',
             'You have every block you need',
             'If your first try is an open box, use what it shows you and try again',
         ],
         'callout': '**You\'ve succeeded when** the robot drives four equal sides and ends near its '
                    'starting spot, facing the way it began',
         'tone': 'green',
         'notes': 'Nearly everyone stacks eight blocks. That\'s the right answer here. Don\'t hint '
                  'at a shorter way. If someone finds Repeat alone, ask them to save it for the '
                  'next activity. Common stumbles are three sides, or a wrong angle. They\'ll see '
                  'the wrong shape and fix it.'},

        {'kind': 'bullets', 'title': 'Look at your program',
         'bullets': [
             'How many blocks did it take?',
             'Is anything in it the same, over and over?',
         ],
         'notes': 'Ask once a student\'s square works. Have them count their blocks and point at '
                  'anything that repeats.'},

        {'kind': 'bullets', 'title': 'A working square',
         'bullets': [
             'Most squares look like this',
             'A side and a corner, four times',
         ],
         'split': 0.45,
         'figure': [{'name': 'wait_for_button_press'}] + [{'name': 'straight'}, {'name': 'turn'}] * 4,
         'notes': 'Show this only after most squares work. Students compare it with their own.'},

        {'kind': 'bullets', 'title': 'Find a block that repeats', 'tag': 'Activity',
         'bullets': [
             'A shape with 12 sides would take 24 blocks',
             'The palette has a block that repeats whatever you put inside it. **Find it**',
             'Now draw the same square with only **one** Straight and **one** Turn',
         ],
         'notes': 'Give them a minute or two to find the block. Name it on the next slide, after '
                  'the search.'},

        {'kind': 'bullets', 'title': 'The Repeat block',
         'bullets': [
             'It\'s in the **Loops** category',
             'The two blocks have to sit **inside** its mouth',
             'A new Repeat block starts at 10, so change it to `4`',
         ],
         'split': 0.48,
         'figure': [{'name': 'wait_for_button_press'},
                    {'name': 'repeat_4', 'children': [{'name': 'straight'}, {'name': 'turn'}]}],
         'callout': 'A set of instructions that repeats is called a **loop**',
         'tone': 'teal',
         'notes': 'A loop is one copy of the instructions, run as many times as you say. Putting '
                  'the blocks beside the Repeat instead of inside it is the classic slip, and the '
                  'robot shows it right away.'},

        {'kind': 'check',
         'question': 'A student\'s Repeat 4 program drives one side, turns once, and stops. What\'s '
                     'the most likely problem?',
         'options': ['The batteries are low',
                     'The Straight and Turn blocks are under the Repeat, not inside it',
                     'Repeat only works with Turn blocks',
                     'The number 4 is too small'],
         'answer': 1,
         'explanation': 'Only the blocks inside the Repeat\'s mouth repeat. Blocks under it run '
                        'once.'},

        {'kind': 'bullets', 'title': 'What turn closes the shape?',
         'bullets': [
             'Change the 4 to a 3',
             '**Predict:** what will the robot draw?',
         ],
         'split': 0.4,
         'figure': './decks/m1/fig/s1-2-repeat-3.png',
         'notes': 'Many students expect a triangle. Take predictions, then show the next slide or '
                  'run it on the lesson page.'},

        {'kind': 'figure', 'title': 'Repeat 3 with a turn of 90',
         'figure': './decks/m1/fig/s1-2-triangle-at-90.svg', 'still': True,
         'caption': 'Three sides, but the shape doesn\'t close. What turn would bring the robot back '
                    'to its start mark, facing the way it began?',
         'notes': 'On the lesson page this is an animation: press Run, then move the Turn slider '
                  'and run it again until the shape closes. Let the wrong angles happen. Most '
                  'students leave the turn at 90 or try 60 first.'},

        {'kind': 'table', 'title': 'Find the turn that closes each shape', 'tag': 'Activity',
         'lead': 'Use the animation on the lesson page. Find the **smallest** turn that closes each '
                 'shape, and fill in the table.',
         'headers': ['Repeat', 'Smallest turn that closes it', 'Repeat x turn'],
         'rows': [['3', '____', '____'], ['4', '90', '360'], ['6', '____', '____']],
         'widths': [1, 2, 1.4], 'row_h': 0.75, 'size': 24,
         'notes': '15 minutes with the next three slides. The table: 3 and 120, 4 and 90, 6 and 60. '
                  'Someone may find that Repeat 5 also closes at 144. That turns all the way around '
                  'twice, which is why the table asks for the smallest turn.'},

        {'kind': 'bullets', 'title': 'Look for the rule',
         'bullets': [
             'What do you notice in the last column?',
             'Use it to **predict** the turn for 5 sides and for 8 sides',
             'Then check both in the animation',
         ],
         'notes': 'If the total doesn\'t click, have someone walk the triangle, turning at each '
                  'corner. They end up facing the way they started, so they\'ve turned all the way '
                  'around.'},

        {'kind': 'bullets', 'title': 'The rule',
         'bullets': [
             'The turns always add up to **360 degrees**',
             'To end up facing the way it started, the robot has to turn all the way around once',
             'The corners share that turn equally',
         ],
         'callout': '**Turn = 360 ÷ number of sides**',
         'tone': 'green',
         'notes': 'Show this after students have filled in the table and predicted 5 and 8 sides.'},

        {'kind': 'figure', 'title': 'The rule closes every shape',
         'figure': './decks/m1/fig/s1-2-closed-shapes.svg', 'still': True,
         'caption': '360 ÷ 3 = 120, 360 ÷ 5 = 72, 360 ÷ 8 = 45',
         'notes': 'On the lesson page, set the Repeat and Turn sliders to each pair and press Run.'},

        {'kind': 'check',
         'question': 'You want a shape with 12 equal sides. What turn do you need?',
         'options': ['12 degrees', '30 degrees', '90 degrees', '120 degrees'],
         'answer': 1,
         'explanation': '360 ÷ 12 = 30. Twelve turns of 30 degrees bring the robot all the way '
                        'around once.'},

        {'kind': 'check',
         'question': 'A classmate\'s triangle never closes. They used 60 degrees, because the '
                     'corners inside the triangle are 60. What went wrong?',
         'options': ['Triangles need four turns',
                     'The sides are too short',
                     'The robot turns through the outside of the corner, which is 120',
                     'Nothing: they should run it again'],
         'answer': 2,
         'explanation': 'At each corner the robot turns away from the way it was heading. Three '
                        'turns of 60 is only halfway around.'},

        {'kind': 'steps', 'title': 'Draw your shapes with the robot',
         'steps': [
             'Draw a **triangle**',
             'Draw a **hexagon** (6 sides) with 15 cm sides',
             '**Your choice:** pick a number of sides, work out the turn, predict what it will look '
             'like, and run it',
             '**Challenge:** in the animation, find a turn other than 72 that closes Repeat 5. What '
             'does it draw? Try it on the robot',
         ],
         'callout': '**You\'ve succeeded when** each shape closes to within a few centimeters',
         'tone': 'green',
         'notes': 'If shapes come out lopsided, the wheels are slipping: try Effort 0.3. Being '
                  'within 10% is a success.\nChallenge answer: 144 degrees draws a five-pointed '
                  'star.\nMore support: give the table filled in, and have them build each shape. '
                  'More challenge: two shapes from the same start, or a seven-sided shape.'},

        {'kind': 'check',
         'question': 'Your square works. You change only the 4 in the Repeat to 6. What does the '
                     'robot draw?',
         'options': ['A hexagon',
                     'A bigger square',
                     'The same square, going over two of its sides again',
                     'A shape that never closes'],
         'answer': 2,
         'explanation': 'The turn is still 90, so after four sides the square is finished, and the '
                        'last two passes drive over it again. A hexagon needs a turn of 60 too.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Manufacturing', 'CNC machines',
              'Cutting tools follow a shape by repeating small, exact moves.'),
             ('Making', '3D printers',
              'Each layer is a path that the printer repeats, hundreds of times.'),
             ('Art', 'Pen plotters',
              'Drawing robots turn loops of moves into maps, logos and signatures.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why is the Repeat version of the square better than the long one?',
             'How do you work out the turn for a shape with equal sides?',
             'Your shape doesn\'t close. What do you check first?',
         ],
         'next': 'several squares in one program, without copying the loop',
         'notes': 'Answers:\n1. It has one copy of the instructions, so it\'s shorter and easier to '
                  'change.\n2. 360 divided by the number of sides.\n3. The turn. Do all the turns '
                  'add up to 360?\nExit ticket: an octagon has 8 sides. What goes in the Repeat, '
                  'and what\'s the turn? (8 and 45.)'},
    ],
}
