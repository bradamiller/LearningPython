"""Module 6, Lesson 6-2. Stills: scripts/figures/stills/m6.js."""

FIG = './decks/m6/fig/'

DECK = {
    'module': 6, 'lesson': 2,
    'doc': 'module-06-dijkstra/lesson-02-weights-in-the-graph',
    'title': 'Weights in the Graph',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Store a slow segment so that it counts in both directions',
             'Write a function that adds up the cost of a route',
             'Show that BFS doesn\'t always find the cheapest route',
         ],
         'notes': '45 to 55 minutes, robot on the desk. Students need the weight they measured in '
                  'Lesson 6-1. They put it in the program, write a function that adds up any route, and '
                  'test BFS with it.'},

        {'kind': 'figure', 'title': 'Find the cheapest routes', 'tag': 'Activity',
         'figure': FIG + 's6-2-trips.svg', 'still': True,
         'caption': 'For each trip from S to D, find the cheapest route. Every road without a number '
                    'costs 1. Write down the lowest cost.',
         'notes': 'On the lesson page this is an animation: click out a route and watch the cost. It says '
                  'when no route is cheaper. Then look at The way back: is the slow road slow in that '
                  'direction too?'},

        {'kind': 'figure', 'title': 'Check your costs', 'tag': 'Activity',
         'figure': FIG + 's6-2-trips-best.svg', 'still': True,
         'caption': 'All three can be done for **5**. The road is just as slow the other way.',
         'notes': 'Other routes that cost 5 are right too.'},

        {'kind': 'code', 'title': 'Paste above `RUN` (1 of 2)', 'tag': 'Activity',
         'code': '''
# ===== WEIGHTED GRAPH =====
# The grid with a cost on every edge. A normal block costs 1;
# a slow segment costs what you measured in Lesson 6-1. The
# slow list is kept the way GRID GRAPH keeps BLOCKED, and
# weight() is the one question every planner asks of it.
# path_cost() adds a route up; check_cost() is a sixth
# property for the BFS PLANNER's harness, and BFS fails it.
SLOW_EDGES = []          # (a, b, cost), one per slow segment
''',
         'code_size': 20,
         'notes': 'It\'s one paste from the lesson page, shown here on two slides.'},

        {'kind': 'code', 'title': 'Paste above `RUN` (2 of 2)', 'tag': 'Activity',
         'code': '''
def weight(a, b):
    """Cost of driving from a to b: the slow cost if that
    segment is in SLOW_EDGES, in either order; otherwise 1."""
    pass

def path_cost(position, path):
    """Total cost of driving path from position: the weight
    of every segment, starting with position to path[0]."""
    pass

def check_cost(test_name, start, destination, path, expected_cost):
    """Print PASS if path costs expected_cost, else FAIL with
    the cost and the path; return True on a pass."""
    pass
''',
         'code_size': 19},

        {'kind': 'code', 'title': 'How a slow road is stored', 'tag': 'Activity',
         'lead': 'A slow road belongs to **two** intersections. So each entry has both ends, and then '
                 'the cost. This is one slow road with a weight of 5:',
         'lead_h': 1.4, 'size': 28,
         'code': 'SLOW_EDGES = [((0, 1), (0, 2), 5)]',
         'code_size': 30},

        {'kind': 'bullets', 'title': 'Step 1 · `weight()`', 'tag': 'Activity',
         'lead': '`weight(a, b)` says what it costs to drive from a to b.',
         'lead_h': 0.7,
         'bullets': [
             'Go through the list. If this road is on it, return its cost.',
             'If the loop ends and nothing matched, return 1',
             'Take an entry apart in the `for` line: `for (end1, end2, cost) in SLOW_EDGES:`',
             'The robot can drive the road either way. When does an entry match?',
         ],
         'size': 28,
         'notes': 'It matches when a is one end and b is the other, or the other way around. The missing '
                  'or is the mistake to look for.'},

        {'kind': 'bullets', 'title': 'Step 1 · Test it', 'tag': 'Activity',
         'lead': 'Write `test_weights()`. It sets `SLOW_EDGES` to your own slow segment, with '
                 '`global SLOW_EDGES` first. Then it prints the weight of:',
         'lead_h': 1.2,
         'bullets': [
             'your slow segment',
             'the same one, **backward**',
             'an ordinary one',
         ],
         'callout': '**Success:** you get your weight, your weight and 1',
         'tone': 'green', 'size': 28,
         'notes': 'If the backward line prints 1, the match only works in one direction: the or is '
                  'missing. Class versions: SLOW_EDGES is set as it\'s written here.'},

        {'kind': 'bullets', 'title': 'Step 2 · `path_cost()`', 'tag': 'Activity',
         'lead': 'It does what you did in the animation: it goes along the path, and adds up the weights.',
         'lead_h': 1.2,
         'bullets': [
             'You need two variables: the **total** so far, and `here`, where the robot is now',
             'Where does `here` start? When does it change?',
         ],
         'size': 30,
         'notes': 'here starts at position, and moves to each step after its weight is added.'},

        {'kind': 'code', 'title': 'Step 2 · Test Route A and Route B', 'tag': 'Activity',
         'lead': 'Add two lines to `test_weights()`, for the two routes from Lesson 6-1:',
         'code': '''
    print(path_cost((0, 0), [(0, 1), (0, 2), (0, 3)]))
    print(path_cost((0, 0), [(1, 0), (1, 1), (1, 2), (0, 2), (0, 3)]))
''',
         'code_size': 20,
         'callout': '**Predict:** with your weight, what should each one print?',
         'tone': 'orange',
         'notes': 'With a weight of 5, that\'s 7 and 5. Students work out the expected cost by hand. If '
                  'the program tells them what to expect, the test tests nothing.'},

        {'kind': 'figure', 'title': 'Step 2 · Are both 1 too small?', 'tag': 'Activity',
         'figure': '/img/lesson-m6-02/path-cost.svg', 'crop': (0, 0.13, 1, 0.71), 'still': True,
         'caption': 'With a weight of 5, they print **7** and **5**. If both are 1 too small, the first '
                    'road is missing. It goes from `position` to `path[0]`.',
         'notes': 'The picture adds up Route A. The path doesn\'t have the start in it.'},

        {'kind': 'check',
         'question': 'Why does `path_cost()` need the position? The path is right there.',
         'options': ['It doesn\'t. It\'s never used',
                     'The start is not in the path, and the first road begins there',
                     'To check that the path is not empty',
                     'To know which way the robot faces'],
         'answer': 1,
         'explanation': 'A path is the intersections to drive TO. Without the position, the first road '
                        'would be left out.'},

        {'kind': 'bullets', 'title': 'Step 3 · Test BFS', 'tag': 'Activity',
         'bullets': [
             '`check_cost()` compares the cost of a path with the number you expect',
             'It prints PASS or FAIL, as your tests in Lesson 5-4 did, and returns `True` or `False`',
             'Write `test_cost_check()`. It plans (0,\u00a00) to (0,\u00a03) with `compute_bfs_path()`, '
             'twice:',
             ['`BLOCKED` and `SLOW_EDGES` both empty. ',
              'With the slow road, at a weight of 5. '],
         ],
         'callout': 'Work out each cheapest cost by hand. **Predict** PASS or FAIL for each',
         'tone': 'orange', 'size': 27,
         'notes': 'The cheapest costs are 3 and 5. Class versions: the plan comes from planner.compute_path(), and planner.blocked = [] '
                  'empties the blocked list.'},

        {'kind': 'code', 'title': 'Step 3 · Check your output', 'tag': 'Activity',
         'code': '''
  PASS  open grid  [(0, 1), (0, 2), (0, 3)]  cost: 3
  FAIL  slow grid  [(0, 1), (0, 2), (0, 3)]  cost: 7
          - the cheapest route costs 5
''',
         'code_size': 24,
         'callout': 'BFS didn\'t make a mistake. It found the fewest steps, as it promised. Nobody ever '
                    'told it about cost.',
         'tone': 'green',
         'notes': 'Say it exactly: BFS finds the fewest steps, and never looks at a weight. Don\'t say '
                  'that BFS is wrong. Most of it is used again in the next lesson.'},

        {'kind': 'code', 'title': 'Check your functions (1 of 2)', 'tag': 'Activity',
         'code': '''
def weight(a, b):
    """Cost of driving from a to b: the slow cost if that
    segment is in SLOW_EDGES, in either order; otherwise 1."""
    for (end1, end2, cost) in SLOW_EDGES:
        if (a == end1 and b == end2) or (a == end2 and b == end1):
            return cost
    return 1

def path_cost(position, path):
    """Total cost of driving path from position: the weight
    of every segment, starting with position to path[0]."""
    total = 0
    here = position
    for step in path:
        total = total + weight(here, step)
        here = step
    return total
''',
         'code_size': 17,
         'notes': 'Show this after they have run both tests.'},

        {'kind': 'code', 'title': 'Check your functions (2 of 2)', 'tag': 'Activity',
         'code': '''
def check_cost(test_name, start, destination, path, expected_cost):
    """Print PASS if path costs expected_cost, else FAIL with
    the cost and the path; return True on a pass."""
    cost = path_cost(start, path)
    if cost == expected_cost:
        print("  PASS ", test_name, "", path, " cost:", cost)
        return True
    print("  FAIL ", test_name, "", path, " cost:", cost)
    print("          - the cheapest route costs", expected_cost)
    return False
''',
         'code_size': 20,
         'notes': 'The two tests are in the solution, in the page\'s teacher mode.'},

        {'kind': 'check',
         'question': 'On the slow grid, BFS passes every test from Module 5 and fails only this one. What '
                     'does that tell you?',
         'options': ['BFS has to be written again from the start',
                     'It does what it promised, the fewest steps, and cost is something else',
                     'The test is wrong',
                     'The slow road should be blocked'],
         'answer': 1,
         'explanation': 'The path is connected, open and as short as possible in steps. It just isn\'t the '
                        'cheapest.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'A number on every road',
              'A map of a country has millions of roads, and each one has a length, a speed and '
              'sometimes a toll.'),
             ('Cities', 'One-way streets',
              'There, driving a road backward costs something else. What would you change in '
              '`weight()`?'),
         ],
         'notes': 'One-way streets: take out the second half of the or, and put in one entry for each '
                  'direction.'},

        {'kind': 'wrapup',
         'questions': [
             'What does `weight()` return for an ordinary road?',
             'Why does `weight()` need an `or`?',
             'What did BFS get wrong, and what did it get right?',
         ],
         'next': 'two changes turn that FAIL into a PASS',
         'notes': 'Answers: 1. 1. 2. The robot can drive the road from either end. 3. It got the fewest '
                  'steps. It didn\'t get the lowest cost, because it never looks at cost. Exit ticket: '
                  '"Why does BFS pass the test on the open grid and fail on the slow one?" On the open '
                  'grid every road costs 1, so the fewest steps is also the lowest cost.'},
    ],
}
