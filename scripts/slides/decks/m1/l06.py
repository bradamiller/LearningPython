DECK = {
    'module': 1, 'lesson': 6,
    'doc': 'module-01-driving/lesson-06-curves-and-circles',
    'title': 'Curves and Circles',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Drive a curve with **Arcade**',
             'Explain what makes a circle bigger or smaller',
             'Tune two numbers until the robot drives the circle you want',
             'Plan a route from curves and straight lines, then build it one part at a time',
         ],
         'notes': '60 to 75 minutes. In Lesson 1-5 they drove a curve by giving each wheel its own '
                  'effort. Today they drive a circle of the size they want, then fly around the '
                  'Moon and back. Have ready: dry-erase markers, whiteboard panels, and the '
                  'printed Earth and Moon from the lesson page.'},

        # ---- Arcade
        {'kind': 'bullets', 'title': 'Two numbers for a curve: Arcade',
         'bullets': [
             'With Set effort, you worked out each wheel yourself',
             '**Arcade** works that out for you:',
             [
                 '**Straight** is how hard to push forward',
                 '**Turn** is how hard to bend',
             ],
         ],
         'split': 0.52,
         'figure': [{'name': 'arcade'}],
         'notes': 'Like Set effort, Arcade only starts the motors. Something has to stop them.'},

        {'kind': 'bullets', 'title': 'Predict: what will Turn do to each wheel?',
         'bullets': [
             'Straight is `0.5` and Turn is `0`, so both wheels get `0.5`',
             'Now raise Turn. What happens to the **left** wheel\'s effort? The **right** '
             'wheel\'s?',
             'What if Turn is a minus number?',
         ],
         'split': 0.52,
         'figure': './decks/m1/fig/s1-6-arcade-start.svg',
         'notes': 'On the lesson page this is an animation with two sliders. Have students move one '
                  'slider at a time and watch what each wheel gets.'},

        {'kind': 'figure', 'title': 'Turn makes one wheel push harder than the other',
         'figure': './decks/m1/fig/s1-6-arcade-turns.svg',
         'caption': 'Left = Straight - Turn.  Right = Straight + Turn.  A minus Turn bends the '
                    'other way.',
         'notes': 'Let students say the pattern before you read the caption. The robot curves '
                  'toward its slower wheel, as in Lesson 1-5. A wheel can\'t go past 1, so when '
                  'the numbers add up to more than that, both are shrunk to fit.'},

        {'kind': 'check',
         'question': 'Arcade is set to Straight 0.5 and Turn 0.2. Which wheel gets more effort?',
         'options': ['The left wheel', 'The right wheel', 'Both get 0.5', 'Both get 0.2'],
         'answer': 1,
         'explanation': 'Left gets 0.5 - 0.2 = 0.3 and right gets 0.5 + 0.2 = 0.7. The robot curves '
                        'toward its slower wheel, so a plus Turn curves left.'},

        # ---- Circle size
        {'kind': 'bullets', 'title': 'What sets the size of the circle?',
         'tag': 'Try it',
         'bullets': [
             'Leave the two numbers alone and the robot keeps curving until it has driven a circle',
             'On the lesson page, match all three dashed circles',
             'Then find a **second** pair of numbers for one of them',
         ],
         'split': 0.52,
         'figure': './decks/m1/fig/s1-6-circles-start.svg',
         'notes': 'On the lesson page this is an animation: two sliders, and a list of the circles '
                  'made so far, biggest first. The second pair is the important part. Don\'t give '
                  'away the rule.'},

        {'kind': 'figure', 'title': 'How big Straight is compared with Turn',
         'tag': 'Check',
         'figure': './decks/m1/fig/s1-6-circles-size.svg',
         'caption': '0.4 and 0.2 drive the same circle as 0.6 and 0.3: Straight is twice Turn both '
                    'times. More Turn for the same Straight makes a smaller circle.',
         'notes': 'Ask what is different about the first two. (The second one just gets around '
                  'faster.) Then compare the last two: same Straight, less Turn, bigger circle.'},

        {'kind': 'check',
         'question': 'Your circle is too big for the whiteboard. Which change makes it smaller?',
         'options': ['Raise Turn and leave Straight alone', 'Raise Straight and leave Turn alone',
                     'Double both numbers', 'Lower Turn and leave Straight alone'],
         'answer': 0,
         'explanation': 'More bend for the same forward push gives a tighter circle. Doubling both '
                        'keeps the circle the same size.'},

        # ---- Activity: circles
        {'kind': 'steps', 'title': 'Activity · Drive in circles with Arcade',
         'lead': 'Put a dry-erase marker in the marker holder and drive on a whiteboard panel.',
         'steps': [
             '**Drive one circle.** Wait for the button, Arcade, then Sleep to keep the motors '
             'running. Pick a Straight and a Turn that you think will drive a circle **12 to 18 '
             'inches** (30 to 45 cm) across. Run it and measure.',
             '**Make it fit.** Your real robot won\'t match the animation exactly. Change **one** '
             'number at a time until the circle is between 12 and 18 inches across.\n'
             'My circle:  Straight ______   Turn ______',
         ],
         'notes': 'At Straight 0.5, a Turn of about 0.2 is a fair first guess, but it changes with '
                  'battery, floor and tires. If a group is stuck, ask which way to move the '
                  'number, not which number to use. A marker pushed down too hard drags and '
                  'changes the circle.'},

        {'kind': 'bullets', 'title': 'Time a half circle',
         'tag': 'Step 3',
         'bullets': [
             'Keep your Straight and Turn. Change only the **Sleep**',
             'Stop when the robot faces the **opposite** way from how it started',
             'My half circle takes ______ seconds',
         ],
         'callout': 'Done when the circle is 12 to 18 inches across, the robot stops facing '
                    'backward three times in a row, and you have all three numbers written down',
         'tone': 'green',
         'notes': 'Judge half a circle, not a whole one. "Is it pointing backward?" can be seen. '
                  '"Is it back where it started?" is a guess. Start against a tape line. Watch for '
                  'a Sleep left at 1 second, which stops the robot partway round. Compare two '
                  'groups: the same numbers give different circles on different robots. That is '
                  'effort and speed again.'},

        # ---- Activity: Earth - Moon - Earth
        {'kind': 'bullets', 'title': 'Activity · Earth – Moon – Earth',
         'bullets': [
             'Fly around the **Moon**',
             'Cross to the **Earth**',
             'Fly around the Earth **the other way**',
             'Cross back to where you started',
         ],
         'split': 0.45,
         'figure': '/img/lesson-06/earth-moon-cutouts.svg',
         'crop': (0.08, 0.36, 0.92, 0.70),
         'callout': 'Put their centers about 1.5 times your circle\'s width apart (a 14 inch circle: '
                    '21 inches)',
         'tone': 'teal',
         'notes': 'The printable is linked on the lesson page. Cut the two out and tape them to the '
                  'whiteboard panel. With 12 to 18 inch circles the whole path fits in about 1 m '
                  'by 0.5 m. No panel or cutouts? Two sticky notes on the floor work, judged by '
                  'eye. The bodies aren\'t to scale: the real Moon is about a quarter of Earth\'s '
                  'width, and about thirty Earths would fit between them.'},

        {'kind': 'steps', 'title': 'Draw the route',
         'tag': 'Step 1',
         'lead': 'On paper, before you touch a block:',
         'steps': [
             'Draw the Earth, the Moon and the robot\'s whole path between and around them',
             'Mark which parts are curved and which are straight',
             'Show which way the robot bends around each one',
         ],
         'notes': 'Worth the time. Without a drawing, students change four numbers at once and '
                  'can\'t tell which one is wrong. The next slide flies the mission, so check the '
                  'drawings first.'},

        {'kind': 'figure', 'title': 'The mission flown',
         'tag': 'Check',
         'figure': './decks/m1/fig/s1-6-mission.svg',
         'caption': 'The robot bends one way around the Moon and the other way around the Earth.',
         'notes': 'Show this after they have drawn their own route. It bends right around the Moon '
                  'and left around the Earth. On the lesson page it is an animation inside a '
                  'reveal box.'},

        {'kind': 'bullets', 'title': 'Plan the blocks',
         'tag': 'Step 2',
         'bullets': [
             'Next to each part of your drawing, write the **block** that drives it and its '
             '**numbers**',
             'You already know some of the numbers. Which ones?',
             'How much of a full circle does the robot drive around each body?',
             'How long will that take?',
         ],
         'notes': 'They have three numbers from the last activity: Straight, Turn and the time for '
                  'half a circle. The crossing distance they measure.'},

        {'kind': 'table', 'title': 'Check your plan',
         'tag': 'Step 2',
         'headers': ['Part', 'Block', 'Numbers'],
         'widths': [1.4, 1.5, 2.4],
         'rows': [
             ['Around the Moon', 'Arcade, then Sleep', 'your Straight and Turn'],
             ['Across', 'Straight', 'the distance you measure'],
             ['Around the Earth', 'Arcade, then Sleep', 'the same, with a minus sign on Turn'],
             ['Back across', 'Straight', 'the same distance'],
         ],
         'row_h': 0.72, 'size': 22,
         'callout': 'Each loop is about three-quarters of a circle. Start with a Sleep of **1.5 times** '
                    'your time for half a circle.',
         'tone': 'teal',
         'notes': 'If a robot\'s circle bends left, it will go around the Moon to the left. That is '
                  'fine. What matters is that the two loops bend opposite ways.'},

        {'kind': 'bullets', 'title': 'Fly it, then fix it',
         'tag': 'Step 3',
         'lead': 'Build one part at a time and run it after each part. Fix the **first** thing that '
                 'goes wrong.',
         'lead_h': 1.0,
         'bullets': [
             '**Leaves the Moon pointing the wrong way:** change that Sleep',
             '**Points at the Earth but stops short or runs past:** change the Straight distance',
             '**One loop is bigger than the other:** check that only the sign of Turn is different',
         ],
         'callout': 'Done when the marker line goes around both, the loops bend opposite ways, and '
                    'the robot ends close to where it started',
         'tone': 'green',
         'notes': 'The first flight rarely closes. Two robots with the same numbers fly different '
                  'missions. The loops are timed because the robot can\'t sense where it is yet, '
                  'and Module 2 fixes that.'},

        {'kind': 'bullets', 'title': 'Challenge',
         'bullets': [
             'Move the Earth and Moon farther apart',
             'Keep your circles the same size',
             'Which numbers have to change?',
         ],
         'split': 0.42,
         'figure': './decks/m1/fig/s1-6-mission.svg',
         'notes': 'For groups that finish early. Answer: the crossing distances change, and so does '
                  'the time around each loop, because the angle of the crossing changes. Straight '
                  'and Turn stay the same.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Space', 'Apollo 13', 'Its path around the Moon and home was a figure eight, just '
                                    'like your mission.'),
             ('Games', 'Arcade sticks', 'One stick, two directions: forward and turn. That\'s '
                                        'where the block gets its name.'),
             ('Roads', 'Highway ramps', 'A ramp\'s curve is planned for one speed, so drivers can '
                                        'hold the wheel still all the way around.'),
         ],
         'notes': 'Apollo 13 looped behind the Moon and let its gravity bend the spacecraft back '
                  'toward Earth.'},

        {'kind': 'wrapup',
         'questions': [
             'What does each of Arcade\'s two numbers do?',
             'You have a circle you like. How do you drive a smaller one?',
             'How can you drive the same circle faster?',
         ],
         'next': 'Lesson 1-7, Blockly Challenges',
         'notes': 'Answers: 1. Straight pushes the robot forward, and Turn makes one wheel push '
                  'harder than the other. 2. Raise Turn, or lower Straight. 3. Make both numbers '
                  'bigger by the same factor, like doubling them. Exit ticket: Arcade is set to '
                  'Straight 0.6 and Turn 0.3. Write another pair that drives the same circle. (Any '
                  'pair where Straight is twice Turn, like 0.4 and 0.2.)'},
    ],
}
