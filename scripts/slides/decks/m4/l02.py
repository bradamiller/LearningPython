"""Module 4, Lesson 4-2 · The Planner: A Path That Grows.

One slide per discussion question, then one with the answer.
Grids: scripts/figures/stills/m4a.js.
"""

FIG = './decks/m4/fig/'


def ask(n, question, figure, notes):
    return {'kind': 'bullets', 'title': f'Question {n} of 4', 'tag': 'Discuss',
            'bullets': question, 'figure': FIG + figure, 'split': 0.5, 'size': 30, 'notes': notes}


def answer(n, points, notes=None, figure='s4-2-leg1-done.svg', rule=None):
    s = {'kind': 'bullets', 'title': f'Answer {n} of 4', 'tag': 'Discuss',
         'bullets': points, 'figure': FIG + figure, 'split': 0.5, 'size': 30, 'notes': notes}
    if rule:
        s.update(callout=rule, tone='green')
    return s


DECK = {
    'module': 4, 'lesson': 2,
    'doc': 'module-04-manhattan/lesson-02-a-path-that-grows',
    'title': 'The Planner: A Path That Grows',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say the planner\'s rule, one step at a time',
             'Build a list as the program runs',
             'Take a tuple apart, and put a new one together',
             'Say what happens when two names share one list',
         ],
         'notes': '50 to 60 minutes, robot on the desk. Students work out the planner\'s rule, then '
                  'write the east and north loops. Indexing is not needed yet. It comes in '
                  'Lesson 4-4.'},

        {'kind': 'bullets', 'title': 'Today: real paths',
         'bullets': [
             'The planner stub hands back one jump',
             'A real path lists **every** intersection on the way',
             'Today your planner builds real paths for any trip that goes **east and north**',
         ],
         'callout': 'West and south come in Lesson 4-3',
         'tone': 'teal', 'size': 30},

        # --- Discuss ---
        ask(1, ['**Leg 1**, from (0,\u00a00) to (2,\u00a03), is: (1,\u00a00), (2,\u00a00), (2,\u00a01), (2,\u00a02), '
                '(2,\u00a03)',
                'From one intersection on the list to the next, **what changes, and by how much?**'],
            's4-2-leg1-done.svg',
            '8 to 10 minutes for the four questions. Leg 1 is the first delivery, and the class '
            'planned it in Lesson 4-0. Write the list on the board and point at pairs next to each '
            'other. The class should be the one to say the rule.'),
        answer(1, ['**One number, by 1**', 'x on the way across, then y on the way up'],
               'Both at once would be a diagonal.'),

        ask(2, ['How does the planner know when to **stop** going east?'], 's4-2-leg1-east.svg',
            'The green ring shows where the plan has got to.'),
        answer(2, ['When x is the **same as the destination\'s x**', 'Then it does the same with y'],
               'Write the rule on the board.', 's4-2-leg1-east.svg',
               'Add 1 to x until it matches, then add 1 to y until it matches'),

        ask(3, ['Without writing the list, how can you tell **how many** intersections are on it?'],
            's4-2-leg1-done.svg', 'Have them count on the grid, not on the list.'),
        answer(3, ['**Steps across plus steps up or down**', '2 + 3 = 5'],
               'It\'s a quick check on any path. Lesson 5-1 gives it a name.'),

        ask(4, ['**Leg 2** goes from (2, 3) to (1, 0)', 'What\'s different?'],
            's4-2-leg2-start.svg',
            'If someone asks whether going up first is wrong: it\'s just as short. Module 5 is where '
            'it matters which intersections you drive through.'),
        answer(4, ['**Both numbers get smaller**', 'Today\'s planner can\'t do that yet'],
               'Step 5 shows what happens.', 's4-2-leg2-start.svg'),

        {'kind': 'bullets', 'title': 'Watch the rule work: question', 'tag': 'Try it',
         'bullets': [
             'So far: `[(1, 0), (2, 0)]`',
             'What will it add **next**? Why?',
             'Then try Leg 2, from (2,\u00a03) to (1,\u00a00). What path does it build?',
         ],
         'figure': FIG + 's4-2-leg1-east.svg', 'split': 0.5, 'size': 28,
         'notes': 'On the lesson page this is an animation: press One step, and say what it will add '
                  'before each press. Then choose Leg 2. Clicking the grid gives it other trips. The '
                  'next step on Leg 1 is (2, 1): x matches, so y goes up by 1.'},

        {'kind': 'bullets', 'title': 'Watch the rule work: Leg 2', 'tag': 'Try it',
         'bullets': [
             'The path is **empty**',
             'x is already past the destination\'s x, and y is already past its y',
             'Both rules stop before they start',
         ],
         'figure': FIG + 's4-2-leg2.svg', 'split': 0.5, 'size': 28},

        # --- Step 1 ---
        {'kind': 'code', 'title': 'Step 1 · A list that grows', 'tag': 'Activity',
         'lead': 'The planner doesn\'t know the path yet. It starts with an **empty list**. '
                 '`append()` puts one thing on the **end**, and `len()` counts the things in it:',
         'lead_h': 1.1,
         'code': '''
path = []
path.append((1, 0))
path.append((2, 0))
print(path)          # [(1, 0), (2, 0)]
print(len(path))     # 2
''',
         'code_size': 24,
         'callout': 'Double parentheses: the outer pair belongs to `append()`, the inner pair is '
                    'the tuple',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Step 1 · Type the first path', 'tag': 'Activity',
         'lead': 'In `compute_manhattan_path()`, keep the `print()` line. Replace '
                 '`return [destination]` with:',
         'steps': [
             '`path = []`',
             'Five `append()` lines, for the first delivery',
             '`return path`. Then run `test_delivery()`',
         ],
         'size': 24,
         'callout': '**Predict:** what path will the first delivery get? What about the second?',
         'tone': 'orange',
         'notes': 'Students write down what they expect before every run. This step is slow on '
                  'purpose: they should want a loop by the end of it. Keep it to ten minutes.'},

        {'kind': 'code', 'title': 'Step 1 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(1, 0), (2, 0), (2, 1), (2, 2), (2, 3)]
moving: from (0, 0) to: (1, 0)
moving: from (1, 0) to: (2, 0)
moving: from (2, 0) to: (2, 1)
moving: from (2, 1) to: (2, 2)
moving: from (2, 2) to: (2, 3)
new position: (2, 3) heading: 0
computing path from: (2, 3) to: (1, 0)
[(1, 0), (2, 0), (2, 1), (2, 2), (2, 3)]
moving: from (2, 3) to: (1, 0)
...
''',
         'code_size': 18,
         'callout': 'Every delivery gets the same five. The planner has to **work the path out**.',
         'tone': 'green',
         'notes': 'The function never looks at start or destination, so it hands back what the '
                  'student typed.'},

        # --- Step 2 ---
        {'kind': 'code', 'title': 'Step 2 · Let a loop do the appending', 'tag': 'Activity',
         'code': '''
def compute_manhattan_path(start, destination):
    """Return the (x, y) steps from start to destination, across
    first, then up or down. The start itself is not in the list."""
    print("computing path from:", start, "to:", destination)
    path = []
    x, y = start              # where the plan is now
    dest_x, dest_y = destination   # where it is going

    # East: keep stepping right until x matches dest_x
    while x < dest_x:
        x = x + 1             # one step right
        path.append((x, y))   # record the new spot

    # North: copy east, but step y until it matches dest_y

    return path
''',
         'code_size': 18,
         'notes': 'Students replace the whole function with this one from the lesson page. The first '
                  'two append() lines did the same thing: add 1 to x and record the new spot. '
                  'That\'s one loop. The next three did it with y. That\'s another. The east loop is '
                  'done.'},

        {'kind': 'bullets', 'title': 'Step 2 · Take a tuple apart', 'tag': 'Activity',
         'bullets': [
             '`x, y = start` takes the tuple apart, the way you kept both parts of the pose',
             '`(x, y)` puts the two numbers back together as a **new** tuple',
         ],
         'size': 30},

        {'kind': 'code', 'title': 'Step 2 · Three trips to test', 'tag': 'Activity',
         'lead': 'Add this under the function, and set the run line to `test_planner()`:',
         'code': '''
def test_planner():
    print(compute_manhattan_path((0, 0), (2, 3)))
    print(compute_manhattan_path((0, 2), (3, 2)))
    print(compute_manhattan_path((2, 0), (2, 3)))
''',
         'code_size': 24,
         'callout': '**Predict:** there\'s only an east loop so far. What will each trip print?',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(1, 0), (2, 0)]
computing path from: (0, 2) to: (3, 2)
[(1, 2), (2, 2), (3, 2)]
computing path from: (2, 0) to: (2, 3)
[]
''',
         'code_size': 24,
         'callout': 'The first stops halfway. The second only goes east, so it\'s finished. The '
                    'third only goes north, so nothing is added.',
         'tone': 'green'},

        # --- Step 3 ---
        {'kind': 'bullets', 'title': 'Step 3 · Write north', 'tag': 'Activity',
         'bullets': [
             'Under the north comment, write the loop for y',
             'Leave `path.append((x, y))` as it is. It always records the whole position.',
             'Run `test_planner()`',
         ],
         'callout': '**Success:** the three paths have 5, 3 and 3 intersections, and each one ends '
                    'at its destination',
         'tone': 'green', 'size': 30},

        {'kind': 'code', 'title': 'Step 3 · Where does append() go?', 'tag': 'Activity',
         'lead': 'What does this print? What if the `append()` line is moved left, to line up with '
                 '`while`?',
         'code': '''
x = 0
path = []
while x < 2:
    x = x + 1
    path.append((x, 0))
print(path)
''',
         'code_size': 26,
         'callout': '**Predict** both, then run them',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose "inside the loop" or "after the '
                  'loop" for line 5, then press Run.'},

        {'kind': 'table', 'title': 'Step 3 · Check your prediction', 'tag': 'Activity',
         'headers': ['append() is', 'It prints'],
         'widths': [5, 5], 'row_h': 0.8, 'size': 26,
         'rows': [
             ['inside the loop', '`[(1, 0), (2, 0)]`'],
             ['after the loop', '`[(2, 0)]`'],
         ],
         'callout': 'After the loop, it runs once, so only the last spot is recorded',
         'tone': 'green',
         'notes': 'A student whose path is too short should check this first.'},

        {'kind': 'code', 'title': 'Step 3 · Check your north loop', 'tag': 'Activity',
         'code': '''
    # North: copy east, but step y until it matches dest_y
    while y < dest_y:
        y = y + 1             # one step up
        path.append((x, y))
''',
         'code_size': 24,
         'notes': 'Show this after they have written and run their own.'},

        {'kind': 'check',
         'question': 'A path should be (1, 0), (2, 0), (3, 0), but the program prints only (3, 0). '
                     'What\'s the most likely mistake?',
         'options': ['The path should start with (0, 0)',
                     '`append()` is lined up with `while`, so it runs once, after the loop',
                     '`x = x + 1` is missing',
                     'The loop ran once'],
         'answer': 1,
         'explanation': 'x did get to 3, so the loop ran three times. Only the last spot was '
                        'recorded, so `append()` ran after the loop was over.'},

        # --- Step 4 ---
        {'kind': 'code', 'title': 'Step 4 · Two names, one list', 'tag': 'Activity',
         'lead': 'A tuple can\'t be changed once it\'s made. A list **can**. Run these separately:',
         'code': '''
# 1: a number             # 2: a list
first = 5                 first = [(1, 0)]
second = first            second = first
second = second + 1       second.append((2, 0))
print(first)              print(first)
print(second)             print(second)
''',
         'code_size': 22,
         'callout': '**Predict** what each version prints for `first` and `second`',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose a number or a list, then press '
                  'Run. A position suits a tuple, because (2, 3) should always mean the same '
                  'place.'},

        {'kind': 'table', 'title': 'Step 4 · Check your prediction', 'tag': 'Activity',
         'headers': ['Version', '`first`', '`second`'],
         'widths': [2, 4, 4], 'row_h': 0.8, 'size': 26,
         'rows': [
             ['a number', '`5`', '`6`'],
             ['a list', '`[(1, 0), (2, 0)]`', '`[(1, 0), (2, 0)]`'],
         ],
         'callout': 'Changing the list through one name changed it for the other',
         'tone': 'green',
         'notes': 'Ask why before the next slide.'},

        {'kind': 'figure', 'title': 'Step 4 · What happened?', 'tag': 'Activity',
         'figure': '/img/lesson-m4-02/number-vs-list.svg', 'crop': (0, 0, 1, 0.84),
         'caption': 'A list can grow, so it\'s kept somewhere else, and the variable holds its '
                    '**address**. Copying the address gives you a second way to get to the '
                    '**same list**.',
         'notes': 'The picture uses other names: a and b for the number, path and same_path for the '
                  'list. This adds to Lesson 1-9 and doesn\'t replace it: a variable is still a memory '
                  'location that holds one value. To act it out, give two students slips with the '
                  'same post office box number. One puts something in the box, and the other finds '
                  'it. Nothing in this course needs a copy of a list, so leave copy() out.'},

        {'kind': 'bullets', 'title': 'Step 4 · Handing a list to a function', 'tag': 'Activity',
         'bullets': [
             'The function gets the **address**',
             'So if it appends to the list, **your list changes**',
         ],
         'callout': 'You\'ll use that in Module 5',
         'tone': 'teal', 'size': 32},

        {'kind': 'check',
         'question': 'What does `scores` hold after these three lines?\n`scores = [10, 20]`, '
                     '`backup = scores`, `backup.append(30)`',
         'options': ['`[10, 20]`', '`[10, 20, 30]`', '`[30]`',
                     'Nothing. Python stops with an error'],
         'answer': 1,
         'explanation': '`backup = scores` copied the address and not the list. There\'s one list, '
                        'with two names.'},

        {'kind': 'check',
         'question': 'A program has to remember every intersection where it finds an obstacle. What '
                     'should it use?',
         'options': ['One tuple, with `append()`', 'A list of tuples', 'A tuple of lists',
                     'Two variables, `x` and `y`'],
         'answer': 1,
         'explanation': 'Each position is a pair that never changes, so it\'s a tuple. The '
                        'collection grows, so it\'s a list.'},

        # --- Step 5 ---
        {'kind': 'bullets', 'title': 'Step 5 · Run the main program', 'tag': 'Activity',
         'bullets': [
             'Set the run line back to `test_delivery()`',
             'The stops: (2, 3), (1, 0), (3, 1), (2, 2), (0, 0)',
         ],
         'callout': '**Predict:** which deliveries will work?',
         'tone': 'orange', 'size': 30},

        {'kind': 'code', 'title': 'Step 5 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
[(1, 0), (2, 0), (2, 1), (2, 2), (2, 3)]
moving: from (0, 0) to: (1, 0)
moving: from (1, 0) to: (2, 0)
moving: from (2, 0) to: (2, 1)
moving: from (2, 1) to: (2, 2)
moving: from (2, 2) to: (2, 3)
new position: (2, 3) heading: 0
computing path from: (2, 3) to: (1, 0)
[]
new position: (2, 3) heading: 0
...
''',
         'code_size': 18,
         'callout': 'Only the first. The second path is empty, so the robot never leaves (2, 3).',
         'tone': 'green',
         'notes': 'Every delivery after the second goes wrong too.'},

        {'kind': 'bullets', 'title': 'Challenge', 'tag': 'Activity',
         'bullets': ['Where does the robot end up after all five deliveries?',
                     'Work it out before you look'],
         'size': 32,
         'notes': 'Answer: (3, 3). The third path is one step, (2, 3) to (3, 3). The last two trips '
                  'are west or south, so those paths are empty.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'Turn-by-turn directions',
              'A map app builds its list of turns one at a time, and doesn\'t know how long the '
              'list will be when it starts.'),
             ('Shared documents', 'One document, two people',
              'Send a link to a shared document and there\'s still one document. When your friend '
              'types in it, you see it.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'How does the planner build a path when it doesn\'t know how long it will be?',
             'Why is a position a tuple and a path a list?',
             'What can\'t your planner do yet?',
         ],
         'next': 'the two missing directions, and a test that checks every path for you',
         'notes': 'Answers: 1. It starts with an empty list, and each trip around a loop appends one '
                  'position. 2. A position is a pair that never changes. A path grows. 3. Go west or '
                  'south. Exit ticket: write the path from (1, 1) to (3, 2). Answer: (2, 1), (3, 1), '
                  '(3, 2). The finished section of robot.py is in the page\'s teacher mode.'},
    ],
}
