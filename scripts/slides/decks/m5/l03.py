"""Module 5, Lesson 5-3 · From Pencil to Program.

Same order as the lesson page. The discussion ("What does the program have to
remember?") runs one question per slide, then its answer; the slide notes hold that step
of the lesson's teacher note. Each
activity step is a slide to predict on, then a slide to check against. Grids:
fig/make_discuss_grids.py.
"""
FIG = './decks/m5/fig/'


def ask(n, total, question, figure=None, notes=None):
    s = {'kind': 'bullets', 'title': f'Question {n} of {total}', 'tag': 'Discuss',
         'bullets': question, 'size': 28}
    if figure:
        s.update(figure=figure, split=0.55)
    if notes:
        s['notes'] = notes
    return s


def answer(n, total, points, rule=None, figure=None, notes=None):
    s = {'kind': 'bullets', 'title': f'Answer {n} of {total}', 'tag': 'Discuss',
         'bullets': points, 'size': 28}
    if figure:
        s.update(figure=figure, split=0.55)
    if rule:
        s.update(callout=rule, tone='green')
    if notes:
        s['notes'] = notes
    return s


def step(title, code, predict, notes=None, lead=None, size=20):
    s = {'kind': 'code', 'title': title, 'tag': 'Activity', 'code': code, 'code_size': size,
         'callout': '**Predict:** ' + predict, 'tone': 'orange'}
    if lead:
        s.update(lead=lead, lead_h=1.0)
    if notes:
        s['notes'] = notes
    return s


def check(title, output, says, notes=None, size=20):
    s = {'kind': 'code', 'title': title, 'tag': 'Activity', 'code': output, 'code_size': size,
         'callout': says, 'tone': 'green'}
    if notes:
        s['notes'] = notes
    return s


GRAPH_3X3 = '/img/lesson-m5-01/graph-3x3-sides-xy.svg'

