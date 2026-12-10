DECK = {
    'module': 6, 'lesson': 5,
    'doc': 'module-06-dijkstra/lesson-05-three-planners-one-harness',
    'title': 'Three Planners, One Harness',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write the `Dijkstra` class by copying `BFS` and making the same two changes as Lesson 6-3',
             'Give it a `self.slow_edges` list and a `weight()` method, with the slow list inside '
             'the object',
             'Run `Manhattan()`, `BFS()` and `Dijkstra()` through one harness and read the results',
             'Explain why the harness can treat three different classes the same way',
         ],
         'notes': '45 minutes. Optional extension, class track only: for students who built the '
                  'Manhattan and BFS classes in Lessons 4-3 and 5-3. Everything is Lesson 6-3 with '
                  'self. in front; students who did 6-3 carefully finish this in half an hour.'},

        {'kind': 'bullets', 'title': 'The Dijkstra class',
         'bullets': [
             'You built the `Manhattan` and `BFS` classes in Lessons 4-3 and 5-3',
             'Today: the third one, `Dijkstra`, and all three as objects through the Module 5 class harness',
             'The harness **never finds out** which one it is holding',
             'That property has a name: **polymorphism**',
         ],
         'callout': 'Did 6-3 as a function? This replaces that function with the class. Skipped ahead '
                    'from 6-3? This is where you write it.',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Where the skeleton goes',
         'bullets': [
             'Paste it **in place of** the DIJKSTRA PLANNER banner, `dijkstra_distances()` and '
             '`compute_dijkstra_path()`',
             '`closest()` sits under the new banner',
             '`compare()`, the Lesson 6-4 part and your tests stay where they are',
             'Move your Lesson 6-3 bodies into the two methods of the same job',
         ],
         'callout': 'WEIGHTED GRAPH stays too. From today it is the **harness\'s** record of the slow '
                    'edges, the way `HARNESS_BLOCKED` is its record of the blocks.',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Skeleton (1 of 3): the banner and `__init__`',
         'code': '# ===== DIJKSTRA PLANNER (class version) =====\n'
                 '# One Dijkstra object holds the grid size, ITS OWN blocked\n'
                 '# list and ITS OWN slow list, and plans by cost around both:\n'
                 '# the BFS class with a slow list and weight() added and the two\n'
                 '# Lesson 6-3 changes inside its two planning methods. Same\n'
                 '# names as the function version, with planner. in front; the 5-4 class\n'
                 '# harness tests all three planners without naming one.\n'
                 'class Dijkstra:\n'
                 '    def __init__(self, rows=4, cols=4):\n'
                 '        self.rows = rows\n'
                 '        self.cols = cols\n'
                 '        self.blocked = []\n'
                 '        self.slow_edges = []       # NEW: lives inside the planner',
         'code_size': 18},

        {'kind': 'code', 'title': 'Skeleton (2 of 3): neighbors, blocked, weight',
         'code': '    def get_neighbors(self, position):\n'
                 '        # as in BFS\n'
                 '        pass\n'
                 '\n'
                 '    def add_blocked(self, intersection):\n'
                 '        # as in BFS\n'
                 '        pass\n'
                 '\n'
                 '    def weight(self, a, b):\n'
                 '        # your function, reading self.slow_edges\n'
                 '        pass',
         'code_size': 20},

        {'kind': 'code', 'title': 'Skeleton (3 of 3): the two planning methods',
         'code': '    def dijkstra_distances(self, start, destination):\n'
                 '        # your function, with self.blocked, self.get_neighbors()\n'
                 '        # and self.weight(); closest() stays a function\n'
                 '        pass\n'
                 '\n'
                 '    def compute_path(self, start, destination):\n'
                 '        # your compute_dijkstra_path(), with\n'
                 '        # self.dijkstra_distances(start, destination),\n'
                 '        # self.get_neighbors() and self.weight()\n'
                 '        pass\n'
                 '\n'
                 'planner = Dijkstra()',
         'code_size': 20},

        {'kind': 'bullets', 'title': 'A copy of `BFS`, with one more list',
         'bullets': [
             '`BFS` holds its blocked list in `self.blocked` and has `add_blocked()` (Lesson 5-5) '
             'and `compute_path(start, destination)`',
             '`Dijkstra` is a copy of it with **one more list**, `weight()`, and the **two changes**',
             'Same shape as the other two: `compute_path(start, destination)`, told the start every '
             'call, returning a path that excludes the start',
             'You set the slow list the way you set the blocked list',
         ],
         'callout': '`planner.slow_edges = [((0, 1), (0, 2), 5)]`',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'One object called `planner`',
         'bullets': [
             'The Lesson 5-3 rule: one object called `planner`, and it is your **newest** planner',
             'Delete `planner = BFS()`',
             'Everything in Module 5 that said `planner.` now plans by cost',
             'On a grid with no slow edges it gives the same answers as before: prove it by running any '
             'Module 5 test',
         ],
         'callout': 'The one trap: `planner = BFS()` left in the file **below** the Dijkstra one '
                    'silently puts the old planner back',
         'tone': 'orange'},

        {'kind': 'check',
         'question': 'Where does the slow-edge list live in the class version, and why?',
         'options': ['In a global `SLOW_EDGES`, as in Lesson 6-2',
                     'Inside the Dijkstra object as `self.slow_edges`, like `self.blocked`: the '
                     'planner\'s own knowledge of the grid',
                     'Inside the harness',
                     'In the Navigator'],
         'answer': 1,
         'explanation': 'A class keeps its data with the methods that use it. The blocked list moved '
                        'inside BFS in Lesson 5-3 for the same reason; the slow list follows it.'},

        {'kind': 'code', 'title': 'Testing three planners with one harness',
         'lead': 'The Lesson 5-4 class harness is handed an object and calls its methods:',
         'code': 'run_all_tests("Manhattan", Manhattan())\n'
                 'run_all_tests("BFS",       BFS())\n'
                 'run_all_tests("Dijkstra",  Dijkstra())',
         'code_size': 24,
         'callout': 'Inside, every line is `planner.compute_path(start, destination)` or sets '
                    '`planner.blocked`. **Nothing in the harness names a class.**',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'The slow list, in two places',
         'bullets': [
             'The seventh case sets the slow list **on the planner**, so it can plan by cost',
             'And in `SLOW_EDGES`, so `path_cost()` adds up the true weights whichever planner '
             'is being tested',
             'Two names, one list, as `HARNESS_BLOCKED` and `planner.blocked` are',
         ],
         'callout': '`SLOW_EDGES = [((0, 1), (0, 2), 5)]` then `planner.slow_edges = SLOW_EDGES`',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Three edits to the harness',
         'tag': 'Harness',
         'steps': [
             '`run_all_tests()` says `global SLOW_EDGES` too, and next to the first '
             '`planner.blocked = HARNESS_BLOCKED` it sets `SLOW_EDGES = []` and '
             '`planner.slow_edges = SLOW_EDGES`.',
             'The seventh case sets `SLOW_EDGES = [((0, 1), (0, 2), 5)]` and '
             '`planner.slow_edges = SLOW_EDGES`, plans with `planner.compute_path((0, 0), (0, 3))`, '
             'and sets `SLOW_EDGES = []` after its check.',
             '`compare()` makes a fresh `BFS()` and a fresh `Dijkstra()`, and a fresh object knows '
             'nothing, so each one gets `p.slow_edges = SLOW_EDGES` before it plans. `BFS` never '
             'reads it.',
         ],
         'size': 20,
         'notes': 'compare()\'s new line makes the polymorphism point from the other side: a planner '
                  'that cannot use the slow list is still given it, and nothing checks which one it is.'},

        {'kind': 'code', 'title': 'Manhattan and BFS get a slow list too',
         'lead': 'One they never read, exactly as `Manhattan` got a `blocked` list in Lesson 5-3:',
         'lead_h': 1.0,
         'code': 'class BFS:\n'
                 '    def __init__(self, rows=4, cols=4):\n'
                 '        # ...\n'
                 '        self.slow_edges = []    # never read: BFS does not plan by cost',
         'code_size': 20,
         'notes': 'The slow_edges list that BFS never reads is the teaching moment. Ask why it is '
                  'there. Python would let the harness set planner.slow_edges on any object anyway; '
                  'the line in __init__ writes the shape down, so a reader of the class sees every '
                  'planner has one.'},

        {'kind': 'code', 'title': 'Functions (6-3), then objects (6-5)',
         'code': '# Functions (6-3)\n'
                 'run_all_tests("Dijkstra", compute_dijkstra_path)\n'
                 '\n'
                 'path = planner(position, destination)\n'
                 'SLOW_EDGES = [((0, 1), (0, 2), 5)]\n'
                 '\n'
                 '# Objects (6-5)\n'
                 'run_all_tests("Dijkstra", Dijkstra())\n'
                 '\n'
                 'path = planner.compute_path(start, destination)\n'
                 'SLOW_EDGES = [((0, 1), (0, 2), 5)]\n'
                 'planner.slow_edges = SLOW_EDGES',
         'code_size': 20,
         'notes': 'On the lesson page these are two blocks side by side; the slide stacks them.'},

        {'kind': 'bullets', 'title': 'That is polymorphism',
         'bullets': [
             'Three classes, one set of method names, one harness that works on any of them',
             'Code written against a **shape**, the names a planner answers to, rather than against '
             'one particular class',
             'You have used it since Lesson 5-4, where the harness was handed a function',
             'Objects make the shape explicit: the **same method and the same lists** on every planner',
         ],
         'notes': 'The word is introduced here because students have now done the thing three times: '
                  'the Lesson 5-4 function swap, the Lesson 5-4 class extension, and this. Name it, '
                  'point at the harness, and move on; a lecture on OOP terminology would undo the '
                  'lightness that made the class track work.'},

        {'kind': 'figure', 'title': 'One shape, three classes',
         'figure': '/img/lesson-m6-05/three-planners-2.svg',
         'caption': 'The lists a planner cannot use are still there, never read, so the harness can '
                    'set them on any of the three.'},

        {'kind': 'check',
         'question': 'Why does `BFS` get a `slow_edges` list it never reads?',
         'options': ['Python requires every class to have the same attributes',
                     'So every planner has the same shape, and the harness can set `planner.slow_edges` '
                     'on whichever one it holds without checking: the reason `Manhattan` has a blocked '
                     'list it never reads',
                     'Because BFS secretly uses weights',
                     'It does not; the harness skips BFS'],
         'answer': 1,
         'explanation': 'The harness is written against the shape. A planner that cannot use a piece of '
                        'information still has a place for it, so the harness needs no if for each '
                        'class, which is exactly what polymorphism avoids.'},

        {'kind': 'steps', 'title': 'Activity · Build it, test it, read the results',
         'steps': [
             'Fill in the `Dijkstra` methods: `get_neighbors()` and `add_blocked()` as in `BFS`, '
             '`weight()` with `self.slow_edges` for `SLOW_EDGES`, and `dijkstra_distances()` and '
             '`compute_path()` from your 6-3 bodies. Delete `planner = BFS()`.',
             'Give `Manhattan` and `BFS` a `self.slow_edges = []` they never read.',
             'Make the three harness edits. `test_three_planners()` hands in `Manhattan()`, `BFS()` '
             'and `Dijkstra()`; `test_cost_grid()` sets `SLOW_EDGES`, empties `planner.blocked`, sets '
             '`planner.slow_edges = SLOW_EDGES` and draws `planner.dijkstra_distances((0, 0), (0, 3))` '
             'with `planner.blocked`. Run `test_three_planners()`.',
         ],
         'size': 19,
         'notes': 'Step 1: fill in each method with the self. changes its comment names. Step 3: set '
                  'the run line to test_three_planners().'},

        {'kind': 'code', 'title': 'Expected, on the slow grid',
         'tag': 'Activity',
         'code': '=== Manhattan ===   blocked cases FAIL, cost FAIL     4 of 7\n'
                 '=== BFS ===         blocked cases PASS, cost FAIL     6 of 7\n'
                 '=== Dijkstra ===    everything PASS                   7 of 7',
         'code_size': 20,
         'callout': 'Each planner fails exactly the tests that describe what it cannot do, in the '
                    'harness you wrote in Lesson 5-4, with one case added',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Step 4 · The swap on the floor',
         'tag': 'Activity',
         'bullets': [
             'In `test_drive_slow_grid()`, `PLANNER_NAME` now chooses an **object**: '
             '`planner = Dijkstra()` or `planner = BFS()`',
             'It gets `planner.slow_edges = SLOW_EDGES`, and is asked for the path with '
             '`planner.compute_path()`',
             'With the `Navigator` class, the drive is `navigator.drive_path(path)`',
             'Run both planners as in Lesson 6-4',
         ],
         'callout': 'Same test program. The only line that changes is the **class name**.',
         'tone': 'teal'},

        {'kind': 'wrapup',
         'questions': [
             'What does `Dijkstra` add to `BFS`?',
             'Why can one harness test three classes?',
             'What is that called?',
         ],
         'next': 'the end of the course: one robot.py, three planners, swapped by one name',
         'notes': 'Answers: a slow list, a weight() method, and the two changes. They answer to the '
                  'same method names. Polymorphism. Formative: the three-planner harness output; an '
                  'explanation of the slow_edges list BFS never reads. Exit ticket: "What would the '
                  'harness need if only Dijkstra could take a slow list?" (An if per class, the thing '
                  'polymorphism removes.) '
                  'This is the last lesson in the course: a robot that follows lines, drives a grid, '
                  'plans around obstacles and now plans by time, with three planners swappable by one '
                  'name, in one robot.py that has grown since Lesson 2-1.'},
    ],
}
