"""Module 5, Lesson 5-4 · Testing and Swapping.

Same order as the lesson page: the five properties, the test built from them,
both planners through it, then the swap. Pictures: scripts/figures/stills/m5b.js.
"""

FIG = './decks/m5/fig/'

DECK = {
    'module': 5, 'lesson': 4,
    'doc': 'module-05-pathfinding/lesson-04-testing-and-swapping',
    'title': 'Testing and Swapping',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what must be true of any correct path',
             'Write a test that checks those things',
             'Hand one function to another function',
             'Swap Manhattan for BFS by changing one name',
         ],
         'notes': '50 to 60 minutes. The robot stays on the desk.'},

        {'kind': 'bullets', 'title': 'More than one right answer',
         'bullets': [
             'Compare your path for Test 1 with a classmate\'s',
             'They may be different, and **both right**',
             'Module 4\'s test compares a path with **one** expected list. It would call one of you '
             'wrong.',
         ],
         'size': 30,
         'callout': 'Today you write a test that accepts every right answer',
         'tone': 'teal',
         'notes': 'Test 1 is (0, 0) to (3, 3) with nothing blocked, from Lesson 5-3. Have pairs compare '
                  'their paths on the screen.'},

        # --- What must be true of any correct path? ---
        {'kind': 'bullets', 'title': 'What must be true of any correct path?', 'tag': 'Discuss',
         'bullets': [
             'You know S, D and what\'s blocked',
             'Someone hands you a path. You **don\'t know** which path to expect.',
             'What would you check?',
         ],
         'figure': FIG + 's5-4-wall.svg', 'split': 0.5, 'size': 30,
         'notes': 'Collect ideas on the board. The next slide has the five.'},

        {'kind': 'bullets', 'title': 'Five things to check', 'tag': 'Discuss',
         'bullets': [
             '**1.** The first step is next to S',
             '**2.** The last step is D',
             '**3.** Every step is next to the one before it',
             '**4.** No step is blocked',
             '**5.** It has the number of steps you expect',
         ],
         'size': 32,
         'callout': 'These are called **properties**',
         'tone': 'teal',
         'notes': 'Leave these on the board. Students write a check for each one.'},

        {'kind': 'bullets', 'title': 'Make four paths', 'tag': 'Try it',
         'lead': 'Here, the right number of steps is 7. Make a path that:', 'lead_h': 0.9,
         'bullets': [
             '**1.** passes all five',
             '**2.** fails **only** number 2',
             '**3.** fails **only** number 3',
             '**4.** fails **only** number 4',
         ],
         'figure': FIG + 's5-4-wall.svg', 'split': 0.5, 'size': 28,
         'notes': 'On the lesson page this is an animation: click intersections in order to draw a path. '
                  'You can jump over intersections, or go straight through the wall. Say which '
                  'properties it will fail, then press Check it.'},

        {'kind': 'figure', 'title': 'Check your paths: 1 and 2', 'tag': 'Try it',
         'figure': FIG + 's5-4-paths-1-2.svg',
         'notes': 'There are others. 1: (0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0). 2: the '
                  'same, but the last step is (2, 1).'},

        {'kind': 'figure', 'title': 'Check your paths: 3 and 4', 'tag': 'Try it',
         'figure': FIG + 's5-4-paths-3-4.svg',
         'notes': 'Both have seven steps. 3: (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (3, 0). '
                  '4: (1, 0), (1, 1), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0).'},

        {'kind': 'table', 'title': 'A property test',
         'headers': ['The test', 'What it asks'],
         'widths': [4, 6], 'row_h': 1.0, 'size': 26,
         'rows': [
             ['Exact match (Module 4)', 'Is this the path I expected?'],
             ['**Property test**', 'Is everything true that has to be true?'],
         ]},

        {'kind': 'check',
         'question': 'Why is this better for BFS than comparing with one expected path?',
         'options': ['It accepts every correct path, and still catches the bad ones',
                     'It runs faster',
                     'It doesn\'t need to know the destination',
                     'It isn\'t. An exact match is always better'],
         'answer': 0,
         'explanation': 'BFS has many right answers, and Manhattan has only one. So `run_test()` from '
                        'Module 4 stays in your file for Manhattan.'},

        # --- Activity · Build the test ---
        {'kind': 'table', 'title': 'Add the test functions', 'tag': 'Activity',
         'lead': 'Paste them from the lesson page, at the end of the BFS PLANNER section.',
         'headers': ['Function', 'What it does', 'Who writes it'],
         'widths': [3.5, 5.8, 2.2], 'row_h': 0.6, 'size': 20,
         'rows': [
             ['`manhattan_distance()`', 'steps between two positions, with nothing in the way',
              'you, Step 1'],
             ['`is_neighbor()`', 'are two positions one step apart?', 'you, Step 1'],
             ['`check_path()`', 'lists everything wrong with a path', 'you, Step 2'],
             ['`run_path_test()`', 'prints PASS or FAIL for one trip', 'you, Step 3'],
             ['`run_no_path_test()`', 'the same, when there\'s no way through', 'you, Step 3'],
             ['`run_all_tests()`', 'runs all six tests on one planner', 'finished'],
             ['`navigate()`', 'plans a trip and prints the path', 'finished'],
         ]},

        {'kind': 'bullets', 'title': 'Step 1 · Two small helpers', 'tag': 'Activity',
         'bullets': [
             '`manhattan_distance()` adds the difference in x and the difference in y',
             'Either one could be negative, so put `abs()` around each: `abs(-3)` is 3',
             '`is_neighbor()` says whether that distance is **exactly 1**',
         ],
         'size': 24, 'split': 0.36,
         'code': '''
def manhattan_distance(a, b):
    """Steps between a and b with nothing in the way."""
    pass

def is_neighbor(a, b):
    """True when a and b are one step apart."""
    pass
''',
         'code_size': 17},

        {'kind': 'code', 'title': 'Step 1 · Test the helpers', 'tag': 'Activity',
         'lead': 'Put these in the run line:', 'lead_h': 0.7,
         'code': '''
print(manhattan_distance((3, 0), (1, 2)))
print(is_neighbor((1, 1), (1, 2)), is_neighbor((1, 1), (2, 2)))
''',
         'code_size': 22,
         'callout': '**Predict** what they print',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 1 · Check your output', 'tag': 'Activity',
         'code': '''
4
True False
''',
         'code_size': 28,
         'callout': '(2, 2) is on the diagonal from (1, 1), so it\'s two steps away',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 2 · check_path()', 'tag': 'Activity',
         'lead': 'It returns a **list of problems**, one sentence for each thing that\'s wrong. An empty '
                 'list means that the path is good.',
         'lead_h': 1.0,
         'code': '''
def check_path(path, start, destination):
    """Return a list of everything wrong with path as a route
    from start to destination; [] means it is good."""
    # problems = []
    # an empty path is fine only if already there; return
    # 1. first step next to the start?
    # 2. last step the destination?
    # 3. every step next to the one before it?
    # 4. no step in BLOCKED?
    # return problems
    pass
''',
         'code_size': 19,
         'notes': 'Why not True or False? "drives through blocked intersection (1, 0)" tells you what to '
                  'fix, and "False" doesn\'t. Property 5, the number of steps, is checked in '
                  'run_path_test(). More support: give pairs is_neighbor() and the first two '
                  'properties.'},

        {'kind': 'bullets', 'title': 'Step 2 · First, last, and every step', 'tag': 'Activity',
         'bullets': [
             '`path[0]` is the first step',
             '`path[-1]` is the **last** one. A negative index counts from the end.',
             'For property 3, start the loop at the **second** step, and compare each one with the one '
             'before it',
         ],
         'size': 32},

        {'kind': 'code', 'title': 'Step 2 · Build a sentence', 'tag': 'Activity',
         'lead': 'Join the parts with `+`. `str()` turns a position into text:', 'lead_h': 0.8,
         'code': '''
"first step " + str(path[0]) + " is not next to the start " + str(start)
''',
         'code_size': 20,
         'callout': 'Name the step that\'s wrong, so you know what to fix',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Step 2 · Try it', 'tag': 'Activity',
         'bullets': [
             'Use paths from the animation',
             'Set `BLOCKED` first, at the top of the file',
             'Print `check_path()` for one good path and one bad one',
         ],
         'size': 30,
         'callout': '**Success:** the good path gives `[]`, and the bad one names the step that\'s wrong',
         'tone': 'green'},

        # --- Step 3 ---
        {'kind': 'bullets', 'title': 'Step 3 · Handing over a function', 'tag': 'Activity',
         'lead': 'Three versions of line 10:', 'lead_h': 0.8,
         'bullets': [
             '`try_it(double)`',
             '`try_it(triple)`',
             '`try_it(double())`',
         ],
         'size': 30, 'split': 0.46,
         'code': '''
def double(n):
    return n * 2

def triple(n):
    return n * 3

def try_it(job):
    print(job(5))

try_it(double)
''',
         'code_size': 19,
         'callout': '**Predict** what each version prints. One stops with an error.',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose line 10, then press Run. Try all '
                  'three.'},

        {'kind': 'table', 'title': 'Step 3 · Check your prediction', 'tag': 'Activity',
         'headers': ['Line 10', 'What happens'],
         'widths': [4, 6], 'row_h': 0.8, 'size': 26,
         'rows': [
             ['`try_it(double)`', 'prints `10`'],
             ['`try_it(triple)`', 'prints `15`'],
             ['`try_it(double())`', 'stops with a `TypeError`'],
         ],
         'callout': 'What do the parentheses change?',
         'tone': 'orange',
         'notes': 'Ask before the next slide.'},

        {'kind': 'bullets', 'title': 'Step 3 · What do the parentheses change?', 'tag': 'Activity',
         'bullets': [
             '`double` with no parentheses is **the function itself**. You hand it over, and `job(5)` '
             'calls it later.',
             '`double()` **calls it right away**. There\'s nothing for `n`, so the program stops.',
         ],
         'size': 30,
         'callout': 'In your test, `planner(start, destination)` calls whichever planner you handed in',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 3 · Write the two tests', 'tag': 'Activity',
         'code': '''
def run_path_test(test_name, planner, start, destination, expected_steps):
    """Ask planner for a path, check the five properties, print
    PASS or FAIL with the path; return True on a pass."""
    # path = planner(start, destination)
    # problems from check_path(), plus 5. the step count
    # no problems: print "  PASS ", test_name, "", path
    # otherwise: print "  FAIL " the same way, then each
    # problem on its own line, "          - " in front
    pass

def run_no_path_test(test_name, planner, start, destination):
    """For a walled-off destination the only right answer is
    []; print PASS or FAIL and return True on a pass."""
    pass
''',
         'code_size': 18,
         'notes': 'Why two? When there\'s no way through, the right answer is an empty path, and '
                  'check_path() can\'t know that. They return True so that run_all_tests() can count '
                  'the passes.'},

        {'kind': 'code', 'title': 'Step 3 · What PASS and FAIL look like', 'tag': 'Activity',
         'code': '''
  PASS  open (0, 0) to (0, 3)  [(0, 1), (0, 2), (0, 3)]
  FAIL  wall at (1,0),(1,1): (0,0) to (3,0)  [(0, 1), (1, 1), (2, 1), (3, 1), (3, 0)]
          - drives through blocked intersection (1, 1)
          - expected 7 steps, got 5
''',
         'code_size': 20,
         'callout': 'Every problem gets its own line',
         'tone': 'teal',
         'notes': 'Students\' sentences can be different, as long as each one names the step.'},

        {'kind': 'check',
         'question': 'A planner returns `[(0, 1), (0, 3)]` for the trip from (0, 0) to (0, 3). What does '
                     '`check_path()` say?',
         'options': ['step (0, 3) is not next to (0, 1)',
                     'first step (0, 1) is not next to the start (0, 0)',
                     'last step (0, 3) is not the destination (0, 3)',
                     'Nothing. It reaches the destination'],
         'answer': 0,
         'explanation': 'The first and last steps are fine. The jump in the middle breaks property 3. The '
                        'step count is wrong too, and `run_path_test()` adds that.',
         'notes': 'Answer: A. This is also the exit ticket.'},

        # --- Activity · Test both planners ---
        {'kind': 'code', 'title': 'Test both planners', 'tag': 'Activity',
         'lead': 'Set the run line to `test_harness()`. It runs six tests on each planner: four with '
                 'nothing blocked, one with a wall and one walled off.',
         'lead_h': 1.1,
         'code': '''
def test_harness():
    run_all_tests("Manhattan", compute_manhattan_path)
    run_all_tests("BFS", compute_bfs_path)
''',
         'code_size': 24,
         'callout': '**Predict** how many each planner will pass. **Success:** BFS passes 6 of 6.',
         'tone': 'orange',
         'notes': 'Let students find Manhattan\'s FAIL lines by running it. Don\'t tell them first. '
                  'Watch for compute_bfs_path() with the parentheses. It stops with an error. Go back '
                  'to the animation in Step 3.'},

        {'kind': 'code', 'title': 'Check your output: Manhattan', 'tag': 'Activity',
         'lead': 'The four tests with nothing blocked pass. Then:', 'lead_h': 0.7,
         'code': '''
computing path from: (0, 0) to: (3, 0)
  FAIL  wall at (1,0),(1,1): (0,0) to (3,0)  [(1, 0), (2, 0), (3, 0)]
          - drives through blocked intersection (1, 0)
          - expected 7 steps, got 3
computing path from: (0, 0) to: (3, 0)
  FAIL  walled off: (0,0) to (3,0)  [(1, 0), (2, 0), (3, 0)]
          - there is no way through, so the path should be empty
Manhattan: 4 of 6 passed
''',
         'code_size': 20,
         'callout': 'Nothing is wrong with your Manhattan planner. It has no idea what a wall is.',
         'tone': 'green',
         'notes': 'It goes across and then up or down, as they built it. The page shows the whole '
                  'printout.'},

        {'kind': 'code', 'title': 'Check your helpers and check_path()', 'tag': 'Activity',
         'code': '''
def manhattan_distance(a, b):
    """Steps between a and b with nothing in the way."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def is_neighbor(a, b):
    """True when a and b are one step apart."""
    return manhattan_distance(a, b) == 1

def check_path(path, start, destination):
    """Return a list of everything wrong with path as a route
    from start to destination; [] means it is good."""
    problems = []
    if len(path) == 0:
        if start != destination:
            problems.append("empty path, but the robot is not at the destination")
        return problems
''',
         'code_size': 17,
         'notes': 'Show these only after students have run both planners. check_path() goes on, on the '
                  'next slide.'},

        {'kind': 'code', 'title': 'Check your check_path(), continued', 'tag': 'Activity',
         'code': '''
    if not is_neighbor(start, path[0]):
        problems.append("first step " + str(path[0]) + " is not next to the start " + str(start))
    if path[-1] != destination:
        problems.append("last step " + str(path[-1]) + " is not the destination " + str(destination))
    for i in range(1, len(path)):
        if not is_neighbor(path[i - 1], path[i]):
            problems.append("step " + str(path[i]) + " is not next to " + str(path[i - 1]))
    for step in path:
        if step in BLOCKED:
            problems.append("drives through blocked intersection " + str(step))
    return problems
''',
         'code_size': 18,
         'callout': 'Your sentences can be different, as long as each one names the step',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Check your run_path_test()', 'tag': 'Activity',
         'code': '''
def run_path_test(test_name, planner, start, destination, expected_steps):
    """Ask planner for a path, check the five properties, print
    PASS or FAIL with the path; return True on a pass."""
    path = planner(start, destination)
    problems = check_path(path, start, destination)
    if len(path) != expected_steps:
        problems.append("expected " + str(expected_steps) + " steps, got " + str(len(path)))
    if len(problems) == 0:
        print("  PASS ", test_name, "", path)
        return True
    print("  FAIL ", test_name, "", path)
    for problem in problems:
        print("          -", problem)
    return False
''',
         'code_size': 18,
         'notes': 'run_no_path_test() is shorter: it passes when len(path) == 0. It\'s in the same '
                  'Reveal on the page.'},

        # --- Activity · Swap the planner ---
        {'kind': 'bullets', 'title': 'Swap the planner', 'tag': 'Activity',
         'bullets': [
             '`navigate()` plans a trip with the planner you hand it, prints the path and tells you '
             'where the robot would be',
             'Write `test_swap()`. It blocks `(2, 0)`.',
             'It drives (on the screen) from (0, 0) to (3, 3) **and back**',
             'First with one planner, and then with the other',
         ],
         'size': 28,
         'notes': 'navigate() is finished. test_swap() needs global BLOCKED, as in Lesson 5-3.'},

        {'kind': 'code', 'title': 'The first trip, with each planner', 'tag': 'Activity',
         'code': '''
position = navigate(compute_manhattan_path, (0, 0), (3, 3))   # through the wall
position = navigate(compute_bfs_path, (0, 0), (3, 3))         # around it
''',
         'code_size': 20,
         'callout': 'Which part of the line changed?',
         'tone': 'orange',
         'notes': 'Only the name of the planner. That\'s all it takes to give the robot a new planner. '
                  'For the trip back, start from position.'},

        {'kind': 'code', 'title': 'Check your output', 'tag': 'Activity',
         'code': '''
Manhattan:
computing path from: (0, 0) to: (3, 3)
  Path from (0, 0) to (3, 3) : [(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]  Steps: 6
computing path from: (3, 3) to: (0, 0)
  Path from (3, 3) to (0, 0) : [(2, 3), (1, 3), (0, 3), (0, 2), (0, 1), (0, 0)]  Steps: 6
BFS:
  Path from (0, 0) to (3, 3) : [(1, 0), (1, 1), (2, 1), (3, 1), (3, 2), (3, 3)]  Steps: 6
  Path from (3, 3) to (0, 0) : [(2, 3), (1, 3), (0, 3), (0, 2), (0, 1), (0, 0)]  Steps: 6
''',
         'code_size': 18,
         'callout': 'Manhattan goes through (2, 0) on the way there. BFS goes around, and it isn\'t any '
                    'longer.',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Challenge', 'tag': 'Activity',
         'bullets': [
             'Add a sixth property: "no intersection is in the path twice"',
             'Can BFS ever fail it?',
         ],
         'size': 32,
         'notes': 'BFS can\'t fail it, because every step has a smaller number than the one before. A '
                  'planner with a mistake in it could.'},

        # --- Optional extension ---
        {'kind': 'bullets', 'title': 'Optional: testing planner objects', 'tag': 'Optional extension',
         'bullets': [
             'With the classes from Lesson 5-3, you hand over an **object**, and the test calls its '
             'method',
             '`check_path()` has to know what\'s blocked, but that list is inside the planner now',
             'So the test keeps its own copy, and gives the planner **the same list**',
         ],
         'size': 24, 'split': 0.45,
         'code': '''
run_all_tests("Manhattan", Manhattan())
run_all_tests("BFS", BFS())

# inside the harness:
path = planner.compute_path(start, destination)
HARNESS_BLOCKED = [(1, 0)]
planner.blocked = HARNESS_BLOCKED
''',
         'code_size': 16,
         'notes': 'For students who built the classes in Lesson 5-3. The next slide has the changes.'},

        {'kind': 'steps', 'title': 'Optional: four changes', 'tag': 'Optional extension',
         'lead': 'Above `manhattan_distance()`, add `HARNESS_BLOCKED = []`. Then:', 'lead_h': 0.65,
         'steps': [
             '`run_path_test()` and `run_no_path_test()` call `planner.compute_path(start, destination)`',
             '`run_all_tests()` says `global HARNESS_BLOCKED`. Where it set `BLOCKED`, it now sets '
             '`HARNESS_BLOCKED`, and then `planner.blocked = HARNESS_BLOCKED`.',
             '`check_path()` reads `HARNESS_BLOCKED`',
             '`test_harness()` hands in `Manhattan()` and `BFS()`',
         ],
         'size': 22,
         'notes': 'navigate() calls planner.compute_path(...) too. In test_swap(), set blocked on a '
                  'Manhattan() and on planner before handing each one over.'},

        {'kind': 'check', 'tag': 'Optional extension',
         'question': 'Why does `check_path()` read `HARNESS_BLOCKED` and not `planner.blocked`?',
         'options': ['It is handed the path, the start and the destination, but not the planner',
                     'Objects cannot have lists',
                     '`planner.blocked` is always empty',
                     'They are two different lists'],
         'answer': 0,
         'explanation': 'They\'re two names for one list. `check_path()` can only see the one that\'s in '
                        'the file.'},

        {'kind': 'cards',
         'cards': [
             ('Software', 'Thousands of tests a second',
              'Some test tools make up thousands of random inputs, and check what must be true of every '
              'answer.'),
             ('Robotics', 'Test before you drive',
              'Robot teams test a planner on a laptop first. If the robot then goes wrong, they know '
              'the planner isn\'t the reason.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why can\'t one expected list test BFS?',
             'What are the five properties of a good path?',
             'What do you hand over in `run_all_tests("BFS", compute_bfs_path)`?',
         ],
         'next': 'the robot comes back. It finds a box with its rangefinder, and adds it to the blocked list',
         'notes': 'Answers: 1. BFS has many correct answers. 2. It starts next to the start, ends at the '
                  'destination, never jumps, never uses a blocked intersection, and has the number of '
                  'steps you expect. 3. The function itself, with no parentheses. Exit ticket: the '
                  '[(0, 1), (0, 3)] question.'},
    ],
}