DECK = {
    'module': 5, 'lesson': 3,
    'doc': 'module-05-pathfinding/lesson-03-pencil-to-program',
    'title': 'From Pencil to Program',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Name the two things the program must remember about every intersection: its '
             '**number** and its **neighbors**',
             'Explain why the program **writes down** the numbers but **works out** the '
             'neighbors',
             'Create a dictionary, store and look up a value by key, check for a key with `in`, '
             'and loop over its keys',
             'Describe the grid as a graph: nodes, edges and neighbors',
             'Write `get_neighbors(position)` in a new GRID GRAPH section, one printed step at '
             'a time',
         ],
         'notes': '55 to 65 minutes, robot on the desk. One discussion names what the program '
                  'needs about every intersection, a number and its neighbors, and then sorts '
                  'them: the number has to be kept, so it gets a dictionary; the neighbors follow '
                  'a rule, so they get a function.'},

        {'kind': 'bullets', 'title': 'From paper to program',
         'bullets': [
             'Lesson 5-2 ended with the algorithm in plain words',
             'On paper you wrote a number on every intersection',
             'and you could **see** which intersections were next to each other',
             'The program has no paper',
         ],
         'size': 28},

        # --- Discuss · What does the program have to remember? ---
        {'kind': 'bullets', 'title': 'What must the program remember?', 'tag': 'Discuss',
         'bullets': [
             'The open 4×4 grid, numbered from D',
             'The steps from Lesson 5-2: take a current intersection, number its neighbors, walk downhill',
         ],
         'split': 0.55, 'size': 26,
         'figure': FIG + 'dc-full.svg',
         'notes': 'Leading the discussion, 10 to 15 minutes. Put Lesson 5-2\'s open 4×4 grid, '
                  'numbered from D, and its steps back on the board. Ask each question '
                  'and wait for the class\'s answer before opening the next. The class should end '
                  'with the two things the program needs, and how it gets each: the numbers '
                  'written down in a dictionary, the neighbors worked out by a function.'},

        ask(1, 5, ['(2,3) is the current intersection',
                   'What does the computer need to know about (2,3)?'],
            FIG + 'dc-full.svg',
            notes='Write both on the board and leave them up for the rest of the lesson. If the '
                  'class names only the number, ask: "Which intersections get a 2?" On paper you '
                  'found the neighbors by looking at the grid. The program needs them too; '
                  'Question 3 decides how it gets them.'),
        answer(1, 5, ['**Two things**',
                      'Its **number**, 1: each neighbor with no number gets one more',
                      'Its **neighbors**, (1,3), (3,3) and (2,2): which intersections to look at'],
               figure=FIG + 'dc-full.svg'),

        ask(2, 5, ['Every current intersection, and every step of the walk downhill, needs those two things for '
                   'a different intersection',
                   'So what does the program have to remember?'],
            notes='The order of the two doesn\'t matter: the program needs both. The next '
                  'question decides how it gets each one.'),
        answer(2, 5, ['A **number** for every intersection',
                      'The **neighbors** of every intersection',
                      'With the to-visit list from Lesson 5-2, that\'s everything'],
               rule='**Two things to remember about every intersection.**'),

        ask(3, 5, ['Which of the two could the program work out again, any time, from the '
                   'intersection\'s x and y alone?',
                   'Which must it write down?'],
            FIG + 'dc-full.svg',
            notes='If the class says "write both down," ask: "On paper, how did you find '
                  '(2,3)\'s neighbors?" You looked left, right, down and up. That\'s a rule, and a '
                  'rule is a function. A number has no rule; it has to be kept.'),
        answer(3, 5, ['**Neighbors: worked out.** Always left, right, below and above, if on '
                      'the grid',
                      '**Numbers: written down.** (2,3)\'s 1 came from the wave; nothing about '
                      '(2,3) says 1'],
               rule='Write down the numbers; work out the neighbors with a function',
               figure=FIG + 'dc-full.svg'),

        ask(4, 5, ['Where could the program keep the numbers, so it can find the one for '
                   '(2,3)?'],
            notes='Someone will suggest a list. Ask: "Which position in the list is (2,3)\'s '
                  'number?" There isn\'t a good answer; that\'s the problem.'),
        answer(4, 5, ['**In something it can look up by intersection**',
                      'Give it (2,3), get back 1',
                      'A list finds things by **position**, like `path[0]`, so it would search '
                      'the whole list every time']),

        ask(5, 5, ['Where in real life do you look something up by **name**, and read what\'s '
                   'written beside it?'],
            notes='A phone\'s contacts work too: a name gets you a number.'),
        answer(5, 5, ['**A dictionary**: look up a word, read its definition',
                      'Python has one too, also called a **dictionary**',
                      'Look up a **key**, get its **value**'],
               figure='/img/lesson-m5-02/word-dictionary.svg'),

        {'kind': 'code', 'title': 'Python\'s dictionary',
         'lead': 'The numbers go in a dictionary called `distance`. The key is an intersection, '
                 'the value its steps from D:',
         'lead_h': 0.9,
         'code': 'distance = {}              # an empty dictionary\n'
                 'distance[(3, 3)] = 0       # store: key (3, 3), value 0\n'
                 'print(distance[(3, 3)])    # look up: 0\n'
                 '\n'
                 'distance = {(3, 3): 0, (2, 3): 1}   # entries already in it',
         'code_size': 20,
         'callout': 'A key can\'t change, like a number or a tuple, so an `(x, y)` tuple works',
         'tone': 'teal',
         'notes': 'distance = {(3, 3): 0, ...} writes a dictionary with its entries already in '
                  'it: each key, a colon, its value. That\'s also how Python prints one.'},

        {'kind': 'figure', 'title': 'The numbers in a dictionary',
         'figure': FIG + 'd53-distance.svg',
         'caption': 'The numbers on the grid, in a dictionary called distance.'},

        # --- Activity · The numbers in a dictionary ---
        {'kind': 'code', 'title': 'Try it: try_distance()', 'tag': 'Activity',
         'lead': 'Above `RUN` in `robot.py`. Set the run line to `try_distance()`. The robot '
                 'stays on the desk.',
         'lead_h': 1.0,
         'code': 'def try_distance():\n'
                 '    distance = {}\n'
                 '    distance[(3, 3)] = 0\n'
                 '    distance[(2, 3)] = 1\n'
                 '    distance[(3, 2)] = 1',
         'code_size': 22,
         'notes': 'Practice only: students delete it at the end of the activity. Lesson 5-5 '
                  'writes the real distance dictionary.'},

        step('Step 1 · Store and look up',
             '    print(distance[(2, 3)])\n'
             '    print(len(distance))\n'
             '    print(distance)',
             'the three lines it prints',
             lead='Add to the end of `try_distance()`:', size=22),
        check('Step 1 · Check your output',
              '1\n3\n{(3, 3): 0, (2, 3): 1, (3, 2): 1}',
              '`len()` counts the keys. On the robot, the keys may print in a different order',
              notes='The robot runs MicroPython, which may not keep keys in the order they were '
                    'stored. That\'s fine: a dictionary is for looking up by key, not by position.',
              size=22),

        step('Step 2 · Number a neighbor one higher',
             '    distance[(2, 2)] = distance[(2, 3)] + 1\n'
             '    print(distance[(2, 2)])',
             'what it prints',
             lead='Visiting (2,3) gives its neighbor (2,2) one more than (2,3)\'s number. Add:',
             size=22),
        check('Step 2 · Check your output', '2',
              'That one line is how BFS writes a number. You\'ll use it in Lesson 5-5', size=24),

        step('Step 3 · Does it have a number yet?',
             '    print((2, 2) in distance)\n'
             '    print((0, 0) in distance)\n'
             '    print(1 in distance)\n'
             '    print(distance[(0, 0)])',
             'each line',
             lead='A neighbor gets a number only if it has none yet. `in` asks whether a key is '
                  'there. Add:', size=22,
             notes='The KeyError is meant to happen.'),
        check('Step 3 · Check your output',
              'True\nFalse\nFalse\nKeyError: (0, 0)',
              '`in` checks only the **keys**, so `1 in distance` is False. Check with `in` before '
              'you look up a key that might be missing',
              notes='1 is a value, not a key. On a list, in checks every item. Delete the last '
                    'line once they\'ve seen the error.', size=22),

        step('Step 4 · Loop over every entry',
             '    for node in distance:\n'
             '        print(node, distance[node])',
             'how many lines will the loop print?',
             lead='A `for` loop over a dictionary hands you each **key** in turn, and the key '
                  'looks up its value. Add:', size=22),
        check('Step 4 · Check your output',
              '(3, 3) 0\n(2, 3) 1\n(3, 2) 1\n(2, 2) 2',
              'One line per key: four. On the robot they may come out in another order',
              notes='"Does this neighbor have a number yet?" is one in. When done, delete '
                    'try_distance(); Lesson 5-5 writes the real distance, and the to-visit list '
                    'beside it, a plain list called to_visit.', size=22),

        {'kind': 'check',
         'question': 'Given `distance = {(2,2): 0, (1,2): 1}`, what does `(1,2) in distance` return, '
                     'and what does it mean?',
         'options': ['True: (1,2) already has a number',
                     'False: (1,2) is blocked',
                     '1: its number',
                     'A KeyError'],
         'answer': 0,
         'explanation': 'in checks whether a key exists. (1,2) is a key, so it returns True: it '
                        'already has a number, and must not get another. distance[(1,2)] would '
                        'give 1, the number itself.'},

        # --- The neighbors: the grid as a graph ---
        {'kind': 'bullets', 'title': 'The neighbors: a graph',
         'bullets': [
             'Now the neighbors',
             'Every point and the points it\'s joined to: a **graph**',
             'Every intersection is a **node**, named like `(1, 2)`',
             'Every line between neighbors is an **edge**',
             'A node\'s **neighbors** are the nodes its edges lead to',
         ],
         'split': 0.55, 'size': 24,
         'figure': GRAPH_3X3,
         'notes': 'A road map is a graph (intersections and streets), so is a social network '
                  '(people and friendships). In computer science, "graph" never means a bar '
                  'chart. A corner has 2 neighbors, a side node 3, an interior node 4.'},

        {'kind': 'check',
         'question': 'On a 3×3 grid, how many neighbors does the interior node (1,1) have?',
         'options': ['2', '3', '4', '8'],
         'answer': 2,
         'explanation': '(1,1) connects left, right, down and up: (0,1), (2,1), (1,0), (1,2). '
                        'No diagonals, so four.'},

        {'kind': 'bullets', 'title': 'Today: the open grid',
         'bullets': [
             'This lesson works on the open grid, with nothing blocked',
             'Lesson 5-4 takes the blocked intersections out',
         ],
         'size': 28},

        # --- This lesson's skeleton ---
        {'kind': 'code', 'title': 'Add to robot.py: GRID GRAPH',
         'lead': 'Above `RUN`, after the NAVIGATOR section. Nothing in it drives.',
         'lead_h': 0.7,
         'code': '# ===== GRID GRAPH =====\n'
                 '# The grid as a graph: every intersection is a node, joined to\n'
                 '# the intersections left, right, below and above it.\n'
                 '# get_neighbors() works them out whenever the BFS PLANNER\n'
                 '# asks. Starts with the open grid; Lesson 5-4 adds the blocked\n'
                 '# list, so a blocked intersection is never anyone\'s neighbor.\n'
                 'ROWS = 4                 # the grid is ROWS x COLS intersections\n'
                 'COLS = 4\n'
                 '\n'
                 'def get_neighbors(position):\n'
                 '    """Return the intersections next to position that are on\n'
                 '    the grid, in the order left, right, down, up."""\n'
                 '    pass',
         'code_size': 15,
         'notes': 'A new section for a new kind of data. Like the MANHATTAN PLANNER, nothing in '
                  'it drives. ROWS and COLS are the size of the taped grid.'},

        # --- Activity · Find the neighbors, one piece at a time ---
        {'kind': 'bullets', 'title': 'Activity · Find the neighbors', 'tag': 'Activity',
         'bullets': [
             'Grow `get_neighbors()` in **three** small steps',
             'Before every run, **write down** what you expect',
             'Run line while you work: `print(get_neighbors((0, 0)))`',
             'The robot stays on the desk',
         ],
         'size': 28,
         'notes': 'Insist on the written prediction: it is what turns "it printed something" into '
                  '"it printed what I meant".'},

        {'kind': 'bullets', 'title': 'Step 1 · List all four', 'tag': 'Activity',
         'bullets': [
             'Replace `pass`. Unpack `position` into `x, y`',
             'Make an empty list `neighbors`',
             'Append the four next to `(x, y)`: **left, right, down, up**',
             'Return the list',
         ],
         'size': 26,
         'callout': '**Predict:** what will `(0, 0)` print?',
         'tone': 'orange',
         'notes': 'Unpacking is as in Module 4. Left, right, down, up is the order Lesson 5-2\'s '
                  'trace used, so the program\'s paths will match the paper ones.'},
        check('Step 1 · Check your output',
              '[(-1, 0), (1, 0), (0, -1), (0, 1)]',
              'A corner has only 2 neighbors. **Circle** every one that isn\'t really there. What '
              'do they have in common?',
              notes='Wrong on purpose. The moment they circle (-1, 0) is the moment they need the '
                    'bounds checks.', size=24),

        {'kind': 'bullets', 'title': 'Step 2 · Throw out the ones off the grid', 'tag': 'Activity',
         'bullets': [
             'Off the grid: a number below 0, or past the last row or column',
             'Put an `if` in front of each `append`',
             'Each direction gets its own test; each test compares **one number**, with 0 or '
             'with `COLS` or `ROWS`',
         ],
         'size': 26,
         'callout': '**Predict:** what will `(0, 0)` print now?',
         'tone': 'orange',
         'notes': 'Let them write the four tests before anyone sees the answer.'},
        check('Step 2 · Check your output',
              '[(1, 0), (0, 1)]',
              'These tests are called **bounds checks**', size=24),
        {'kind': 'figure', 'title': 'Step 2 · Bounds checks', 'tag': 'Activity',
         'figure': '/img/lesson-m5-02/bounds-checks-caps-xy.svg',
         'caption': 'A failed check is a neighbor that would be off the grid, so it is never '
                    'appended.'},

        {'kind': 'bullets', 'title': 'Step 3 · A corner, a side and the middle', 'tag': 'Activity',
         'bullets': [
             'Write `test_neighbors()`',
             'Print the neighbors of `(0, 0)`, `(0, 1)`, `(1, 1)` and `(3, 3)`, one line each',
             'Set the run line to `test_neighbors()`',
         ],
         'size': 26,
         'callout': '**Predict:** how many neighbors should each one have?',
         'tone': 'orange'},
        check('Step 3 · Check your output',
              '[(1, 0), (0, 1)]\n'
              '[(1, 1), (0, 0), (0, 2)]\n'
              '[(0, 1), (2, 1), (1, 0), (1, 2)]\n'
              '[(2, 3), (3, 2)]',
              'Corners 2, sides 3, the middle 4. (3, 3): right and up fail the checks against '
              '`COLS` and `ROWS`',
              notes='The finished get_neighbors() is behind the Step 3 reveal on the lesson page. '
                    'If a student\'s differs but prints the same four lines, they keep theirs. '
                    'Every student needs a working copy: Lesson 5-4 adds the blocked check to it '
                    'and Lesson 5-5\'s search calls it.', size=22),

        {'kind': 'check',
         'question': 'On the 4×4 grid, what does `get_neighbors((3, 1))` return?',
         'options': ['[(2, 1), (3, 0), (3, 2)]: x = 3 is the last column, so no right neighbor',
                     '[(2, 1), (4, 1), (3, 0), (3, 2)]',
                     '[(2, 1), (3, 2)]',
                     '[(3, 0), (3, 2), (2, 1)]'],
         'answer': 0,
         'explanation': '(3, 1) is on the right edge. The right check, x < COLS - 1, fails, so '
                        '(4, 1) is never appended. The other three come in the order left, down, '
                        'up.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Navigation', 'Road maps',
              'Streets as a graph: intersections are nodes, roads are edges, and a closed road '
              'is an edge taken out.'),
             ('Web', 'User profiles', 'A username maps to a profile, found instantly by key.'),
             ('Games', 'Inventories', 'Item name maps to quantity: "how many potions?" with no '
              'searching.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What two things does the program have to remember about every intersection?',
             'Why does it write down the numbers but work out the neighbors?',
             'Why keep the numbers in a dictionary, not a list?',
             'What does `(2, 2) in distance` ask?',
             'Why does `get_neighbors((0, 0))` return only two intersections?',
         ],
         'next': 'the blocked list, and get_neighbors() leaves blocked intersections out',
         'notes': 'Answers: its number and its neighbors. A number comes from the wave; the '
                  'neighbors come from x and y, any time. It looks them up by intersection, not '
                  'by position. Does (2,2) have a number yet? Left and down fail their bounds '
                  'checks: they would be off the grid. Exit ticket: write a dictionary with two '
                  'entries: (3, 3) is 0 steps from the destination, and (3, 2) is 1 step. '
                  '(distance = {(3, 3): 0, (3, 2): 1}.)'},
    ],
}
