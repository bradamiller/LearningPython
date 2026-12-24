SQUARE = [{'name': 'function_def_square', 'children': [
    {'name': 'repeat_4', 'children': [{'name': 'straight'}, {'name': 'turn'}]}]}]

DECK = {
    'module': 1, 'lesson': 4,
    'doc': 'module-01-driving/lesson-04-parameters-and-polygons',
    'title': 'Parameters and Polygons',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Add a parameter to a function and use its value inside',
             'Call one function with different values',
             'Have a function work out a number for itself',
             'Test a function with several values and predict each result',
         ],
         'notes': '75 to 90 minutes, Blockly, so it runs longer than one period. A good place to '
                  'stop is after the first activity (the "Check your square function" slide).'},

        {'kind': 'bullets', 'title': 'One function, three sizes',
         'bullets': [
             'Your `square` function always draws the same size',
             'You need a 20 cm square, a 35 cm square and a 60 cm square',
             'How would you do it with what you know so far?',
             'What don\'t you like about that?',
         ],
         'notes': 'Hook, 5 to 10 minutes. Students will offer three functions: square_small, '
                  'square_medium, square_big. Ask how many they\'d need for every size from 10 to '
                  '60.'},

        {'kind': 'bullets', 'title': 'A block with a slot for a number',
         'bullets': [
             'This `square` block has a slot for a number',
             'What will change from call to call?',
             'What will stay the same?',
         ],
         'split': 0.55,
         'figure': [{'name': 'call_square_20'}, {'name': 'call_square_35'},
                    {'name': 'call_square_60'}],
         'notes': 'Take predictions, then show the next slide or press the three calls in the '
                  'animation on the lesson page.'},

        {'kind': 'figure', 'title': 'Three calls, three squares',
         'figure': '/img/lesson-04/square-sim-still.svg', 'still': True,
         'caption': 'The side length changes. The four sides and the 90 degree turns stay the same.',
         'notes': 'On the lesson page this is an animation: press each call and watch the robot '
                  'drive it.'},

        {'kind': 'bullets', 'title': 'Parameter and argument',
         'bullets': [
             'The slot is called a **parameter**',
             ['Here it\'s named `side_length`'],
             'The value you put in it is an **argument**',
             ['Here it\'s `20`'],
         ],
         'split': 0.5,
         'figure': [{'name': 'call_square_20'}],
         'notes': 'Point at the name, then at the number, while you say the two words.'},

        {'kind': 'bullets', 'title': 'Which number comes from the slot?',
         'bullets': [
             'Your `square` function has a Straight block and a Turn block inside',
             '**Think about it:** which number in there has to come from the slot?',
         ],
         'split': 0.45,
         'figure': SQUARE,
         'notes': 'The cm number in the Straight block. Let students say it, and say why the 90 and '
                  'the 4 stay as they are.'},

        {'kind': 'check',
         'question': 'A program calls wave (times: 5). Which part is the argument?',
         'options': ['wave', 'times', '5', 'The whole block'],
         'answer': 2,
         'explanation': 'times is the parameter, the name of the slot. 5 is the argument, the value '
                        'in it for this call.'},

        {'kind': 'bullets', 'title': 'Give square a side length', 'tag': 'Activity',
         'bullets': [
             'There are two parts:',
             ['**Add** the parameter', 'Then **use** it'],
             'They happen in different places, so it\'s easy to do one and forget the other',
         ],
         'notes': 'If all of a student\'s squares come out the same size, they added the parameter '
                  'and never used it.'},

        {'kind': 'bullets', 'title': 'Step 1 · Add the parameter', 'tag': 'Activity',
         'bullets': [
             'Click the small blue **gear** on your `to square` block. A bubble opens',
             'Drag **input name: x** into the **inputs** block. Your function grows a row that says '
             '**with: x**',
             'Click the `x`, type `side_length`, and press Enter',
             'Click the gear again to close the bubble',
         ],
         'split': 0.5,
         'figure': '/img/lesson-04/mutator-bubble.jpg',
         'callout': 'Snap the input inside the inputs block, not beside it',
         'tone': 'orange',
         'notes': 'Show the gear once, live and slowly. Nobody finds it alone. Students expect a '
                  'menu, and instead they drag a block inside another block in a small bubble. If '
                  'the function has no "with:" row, the input is beside the inputs block instead of '
                  'inside it.'},

        {'kind': 'bullets', 'title': 'Step 2 · Use it inside the function', 'tag': 'Activity',
         'bullets': [
             'Open the **Variables** category',
             'There\'s a new rounded block named **side_length**',
             'Drag it to the place in your function where the number should come from the slot',
         ],
         'split': 0.5,
         'figure': '/img/lesson-04/variables-palette.jpg',
         'callout': 'XRP Code made this block when you added the parameter',
         'tone': 'teal',
         'notes': 'Some students drop side_length in the main program. It only means something '
                  'inside the function.'},

        {'kind': 'bullets', 'title': 'Step 3 · Call it with three sizes', 'tag': 'Activity',
         'bullets': [
             'Your **square** call block has a socket now',
             'Draw a 20 cm square, a 35 cm square and one more size that you choose',
             'All three the same size? Look at the Straight block in your function. What\'s in its '
             '**cm** slot?',
         ],
         'callout': '**You\'ve succeeded when** one function draws three squares of three different '
                    'sizes',
         'tone': 'green',
         'notes': 'Show the next slide after theirs runs.'},

        {'kind': 'figure', 'title': 'Check your square function',
         'figure': '/img/blocks/programs/square-function.png',
         'caption': 'The **cm** slot holds `side_length` instead of a number. This call passes 35.',
         'notes': 'For students to compare with their own, after it runs. This is a good place to '
                  'stop for the day.'},

        {'kind': 'video', 'title': 'Stuck on the clicks? Watch the whole build',
         'video': '/videos/l4-square-parameter.mp4',
         'poster_at': 50,
         'caption': 'Building square with side_length, start to finish. A minute and a half, no '
                    'sound.',
         'notes': 'Have students try the steps first. Pause it wherever you want to talk. Skip it if '
                  'nobody is stuck.'},

        {'kind': 'figure', 'title': 'Which numbers change from shape to shape?',
         'figure': './decks/m1/fig/s1-4-three-loops.png',
         'caption': 'You already have these loops. Which numbers are different?',
         'notes': 'The number of repeats, the cm and the turn. Effort stays the same. The hexagon '
                  'has 15 cm sides, as in Lesson 1-2.'},

        {'kind': 'bullets', 'title': 'One function for all of them',
         'bullets': [
             'This function draws all of those shapes',
             'Its call has two slots: `sides` and `side_length`',
             '**Predict:** what will this call draw?',
         ],
         'split': 0.55,
         'figure': [{'name': 'call_polygon_4_30'}],
         'notes': 'On the lesson page this is an animation: press a call, or move the two sliders '
                  'and press Run.'},

        {'kind': 'figure', 'title': 'Two calls to the same function',
         'figure': './decks/m1/fig/s1-4-polygon-two-calls.svg', 'still': True,
         'caption': 'Nobody told the function how far to turn. How could it know?',
         'notes': 'Talk it over before the next slide.'},

        {'kind': 'bullets', 'title': 'How does it know?',
         'bullets': [
             'The turn depends on the number of sides',
             'You found the rule in Lesson 1-2: 360 divided by the number of sides',
             'The function already has `sides`, so it can do that division itself',
         ],
         'notes': 'This is why the call has two slots and not three.'},

        {'kind': 'check',
         'question': 'A function is defined as rectangle (length, width). Do rectangle (50, 30) and '
                     'rectangle (30, 50) do the same thing?',
         'options': ['Yes, the numbers are the same',
                     'No, the first number always goes to length',
                     'Yes, the bigger number always goes to length',
                     'No, one of them is an error'],
         'answer': 1,
         'explanation': 'Arguments fill the slots in order. One call drives 50 first, and the other '
                        'drives 30 first.'},

        {'kind': 'bullets', 'title': 'Step 1 · Plan the polygon function', 'tag': 'Activity',
         'lead': 'A **polygon** is a closed shape with straight sides.',
         'lead_h': 0.8,
         'bullets': ['Finish this sentence on paper:'],
         'callout': '"polygon, with sides and side_length: repeat ____ times: drive ____, then turn '
                    '____."',
         'tone': 'teal',
         'notes': '35 to 40 minutes for the whole activity. The blanks: sides, side_length, and 360 '
                  'divided by sides.'},

        {'kind': 'bullets', 'title': 'Step 2 · Build it', 'tag': 'Activity',
         'bullets': [
             'Start a new function named `polygon`',
             'Give it two parameters, `sides` and `side_length`',
             'To do the division, use this block from the **Math** category',
         ],
         'split': 0.55,
         'figure': [{'name': 'arithmetic_op'}],
         'notes': 'The division is the only new move: drag the Math block into the Turn\'s Deg slot, '
                  'set it to ÷, put 360 on the left and the sides variable on the right.\nMore '
                  'support: give them the Repeat with sides already in it.'},

        {'kind': 'bullets', 'title': 'Step 3 · Test it', 'tag': 'Activity',
         'bullets': [
             'Call `polygon (4, 20)` first. You know what a square should look like',
             'Then write down what you expect from each of these **before** you run it:',
             ['`polygon (3, 30)`', '`polygon (6, 20)`', '`polygon (8, 15)`'],
         ],
         'split': 0.5,
         'figure': [{'name': 'call_polygon_3_30'}, {'name': 'call_polygon_6_20'},
                    {'name': 'call_polygon_8_15'}],
         'callout': '**You\'ve succeeded when** all three shapes close, and you never typed a turn '
                    'angle',
         'tone': 'green',
         'notes': 'Insist on written predictions. If a shape doesn\'t close, check the math first, '
                  'then wheel slip.'},

        {'kind': 'figure', 'title': 'Check your polygon function',
         'figure': '/img/blocks/programs/polygon-function.png',
         'caption': '`sides` is used twice: for the number of repeats and to work out the turn.',
         'notes': 'Show this after theirs runs.'},

        {'kind': 'figure', 'title': 'Check your predictions',
         'figure': './decks/m1/fig/s1-4-polygon-tests.svg', 'still': True,
         'caption': 'The three calls draw a triangle, a hexagon and an octagon.',
         'notes': 'Each call can also be run in the animation on the lesson page.'},

        {'kind': 'steps', 'title': 'Step 4 · Go further',
         'steps': [
             'Try 10, 12 and 20 sides in the animation. What does the shape get closer to?',
             '**Challenge:** draw a pentagon, turn 72 degrees, and draw it again. Keep going. How '
             'many pentagons until the robot is back where it started?',
         ],
         'size': 26,
         'notes': 'More sides gets closer to a circle. Challenge: five pentagons, because 5 x 72 is '
                  '360.\nMore challenge: a star function, or a third parameter for effort.'},

        {'kind': 'check',
         'question': 'Which call draws the bigger shape?',
         'options': ['polygon (8, 15)', 'polygon (3, 30)', 'They have the same distance around',
                     'You can\'t tell without the turn angle'],
         'answer': 0,
         'explanation': 'The first drives 8 x 15 = 120 cm around, and the second drives 3 x 30 = '
                        '90 cm.'},

        {'kind': 'check',
         'question': 'A student\'s polygon function uses 90 in the Turn block instead of 360 ÷ '
                     'sides. Which test would NOT show the mistake?',
         'options': ['polygon (3, 20)', 'polygon (4, 20)', 'polygon (6, 20)', 'polygon (8, 15)'],
         'answer': 1,
         'explanation': '90 happens to be right for a square, so that test passes. That\'s why you '
                        'test a function with more than one shape.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Printing', 'The print window',
              'Copies, paper size and color are arguments. One print function handles them all.'),
             ('Games', 'Difficulty',
              'Easy and hard are different values for the same game code.'),
             ('Design', 'Parts in every size',
              'Engineers draw a bolt once, with parameters, and make every size from it.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What does a parameter let one function do?',
             '`polygon` uses `sides` in two places. What are they?',
             'Why test a function with more than one set of values?',
         ],
         'next': 'what\'s underneath Straight and Turn: the two motors',
         'notes': 'Answers:\n1. Do the same job with a different value each time it\'s called.\n'
                  '2. The number of repeats, and the turn angle.\n3. One test can pass by luck, like '
                  'a 90-degree turn in a square.\nExit ticket: what turn does polygon (9, 10) use, '
                  'and how far does it drive in all? (40 degrees and 90 cm.)'},
    ],
}
