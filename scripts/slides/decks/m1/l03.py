MAIN = [{'name': 'wait_for_button_press'}, {'name': 'call_square'}, {'name': 'straight_cm30'},
        {'name': 'call_square'}, {'name': 'straight_cm30'}, {'name': 'call_square'}]
SQUARE = [{'name': 'function_def_square', 'children': [
    {'name': 'repeat_4', 'children': [{'name': 'straight'}, {'name': 'turn'}]}]}]

DECK = {
    'module': 1, 'lesson': 3,
    'doc': 'module-01-driving/lesson-03-introduction-to-functions',
    'title': 'Introduction to Functions',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what a function is and why you\'d make one',
             'Make your own block in Blockly and use it in a program',
             'Tell the difference between defining a function and calling it',
         ],
         'notes': '50 to 60 minutes, Blockly. Students make a new block that draws a square, then '
                  'use it three times.'},

        {'kind': 'bullets', 'title': 'Three squares in a row', 'tag': 'With a partner',
         'lead': '**The job:** draw a square, drive forward 30 cm, draw another, drive forward '
                 '30 cm, and draw a third.',
         'lead_h': 1.2,
         'bullets': [
             'How many blocks would that take with the blocks you know?',
             'Now the squares should be 15 cm wide instead of 20. How many numbers do you have to '
             'change?',
             'What happens if you miss one?',
         ],
         'notes': 'Hook, 10 minutes with the next slide. Let them count and complain. "It\'s '
                  'long" and "it\'s easy to miss one" are the two reasons functions exist, and '
                  'students get there without help.'},

        {'kind': 'bullets', 'title': 'Compare your answers',
         'bullets': [
             '**12 blocks:**',
             ['3 squares, each a Repeat, a Straight and a Turn', '2 moves between them',
              '1 Wait for button press'],
             '**3 numbers** to change, one in each square',
             'Miss one, and one square is the wrong size',
         ],
         'notes': 'Show this after partners have counted.'},

        {'kind': 'bullets', 'title': 'One block that draws a square',
         'bullets': [
             'This program has a block called **square**',
             'Nobody at XRP Code made it',
             'It\'s a **function**: a set of blocks with a name',
             '**Predict:** what do you think is inside it?',
         ],
         'split': 0.52,
         'figure': MAIN,
         'notes': 'Take answers before you run it. On the lesson page this is an animation: press '
                  'Run with the function hidden first.'},

        {'kind': 'bullets', 'title': 'What the program draws',
         'bullets': [
             'Three squares in a row',
             'Now what do you think is inside **square**?',
         ],
         'split': 0.4,
         'figure': './decks/m1/fig/s1-3-three-squares.svg',
         'notes': 'On the lesson page, choose Show it after this to see the function.'},

        {'kind': 'bullets', 'title': 'Inside square',
         'bullets': [
             'Run it with the function showing. Which blocks light up, and when?',
             'Change the size. How many places did you have to change?',
         ],
         'split': 0.45,
         'figure': SQUARE,
         'notes': 'On the lesson page: choose Show it, press Run and watch which blocks light up. '
                  'Then change Straight inside square to 10 or 15 cm and run it again.'},

        {'kind': 'bullets', 'title': 'What did you see?',
         'bullets': [
             'At each **square** block, the program goes to the function',
             'It runs everything inside',
             'Then it comes back to the next block',
             'You changed the size in **one** place, and all three squares changed',
         ],
         'split': 0.5,
         'figure': './decks/m1/fig/s1-3-three-small-squares.svg',
         'notes': 'The picture is the same program with 10 cm inside square.'},

        {'kind': 'bullets', 'title': 'Defining and calling',
         'bullets': [
             '**Defining** the function is building it: the **to square** block and everything '
             'inside',
             '**Calling** the function is using it: each **square** block in the main program',
         ],
         'split': 0.45,
         'figure': SQUARE + [{'name': 'call_square', 'note': 'a call'}],
         'notes': 'Point at the two parts while you say the two words. The definition is on top, '
                  'and one call is under it.'},

        {'kind': 'figure', 'title': 'Three copies, or one function',
         'figure': '/img/lesson-03/copy-paste-vs-function.svg',
         'caption': 'Left: three copies of the loop. Right: one function, used three times.',
         'notes': 'This is under "Compare your answers" on the lesson page. It comes later here because '
                  'it shows what is inside square. The animation loops. The plan changes from 30 cm squares to 40 cm squares. On the '
                  'left the number has to change in every copy, and the third is missed. On the '
                  'right it changes once. Ask what each robot draws now.'},

        {'kind': 'check',
         'question': 'You build the to square block with a loop inside, and nothing else except Wait '
                     'for button press. What happens when you press the button?',
         'options': ['The robot draws one square',
                     'The robot draws squares until you stop it',
                     'Nothing: the function is defined but never called',
                     'XRP Code shows an error'],
         'answer': 2,
         'explanation': 'Defining a function only says what it does. The robot moves when the '
                        'program calls it.'},

        {'kind': 'check',
         'question': 'A function called zigzag has 2 Straight blocks in it. The program calls it 3 '
                     'times, then drives Straight once more. How many times does the robot drive '
                     'straight?',
         'options': ['3', '4', '6', '7'],
         'answer': 3,
         'explanation': 'Each call drives straight twice, and 3 x 2 = 6. One more makes 7.'},

        {'kind': 'bullets', 'title': 'Step 1 · Say it in words', 'tag': 'Activity',
         'bullets': [
             'On paper, write one or two sentences that say what your `square` function does',
             'If you can\'t say it in words, you aren\'t ready to build it',
         ],
         'notes': 'No blocks until the sentence is on paper.'},

        {'kind': 'steps', 'title': 'Step 2 · Define square',
         'steps': [
             'Open the **Functions** category and drag out the block that says **to do something**',
             'Click its name and change it to `square`',
             'Move your square loop from Lesson 1-2 inside it',
         ],
         'notes': 'If a student\'s call block says "do something", they never renamed the '
                  'definition.'},

        {'kind': 'bullets', 'title': 'Two blocks look almost the same',
         'bullets': [
             'Take the one with **no return** socket at the bottom',
             'The other one hands back a value',
             'Its call block is rounded, so it won\'t snap into your program',
         ],
         'split': 0.5,
         'figure': [{'name': 'function_def', 'note': 'take this one'},
                    {'name': 'funct_def_with_return', 'note': 'not this one'}],
         'notes': 'A few students grab the return block every year. If so, delete the definition '
                  'and start again with the plain one. The blocks inside can be dragged out and '
                  'used again. Lesson 1-11 uses functions that return a value.'},

        {'kind': 'bullets', 'title': 'Step 3 · Call it', 'tag': 'Activity',
         'bullets': [
             'Open **Functions** again. There\'s a new block named **square**',
             'Use it to draw three squares in a row, with a 30 cm drive between them',
         ],
         'callout': '**You\'ve succeeded when** the robot draws all three and your program has only '
                    'one Repeat block in it',
         'tone': 'green',
         'notes': 'Some students define again instead of calling: they drag out a second "to do '
                  'something" block. Point them to the ready-made square block in the Functions '
                  'category.\nMore support: give them a program with square already defined, and '
                  'have them add the calls.'},

        {'kind': 'bullets', 'title': 'Step 4 · Make a second function', 'tag': 'Activity',
         'bullets': [
             'Make a function called `triangle`',
             'Write its sentence first, and work out the turn',
             'Then draw a pattern that uses both of your new blocks',
         ],
         'notes': 'Triangle: Repeat 3, turn 120.\nMore challenge: a third function that calls the '
                  'other two, like a house.'},

        {'kind': 'check',
         'question': 'Your square call block came out rounded and won\'t snap into the program. What '
                     'happened?',
         'options': ['You used the definition block with a return socket',
                     'The function is empty',
                     'You have to press RUN first',
                     'Calls only fit inside a Repeat'],
         'answer': 0,
         'explanation': 'A function that returns a value makes a rounded block, which only fits '
                        'where a number goes. Build it again with the plain block.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Apps', 'Buttons', 'An app defines a button once and uses it on every screen.'),
             ('Games', 'Making enemies',
              'One "make an enemy" function, called again and again, fills a level.'),
             ('Robotics', 'Skills',
              'Big robots have functions like "pick up" and "drive to", called in different '
              'orders.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Give two reasons to put a set of blocks in a function.',
             'What\'s the difference between defining a function and calling it?',
             'Which of the two makes the robot move?',
         ],
         'next': 'let each call choose its own size',
         'notes': 'Answers:\n1. The program is shorter, and you can change it in one place.\n'
                  '2. Defining says what it does. Calling runs it.\n3. Calling.\n'
                  'Exit ticket: square drives 4 sides and you call it 3 times. How many sides does '
                  'the robot drive? (12.)'},
    ],
}
