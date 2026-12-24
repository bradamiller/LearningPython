"""Module 5, Lesson 5-1 · Finding the Path by Hand.

A question slide, then a slide with the answer. Grids: scripts/figures/stills/m5a.js.
"""

FIG = './decks/m5/fig/'


def side(title, tag, bullets, figure, notes=None, **more):
    """Text on the left, a grid on the right."""
    return {'kind': 'bullets', 'title': title, 'tag': tag, 'bullets': bullets,
            'figure': FIG + figure, 'split': 0.5, 'size': 28, 'notes': notes, **more}


DECK = {
    'module': 5, 'lesson': 1,
    'doc': 'module-05-pathfinding/lesson-01-finding-the-path-by-hand',
    'title': 'Finding the Path by Hand',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what a planner has to know about every intersection to find the shortest path',
             'Number a grid around blocked intersections, so that a robot can find a shortest path',
             'Follow the numbers from the start to the destination, and write down the path',
             'Number a grid one intersection at a time, the way a computer does',
         ],
         'notes': '65 to 80 minutes, about two periods, no coding. A natural break is after the wave: '
                  'day one is the walk, the numbers and the wave, and day two is the computer\'s way '
                  'and the worksheet. Short on time? Keep the step-by-step animation and the '
                  'worksheet. Words to keep for later: graph, node and dictionary come in Lesson '
                  '5-2.'},

        {'kind': 'bullets', 'title': 'A computer can\'t look',
         'bullets': [
             'You can look at a grid and **see** a way around a blocked intersection',
             'A computer can\'t look',
             'Today you work out **what it needs to know**',
             'Then you find a path exactly the way a computer does',
         ],
         'callout': 'In Lesson 5-3 you\'ll turn those steps into Python',
         'tone': 'teal', 'size': 30},

        # --- Around one blocked intersection ---
        {'kind': 'figure', 'title': 'Around one blocked intersection',
         'figure': '/img/lesson-m5-01/detour-xy.svg', 'crop': (0.06, 0.12, 0.52, 1),
         'caption': 'The robot can\'t stop on a blocked intersection or drive through it. Trace a way '
                    'from S to D with your finger, and count the steps.',
         'notes': 'The red arrow is Manhattan, trying to go straight across. Take answers from the '
                  'room before the next slide.'},

        {'kind': 'bullets', 'title': 'Check your route',
         'bullets': [
             'The shortest way takes **4 steps**. One is (0, 1), (1, 1), (2, 1), (2, 0).',
             'With nothing blocked it would take 2',
             'That number, the steps across plus the steps up or down, is the '
             '**Manhattan distance**',
         ],
         'callout': 'A blocked intersection can make the trip longer, but never shorter',
         'tone': 'green', 'size': 30},

        {'kind': 'bullets', 'title': 'Plan first, then drive',
         'bullets': [
             'For now we know where every blocked intersection is **before the robot moves**, the way '
             'a map shows a closed road',
             'So the planner works out the whole path first, and then the robot drives it',
         ],
         'callout': 'In Lesson 5-5 the robot starts to find boxes on its own',
         'tone': 'teal', 'size': 30,
         'notes': 'If a student asks what happens when the robot meets a box on the way: it adds the '
                  'box to the map and works out the numbers again, in Lesson 5-5.'},

        # --- What does the planner need to know? ---
        side('What does the planner need to know?', 'Discuss', [
            'Now there\'s a **wall** between S and D',
            'You can see the whole wall. The robot can\'t.',
            'Try it from the robot\'s seat: only the four intersections next to it show',
            'Arrow keys turn and drive',
        ], 's5-1-wall.svg',
            'About 10 minutes. Open the robot\'s-eye view from the link on the lesson page. Keep Show '
            'distances off and the mini-map closed. Let a student drive from S. At each intersection, '
            'ask which neighbor to choose and why. Nothing on the screen can tell them. Its Map menu '
            'also has a dead end and a long wall.'),

        side('Question', 'Discuss', [
            'At every intersection you have to choose one neighbor',
            '"Go toward D" drives you into the wall',
            'What **one number** about each neighbor would always tell you which one to choose?',
        ], 's5-1-wall.svg',
            'Students first say "go toward D." Point at the wall. Then ask what one number would '
            'settle it.'),

        side('Answer', 'Discuss', [
            '**How many steps it is from D**',
            'Then you always choose the neighbor that\'s closest',
        ], 's5-1-wall.svg',
            'Now press Show distances in the robot\'s-eye view, and drive again.'),

        # --- Activity · Walk to D ---
        side('Walk to D', 'Activity', [
            'Here every intersection shows its steps to D',
            'Get from S to D in as **few steps** as you can',
            'Then find a **second way** that\'s just as short',
        ], 's5-1-walk-start.svg',
            'On the lesson page this is an animation: click the neighbor to step to. The list of '
            'intersections builds up under the grid.'),

        side('Walk to D: questions', 'Activity', [
            '1. How did you choose each step?',
            '2. When did you stop?',
            '3. Did you have to look at the wall?',
        ], 's5-1-walk-start.svg'),

        {'kind': 'bullets', 'title': 'Check your answers', 'tag': 'Activity',
         'bullets': [
             'Always step to a neighbor whose number is **one less**',
             'Stop at 0, which is D',
             'The numbers were enough. No need to look at the wall.',
         ],
         'figure': FIG + 's5-1-walk-two.svg', 'split': 0.36, 'size': 26,
         'callout': 'We call this **walking downhill**', 'tone': 'green',
         'notes': 'There\'s always a neighbor one less, because the shortest way to D has to start '
                  'with some neighbor. At (2, 2), two neighbors are both one less. Either one is '
                  'right, so there can be more than one shortest path.'},

        {'kind': 'code', 'title': 'The path', 'tag': 'Activity',
         'lead': 'The intersections you drove to, in order, are the path, just as in Module 4. The '
                 'second way is:',
         'lead_h': 1.0,
         'code': '[(0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0)]',
         'code_size': 24,
         'callout': 'It leaves out the start, because the robot is already there. So its **length** '
                    'is the number of steps: 7.',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'You\'re walking downhill, and you\'re on a 4. The open neighbors are 3, 3 and 5. '
                     'Where can you step?',
         'options': ['To either 3',
                     'Only to the first 3 you check',
                     'To the 5, because it is further away',
                     'Nowhere. Two 3s means there is no path'],
         'answer': 0,
         'explanation': 'Both 3s lead to D in three more steps. They\'re two shortest paths, and both '
                        'are right.'},

        # --- Activity · Write the numbers yourself ---
        side('Write the numbers yourself', 'Activity', [
            'A path is easy once every intersection has its number',
            'Now **you** make the numbers',
            'Start at D, with 0, and work outward: the 1s, then the 2s',
        ], 's5-1-number-0.svg',
            '15 minutes. On the lesson page this is an animation: choose No walls, and click every '
            'intersection that is one step from D, then two. Stop the class when the 2s are written. '
            'More support: draw the grid on the board, and have the class write one number at a time.',
            callout='When you\'ve written the 2s, **stop**', tone='orange'),

        side('How did you find the 2s?', 'Activity', [
            'Say your rule **out loud**',
            'Then use it for the 3s, and finish the grid',
        ], 's5-1-number-2.svg',
            'The goal is that students say the rule. Keep asking "How did you find them?" until '
            'someone says "I looked at the neighbors of the 1s." Write the rule on the board. Someone '
            'may want to put a 2 on D, by going out and back. Ask: "Do we learn anything? We already '
            'know it\'s 0."'),

        {'kind': 'bullets', 'title': 'Two more grids', 'tag': 'Activity',
         'bullets': [
             'Do blocked intersections need a rule of their own?',
             'How do you know that nobody can find a **smaller** number for S?',
             'What happens when S is walled in?',
         ],
         'figure': FIG + 's5-1-number-more.svg', 'split': 0.38, 'size': 28,
         'notes': 'In the animation, choose A wall, then Walled in.'},

        side('Check your rule', 'Activity', [
            '**Every neighbor of a 2 that has no number yet gets a 3**',
            'It works the same way for every other number',
        ], 's5-1-number-done.svg',
            'Why number from D and not from S? The walk then starts where the robot is, and the path '
            'comes out in driving order. The numbers also work from any start.', size=30),

        {'kind': 'bullets', 'title': 'Check the other two grids', 'tag': 'Activity',
         'bullets': [
             'No new rule. Blocked ones never get a number, and the numbers flow around them.',
             'Everything closer to D was numbered first. If S were closer, it would already have a '
             'number.',
             'Walled in, S never gets a number, so there\'s **no path**',
         ],
         'figure': FIG + 's5-1-number-more-done.svg', 'split': 0.4, 'size': 26},

        {'kind': 'check',
         'question': 'An intersection already has a 2. Later you find that it\'s also a neighbor of a '
                     '3. What do you write on it?',
         'options': ['Nothing. It keeps its 2', '4, because 3 + 1', '3',
                     'Cross out the 2 and write 4'],
         'answer': 0,
         'explanation': 'An intersection gets a number once, the first time it\'s reached. The closer '
                        'ones are always done first, so the first number is the smallest.'},

        # --- The wave ---
        side('The numbers move out like a wave', 'Try it', [
            'Drop a stone in a pond, and a ring moves out the same distance in every direction',
            'It bends around anything in its way',
            '**What will your numbers do here?**',
        ], 's5-1-wave-0.svg',
            'On the lesson page this is an animation: press Run, or One step.', split=0.42),

        side('Five steps out from D', 'Try it', [
            'The numbers do the same',
            'The wave finishes everything at one distance before it goes any further',
            'This is called **breadth-first search**: it goes wide before it goes deep',
        ], 's5-1-wave-5.svg', split=0.42),

        side('Put your own walls in', 'Try it', [
            'The wave got around the wall: S is a **9**',
            '**Challenge:** what\'s the biggest number you can give S without closing it off?',
        ], 's5-1-wave-done.svg',
            'In the animation, press Start over, click the grid to add or remove walls, and press Run '
            'again. The page gives no answer to the challenge. Have students compare their biggest '
            'numbers.', split=0.42),

        {'kind': 'check',
         'question': 'The wave keeps going after S gets its number. Could it stop there?',
         'options': ['Yes. The walk from S only uses smaller numbers, and those are already written',
                     'No. The wave has to fill the whole grid, or the numbers are wrong',
                     'No. A later number might be smaller',
                     'Only if nothing is blocked'],
         'answer': 0,
         'explanation': 'Every intersection closer to D than S was numbered before S. The numbers that '
                        'come later are never used.'},

        # --- How a computer does it ---
        side('How a computer does it', 'Discuss', [
            'You could write all the 2s in one go',
            'A computer works on **one** intersection at a time: the **current intersection**',
            'It looks at that one\'s neighbors, and writes the numbers that are missing',
        ], 's5-1-which-next.svg',
            'About 5 minutes for this discussion. In the picture, D is done. The computer took one of '
            'the 1s, the blue one, and gave its neighbors a 2.'),

        side('Question', 'Discuss', [
            'D is done, and so is one of the 1s',
            'There\'s a **1** still waiting, and some new **2s**',
            'Which should come next, and why?',
        ], 's5-1-which-next.svg',
            'If someone picks a 2, follow it on the board. Take (2, 2), then its new 3s, and keep '
            'going. Some intersection soon gets a number that\'s too big.'),

        {'kind': 'bullets', 'title': 'Answer', 'tag': 'Discuss',
         'bullets': [
             '**The other 1.** Every 1 has to be finished before any 2.',
             'So the computer keeps a **to-visit list**',
             'New ones go on the **end**. The next one comes off the **front**.',
         ],
         'figure': FIG + 's5-1-which-next-list.svg', 'split': 0.4, 'size': 26,
         'callout': 'That\'s how a line at a store works. It\'s called a **queue**.', 'tone': 'green',
         'notes': 'If a 2 went first, the numbers wouldn\'t move out like a wave. To act out a queue, '
                  'line students up. The one at the front sits down, and sends their "neighbors" to '
                  'the back.'},

        {'kind': 'bullets', 'title': 'The whole method: number the grid', 'tag': 'The method',
         'bullets': [
             '**Get ready:** write 0 on the destination, and write the destination in the first box of '
             'the to-visit list',
             '**Repeat** until every filled box is crossed out:',
             ['**1.** Cross out the first box that isn\'t crossed out. Its intersection is now the '
              'current intersection.',
              '**2.** For each neighbor of the current intersection, skipping blocked or numbered '
              'ones:',
              '**a.** Write a number on it: one more than the current intersection\'s number',
              '**b.** Write its coordinates in the next empty box of the to-visit list'],
         ],
         'size': 26,
         'notes': 'The worksheet and the program in Lesson 5-3 use these exact steps.'},

        {'kind': 'bullets', 'title': 'The whole method: then walk downhill', 'tag': 'The method',
         'bullets': [
             'If the start has no number, there is **no path**',
             'Otherwise, from the start, keep stepping to a neighbor **one less** until you reach 0',
         ],
         'size': 32},

        {'kind': 'figure', 'title': 'Watch it: the 0 is written', 'tag': 'Try it',
         'figure': FIG + 's5-1-steps-0.svg',
         'caption': 'What will be **crossed out** first? What will get a **number**?',
         'notes': 'On the lesson page this is an animation: press One step. Before each press, students '
                  'say what will be crossed out, or what will get a number.'},

        {'kind': 'figure', 'title': 'Watch it: D is crossed out', 'tag': 'Try it',
         'figure': FIG + 's5-1-steps-1.svg',
         'caption': 'Its two neighbors got a 1, and went on the end of the list. **What comes next?**'},

        {'kind': 'figure', 'title': 'Watch it: (1, 2) is crossed out', 'tag': 'Try it',
         'figure': FIG + 's5-1-steps-2.svg',
         'caption': '(0, 2) got a 2, and went on the end. (1, 1) is blocked, and D already has a '
                    'number. **What comes next?**',
         'notes': 'Next: (2, 1), because it\'s at the front. It gives (2, 0) a 2. Keep pressing One '
                  'step on the page until the walk is done.'},

        {'kind': 'figure', 'title': 'Watch it: every box is crossed out', 'tag': 'Try it',
         'figure': FIG + 's5-1-steps-done.svg',
         'caption': 'S is a 4. The walk downhill takes 4 steps.'},

        {'kind': 'check',
         'question': 'Why does the next current intersection come from the FRONT of the to-visit list?',
         'options': ['The front holds the oldest one, so everything 1 step away gets its turn before '
                     'anything 2 steps away',
                     'So the search heads toward the start',
                     'It doesn\'t matter. Any order gives the right numbers',
                     'So blocked intersections are skipped'],
         'answer': 0,
         'explanation': 'New ones go on the end, so the front is always the oldest. That\'s what makes '
                        'the numbers move out one step at a time.'},

        # --- Activity · Number a grid the computer's way ---
        side('Number a grid the computer\'s way', 'Activity', [
            'Use the wave worksheet, or copy this grid',
            'Follow the steps **one box at a time**',
            'Check the neighbors in the order **left, right, down, up**',
        ], 's5-1-worksheet.svg',
            'The worksheet and its answer key are linked on the lesson page. The key has all 14 rows '
            'and the finished list. Pairs work well: one does the steps, and the other reads them out '
            'and checks that nothing is done by eye. Two mistakes to look for: writing a second number '
            'on an intersection, and taking the next one from the end of the list.',
            callout='**Success:** every box is crossed out, and you didn\'t skip ahead by eye',
            tone='green'),

        {'kind': 'code', 'title': 'Check your worksheet', 'tag': 'Activity',
         'code': ''' 3 |   5  4  3  2
 2 |   6  5  X  1
 1 |   5  4  X  0
 0 |   4  3  2  1
    -------------
       0  1  2  3''',
         'code_size': 28,
         'callout': 'S is a **5**. One path is (1, 1), (1, 0), (2, 0), (3, 0), (3, 1).',
         'tone': 'green',
         'notes': 'Going down to (0, 0) first is just as right. (0, 2) got a 6, which is bigger than '
                  'S\'s number. The wave doesn\'t look for S. It numbers everything it can reach. A '
                  'student who can do this sheet can write Lesson 5-3\'s program, because the '
                  'program\'s comments are the same steps.'},

        {'kind': 'check',
         'question': 'On the worksheet grid, suppose the whole column x = 2 is blocked. What happens?',
         'options': ['Every box gets crossed out before S gets a number, so there is no path',
                     'The wave goes around the wall',
                     'The steps never stop',
                     'S gets a 0'],
         'answer': 0,
         'explanation': 'Only the column x = 3 gets numbers. Then the list runs out. That\'s how the '
                        'program will know there\'s no way through.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'A closed road',
              'When a road closes, a maps app finds a new way by spreading distances through the '
              'street map, much like your numbers.'),
             ('Games', 'Characters that find you',
              'Game characters get around walls with a search like this one, many times a second.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What does a planner need to know about every intersection?',
             'Why is the number on S the fewest steps possible?',
             'What goes on the end of the to-visit list, and what comes off the front?',
         ],
         'next': 'how a program keeps the numbers, and how it finds the neighbors',
         'notes': 'Answers: 1. How many steps it is from the destination. Then it steps to a neighbor '
                  'one less until it reaches 0. 2. Everything closer to the destination was numbered '
                  'first. 3. A newly numbered intersection goes on the end. The oldest one comes off '
                  'the front. Exit ticket: "What would go wrong if the computer took the next one from '
                  'the end of the list?" The numbers wouldn\'t move out one step at a time, so some '
                  'would be too big.'},
    ],
}
