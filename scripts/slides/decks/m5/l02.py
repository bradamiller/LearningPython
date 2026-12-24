"""Module 5, Lesson 5-2 · Numbers and Neighbors in Python.

A question or predict slide, then one with the answer. Grids:
scripts/figures/stills/m5a.js.
"""

FIG = './decks/m5/fig/'


def side(title, tag, bullets, figure, notes=None, **more):
    """Text on the left, a grid on the right."""
    return {'kind': 'bullets', 'title': title, 'tag': tag, 'bullets': bullets,
            'figure': FIG + figure, 'split': 0.5, 'size': 28, 'notes': notes, **more}


DECK = {
    'module': 5, 'lesson': 2,
    'doc': 'module-05-pathfinding/lesson-02-numbers-and-neighbors',
    'title': 'Numbers and Neighbors in Python',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Keep a number for every intersection, and look one up by intersection',
             'Check whether an intersection has a number yet',
             'Write a function that finds the neighbors of any intersection',
             'Leave out the blocked ones by changing one line',
         ],
         'notes': '65 to 80 minutes, about two periods, robot on the desk. A natural break is after the '
                  'dictionary activity: day one is Part A, the discussion and the dictionary, and day '
                  'two is the graph, Part B and get_neighbors().'},

        {'kind': 'bullets', 'title': 'The program has no paper',
         'bullets': [
             'You can find a path on paper',
             'Today you give the program the two things you looked at all the time:',
             ['the **number** on an intersection', 'its **neighbors**'],
         ],
         'size': 32},

        # --- Worksheet 2, Part A ---
        {'kind': 'bullets', 'title': 'Worksheet 2, Part A: walk downhill', 'tag': 'Activity',
         'bullets': [
             'The numbers are already there',
             'From S, step to a neighbor **one less** until you reach 0',
             'Check the neighbors in the order **left, right, down, up**',
         ],
         'figure': FIG + 's5-2-part-a.svg', 'split': 0.38, 'size': 28,
         'notes': '10 minutes, a warm-up on Lesson 5-1. The worksheet and its answer key are linked on '
                  'the lesson page. Watch for students who head for D by eye. Ask them to say each '
                  'number out loud.'},

        side('Check Part A', 'Activity', [
            '1. `[(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]`',
            '2. No. (1, 0) and (0, 1) are both 5, and either way is 6 steps.',
            '3. 6 steps. S\'s number, 6, says so.',
            '4. The wave never reached S, so there is **no path**. The planner returns an empty list, '
            '`[]`.',
        ], 's5-2-part-a-done.svg',
            '1: checking left, right, down, up, S\'s first one-less neighbor is the one to the right. '
            '2: there can be more than one shortest path. 4: S is walled in on the second grid.',
            size=24),

        # --- Discuss · What does the program have to remember? ---
        side('Question 1 of 3', 'Discuss', [
            '(2, 3) is the **current intersection**, and its number is 1',
            'What **two things** does the program have to know about (2, 3) before it can write the '
            'next numbers?',
        ], 's5-2-remember.svg', '5 to 8 minutes for the three questions.'),
        side('Answer 1 of 3', 'Discuss', [
            '**Its number**, because the neighbors get one more',
            '**Its neighbors**',
        ], 's5-2-remember.svg'),

        side('Question 2 of 3', 'Discuss', [
            'One of them can be worked out from x and y, any time. **Which one?**',
            'What about the other?',
        ], 's5-2-remember.svg'),
        side('Answer 2 of 3', 'Discuss', [
            '**The neighbors:** left, right, below and above. That\'s a rule, so it can be a '
            '**function**.',
            '**The number** came from the wave. Nothing about (2, 3) says "1." It has to be '
            '**written down**.',
        ], 's5-2-remember.svg'),

        side('Question 3 of 3', 'Discuss', [
            'A list finds things by their place: `path[0]`, `path[1]`',
            'Why is that no good for finding the number of (2, 3)?',
        ], 's5-2-remember.svg'),
        side('Answer 3 of 3', 'Discuss', [
            'Nobody knows which place (2, 3) is in',
            'We want to look things up **by intersection**',
        ], 's5-2-remember.svg',
            'Then ask: "Where in real life do you look something up by name, and read what\'s next to '
            'it?" A dictionary, or the contacts on a phone.'),

        # --- The dictionary ---
        {'kind': 'bullets', 'title': 'A dictionary',
         'bullets': [
             'Python\'s way to look things up by name is called a **dictionary**',
             'You look up a **key**, and you get its **value**',
             'Here the keys are **intersections**, and the values are their **numbers**',
         ],
         'size': 32},

        {'kind': 'bullets', 'title': 'What does each version print?', 'tag': 'Try it',
         'lead': '**Predict** what each line 4 prints. One of them stops with an error.',
         'lead_h': 1.35, 'size': 26,
         'bullets': [
             '`print(distance[(2, 3)])`',
             '`print(distance[(0, 0)])`',
             '`print((2, 3) in distance)`',
             '`print((0, 0) in distance)`',
             '`print(1 in distance)`',
         ],
         'code': '''
distance = {}
distance[(3, 3)] = 0
distance[(2, 3)] = 1
# line 4 goes here
''',
         'code_size': 22, 'split': 0.52,
         'notes': 'On the lesson page this is an animation: choose a line 4, then press Run. Try all '
                  'five. An empty pair of curly brackets makes an empty dictionary. The next two lines '
                  'each store a number under a key.'},

        {'kind': 'table', 'title': 'Check your predictions', 'tag': 'Try it',
         'headers': ['Line 4', 'It prints', 'Why'],
         'widths': [4.4, 2.9, 5], 'size': 20, 'row_h': 0.64,
         'rows': [
             ['`print(distance[(2, 3)])`', '`1`', 'the value stored under (2, 3)'],
             ['`print(distance[(0, 0)])`', '`KeyError: (0, 0)`', 'there is no key (0, 0)'],
             ['`print((2, 3) in distance)`', '`True`', '(2, 3) is one of the keys'],
             ['`print((0, 0) in distance)`', '`False`', '(0, 0) is not one of the keys'],
             ['`print(1 in distance)`', '`False`', '1 is a value. `in` only looks at the keys'],
         ],
         'callout': 'When you\'re not sure a key is there, ask with `in` first',
         'tone': 'green'},

        {'kind': 'code', 'title': 'A dictionary with things already in it',
         'lead': 'You can also write one like this. Python prints them the same way:',
         'code': 'distance = {(3, 3): 0, (2, 3): 1}',
         'code_size': 30,
         'notes': 'Each key comes first, then a colon, then its value.'},

        {'kind': 'check',
         'question': '`distance` is `{(2, 2): 0, (1, 2): 1}`. What does `(1, 2) in distance` tell you?',
         'options': ['`True`: (1, 2) already has a number',
                     '`False`: (1, 2) is blocked',
                     '`1`: its number',
                     'It stops with a `KeyError`'],
         'answer': 0,
         'explanation': '(1, 2) is a key, so `in` says `True`. To get the number itself, look it up: '
                        '`distance[(1, 2)]` is 1.'},

        # --- Activity · The numbers in a dictionary ---
        {'kind': 'code', 'title': 'The numbers in a dictionary', 'tag': 'Activity',
         'lead': 'Put this practice function above `RUN` in `robot.py`, and set the run line to '
                 '`try_distance()`:',
         'code': '''
def try_distance():
    distance = {}
    distance[(3, 3)] = 0
    distance[(2, 3)] = 1
    distance[(3, 2)] = 1
''',
         'code_size': 26},

        {'kind': 'steps', 'title': 'Add your lines', 'tag': 'Activity',
         'steps': [
             'Print the number of (2, 3)',
             'Give (2, 2) a number that is **one more than the number of (2, 3)**. Then print it. '
             'Don\'t type a 2: look up (2, 3) and add 1.',
             'Print whether (0, 0) has a number yet',
             'Print the whole dictionary. How many keys does it have?',
         ],
         'size': 24,
         'callout': '**Predict** what each one prints before you run it', 'tone': 'orange'},

        {'kind': 'code', 'title': 'Check your lines', 'tag': 'Activity',
         'code': '''
    print(distance[(2, 3)])
    distance[(2, 2)] = distance[(2, 3)] + 1
    print(distance[(2, 2)])
    print((0, 0) in distance)
    print(distance)
''',
         'code_size': 26,
         'callout': 'You just wrote the line that makes the numbers grow', 'tone': 'green',
         'notes': 'Show this after they have written and run all four.'},

        {'kind': 'code', 'title': 'Check your output', 'tag': 'Activity',
         'code': '''
1
2
False
{(3, 3): 0, (2, 3): 1, (3, 2): 1, (2, 2): 2}
''',
         'code_size': 26,
         'callout': 'Four keys. On the robot they may print in another order. That\'s fine: you look '
                    'things up by key, not by place.',
         'tone': 'green',
         'notes': 'Students delete try_distance() when they\'re done.'},

        {'kind': 'bullets', 'title': 'Challenge', 'tag': 'Activity',
         'bullets': [
             'A `for` loop over a dictionary gives you one **key** each time',
             'Print every intersection next to its number',
         ],
         'size': 32,
         'notes': 'The answer is in the page\'s teacher mode. Nothing later in the course needs this '
                  'loop. The page also has an optional box on why a dictionary is fast.'},

        # --- The grid as a graph ---
        {'kind': 'bullets', 'title': 'The grid as a graph',
         'bullets': [
             'Points with lines between them are called a **graph**',
             'The points are **nodes**. Every intersection is one.',
             'The lines are **edges**: the tape between two intersections',
             'A node\'s **neighbors** are the nodes at the other end of its edges',
         ],
         'size': 28, 'split': 0.52,
         'figure': '/img/lesson-m5-01/graph-3x3-sides-xy.svg', 'crop': (0.1, 0.15, 0.88, 0.9),
         'notes': 'A road map is a graph too.'},

        {'kind': 'bullets', 'title': 'Question',
         'bullets': [
             'Some nodes have 2 neighbors, some have 3 and one has 4',
             '**Which ones, and why?**',
         ],
         'size': 30, 'split': 0.52,
         'figure': '/img/lesson-m5-01/graph-3x3-sides-xy.svg', 'crop': (0.1, 0.15, 0.88, 0.9)},

        {'kind': 'bullets', 'title': 'Answer',
         'bullets': [
             'The four corners have **2**: two of their sides are off the grid',
             'The four nodes on the sides have **3**',
             'The one in the middle has **4**',
         ],
         'size': 30, 'split': 0.52,
         'figure': '/img/lesson-m5-01/graph-3x3-sides-xy.svg', 'crop': (0.1, 0.15, 0.88, 0.9)},

        # --- Worksheet 2, Part B ---
        {'kind': 'table', 'title': 'Worksheet 2, Part B: find the neighbors', 'tag': 'Activity',
         'lead': 'On a 4 by 4 grid, write the four intersections around each one. Cross out any that '
                 'are off the grid.',
         'headers': ['Intersection', 'Left', 'Right', 'Down', 'Up'],
         'widths': [2.6, 2, 2, 2, 2], 'size': 24, 'row_h': 0.72,
         'rows': [['(1, 2) middle', '', '', '', ''], ['(0, 0) corner', '', '', '', ''],
                  ['(3, 1) side', '', '', '', '']],
         'callout': 'Question 5: which check is true only when that neighbor is on the grid? '
                    'Question 6: if (1, 1) is blocked, which neighbor of (1, 2) is skipped?',
         'tone': 'orange',
         'notes': '10 minutes. Then students check their three intersections in the animation on the '
                  'lesson page, and try some more: click an intersection, then press Check the four '
                  'sides. Question 5 is the important one: each direction can only fall off one edge, '
                  'so each check compares one number.'},

        {'kind': 'figure', 'title': 'Check the four sides', 'tag': 'Activity',
         'figure': FIG + 's5-2-part-b.svg',
         'caption': 'Green is a neighbor. Red is off the grid.'},

        {'kind': 'table', 'title': 'Check Part B', 'tag': 'Activity',
         'headers': ['Intersection', 'Left', 'Right', 'Down', 'Up'],
         'widths': [2.6, 2, 2, 2, 2], 'size': 24, 'row_h': 0.72,
         'rows': [['(1, 2) middle', '(0, 2)', '(2, 2)', '(1, 1)', '(1, 3)'],
                  ['(0, 0) corner', 'off the grid', '(1, 0)', 'off the grid', '(0, 1)'],
                  ['(3, 1) side', '(2, 1)', 'off the grid', '(3, 0)', '(3, 2)'],
                  ['**The check**', '`x > 0`', '`x < 3`', '`y > 0`', '`y < 3`']],
         'callout': 'Question 6: (1, 1), the down neighbor. Each check needs one more test: the '
                    'neighbor must not be blocked.',
         'tone': 'green',
         'notes': 'The crossed-out ones are (-1, 0), (0, -1) and (4, 1). A student who writes '
                  '0 <= x - 1 <= 3 is right, but does twice the work. Ask which half can ever fail. '
                  'The last column is 3, which the code writes as COLS - 1. Hold on to question 6. It '
                  'comes at the end of the lesson.'},

        # --- Activity · Write get_neighbors() ---
        {'kind': 'code', 'title': 'Write get_neighbors()', 'tag': 'Activity',
         'lead': 'Paste this above `RUN`, after the NAVIGATOR section:', 'lead_h': 0.6,
         'code': '''
# ===== GRID GRAPH =====
# The grid as a graph: every intersection is a node, joined to
# the intersections left, right, below and above it.
# get_neighbors() works them out whenever the BFS PLANNER
# asks, leaving out anything in BLOCKED (added at the end of
# Lesson 5-2), so a blocked one is never anyone's neighbor.
ROWS = 4                 # the grid is ROWS x COLS intersections
COLS = 4

def get_neighbors(position):
    """Return the intersections next to position that are on
    the grid, in the order left, right, down, up."""
    pass
''',
         'code_size': 18,
         'notes': 'Every student needs a working get_neighbors() before Lesson 5-3.'},

        {'kind': 'steps', 'title': 'Step 1 · All four', 'tag': 'Activity',
         'lead': 'Set the run line to `print(get_neighbors((0, 0)))`. In place of `pass`:',
         'steps': [
             'Unpack `position` into `x, y`, and make an empty list called `neighbors`',
             'Append the four intersections around it. Keep the order **left, right, down, up**.',
             'Return the list',
         ],
         'size': 24,
         'callout': '**Predict** what (0, 0) will print. Which of the four aren\'t really there?',
         'tone': 'orange',
         'notes': 'The worksheets use the same order, so the program\'s paths match the paper ones.'},

        {'kind': 'code', 'title': 'Step 1 · Check your output', 'tag': 'Activity',
         'code': '[(-1, 0), (1, 0), (0, -1), (0, 1)]',
         'code_size': 28,
         'callout': '(-1, 0) and (0, -1) are off the grid', 'tone': 'green'},

        {'kind': 'steps', 'title': 'Step 2 · Only the ones on the grid', 'tag': 'Activity',
         'steps': [
             'Put an `if` in front of each `append()`. Your four checks from Part B tell you what to '
             'ask.',
             'Use `COLS - 1` and `ROWS - 1` where you wrote 3',
             'Write `test_neighbors()`, which prints the neighbors of (0, 0), (0, 1), (1, 1) and '
             '(3, 3)',
         ],
         'size': 24,
         'callout': '**Predict:** how many should each one have?', 'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'code': '''
[(1, 0), (0, 1)]
[(1, 1), (0, 0), (0, 2)]
[(0, 1), (2, 1), (1, 0), (1, 2)]
[(2, 3), (3, 2)]
''',
         'code_size': 28,
         'callout': '**Success:** every list has the number of neighbors you predicted', 'tone': 'green',
         'notes': 'That\'s 2, 3, 4 and 2 neighbors. A -1 or a 4 in the list: one of the checks is missing, or uses <= and not <. A corner '
                  'has only one neighbor: a check is too strict. Look at COLS - 1.'},

        {'kind': 'code', 'title': 'Step 2 · Check your code', 'tag': 'Activity',
         'code': '''
def get_neighbors(position):
    """Return the intersections next to position that are on
    the grid, in the order left, right, down, up."""
    x, y = position
    neighbors = []
    if x > 0:
        neighbors.append((x - 1, y))     # left
    if x < COLS - 1:
        neighbors.append((x + 1, y))     # right
    if y > 0:
        neighbors.append((x, y - 1))     # down
    if y < ROWS - 1:
        neighbors.append((x, y + 1))     # up
    return neighbors
''',
         'code_size': 20,
         'notes': 'Show this after their own four lines are right.'},

        # --- Activity · Leave out the blocked ones ---
        side('Leave out the blocked ones', 'Activity', [
            'A blocked intersection should be **nobody\'s neighbor**. Then a search can never step onto '
            'it.',
            'Here (1, 1) and (2, 2) are blocked',
            '**Which neighbors does (2, 1) have?**',
        ], 's5-2-blocked-ask.svg',
            'On the lesson page this is an animation: click to block a few, choose "moves there" to '
            'pick the current intersection, and press Check the four sides.'),

        side('Check the four sides', 'Activity', [
            '**(3, 1) and (2, 0)**',
            'Left and up are blocked',
        ], 's5-2-blocked-check.svg'),

        {'kind': 'check',
         'question': '(1, 1) is blocked. Which neighbors does (1, 2) have on the 4×4 grid?',
         'options': ['(0, 2), (2, 2) and (1, 3)', '(0, 2), (2, 2), (1, 1) and (1, 3)',
                     '(0, 2) and (2, 2)', 'None, because it touches a blocked one'],
         'answer': 0,
         'explanation': 'Only the one below, (1, 1), is blocked. The other three are on the grid and '
                        'open.'},

        {'kind': 'code', 'title': 'The blocked ones are a setting', 'tag': 'Activity',
         'lead': 'For now you know every blocked intersection before the robot moves. So add this line '
                 'under `COLS`:',
         'code': 'BLOCKED = []             # intersections the robot must not drive through',
         'code_size': 24,
         'callout': 'Each `if` now asks **two** questions: is the neighbor on the grid, **and** is it '
                    'not in `BLOCKED`?',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Ask the second question', 'tag': 'Activity',
         'steps': [
             'Add the second question to **all four** lines',
             'Run `test_neighbors()` again. Nothing is blocked yet, so nothing should change.',
             'Change the list to `[(1, 1)]`. Write `test_blocked_neighbors()`, which prints `BLOCKED` '
             'and the neighbors of (0, 1) and (1, 0).',
         ],
         'size': 24,
         'callout': '**Predict** what it prints', 'tone': 'orange',
         'notes': 'The mistake to catch today is a second question missing from one of the four lines. '
                  'In Lesson 5-3 the search then goes through a wall in one direction only, and that\'s '
                  'hard to find.'},

        {'kind': 'code', 'title': 'Check your output', 'tag': 'Activity',
         'code': '''
Blocked: [(1, 1)]
Neighbors of (0,1): [(0, 0), (0, 2)]
Neighbors of (1,0): [(0, 0), (2, 0)]
''',
         'code_size': 28,
         'callout': 'If (1, 1) is still in one of them, look at that direction\'s `if`', 'tone': 'green',
         'notes': 'The test checks two directions, right and up. Have pairs check the other two on '
                  '(1, 2) and (2, 1). If students finish early: block (1, 0) and (1, 1), and print the '
                  'neighbors of every intersection in the left column. Can you still get to x = 2 from '
                  'there? Through which one?'},

        {'kind': 'code', 'title': 'Check get_neighbors()', 'tag': 'Activity',
         'code': '''
def get_neighbors(position):
    """Return the intersections next to position that are on
    the grid and not blocked, in the order left, right, down, up."""
    x, y = position
    neighbors = []
    if x > 0 and (x - 1, y) not in BLOCKED:
        neighbors.append((x - 1, y))     # left
    if x < COLS - 1 and (x + 1, y) not in BLOCKED:
        neighbors.append((x + 1, y))     # right
    if y > 0 and (x, y - 1) not in BLOCKED:
        neighbors.append((x, y - 1))     # down
    if y < ROWS - 1 and (x, y + 1) not in BLOCKED:
        neighbors.append((x, y + 1))     # up
    return neighbors
''',
         'code_size': 19,
         'notes': 'Show this after they have run test_blocked_neighbors(). The finished section of '
                  'robot.py, with both tests, is in the page\'s teacher mode.'},

        {'kind': 'bullets', 'title': 'One line changed the neighbors', 'tag': 'Activity',
         'bullets': [
             '`get_neighbors()` reads `BLOCKED` **every time** you call it',
             'So changing that one line was enough',
         ],
         'callout': 'In Lesson 5-5 the robot will add to that list itself',
         'tone': 'teal', 'size': 32},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'Streets as a graph',
              'A navigation app keeps every crossing as a node and every street as an edge. A closed '
              'road is an edge taken out.'),
             ('Phones', 'Contacts',
              'You look up a name, and you get a number. That\'s a dictionary.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why does the program write the numbers down, but work the neighbors out?',
             'Why a dictionary, and not a list?',
             'What does a blocked intersection lose?',
         ],
         'next': 'put the two together, and write the planner',
         'notes': 'Answers: 1. A number comes from the wave, so it has to be kept. The neighbors come '
                  'from x and y, any time. 2. The program looks up a number by intersection, not by '
                  'place. 3. All its edges. It\'s nobody\'s neighbor. Exit ticket: write a dictionary '
                  'where (3, 3) is 0 steps from the destination and (3, 2) is 1. Then write the line '
                  'that asks whether (0, 0) has a number. Answer: distance = {(3, 3): 0, (3, 2): 1} and '
                  '(0, 0) in distance.'},
    ],
}
