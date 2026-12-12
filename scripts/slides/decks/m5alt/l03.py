"""ALTERNATE Module 5 (experimental copy; build with: build.py alt5-3).
Module 5, Lesson 5-3 · Implementing compute_bfs_path().

Same order as the lesson page: the two outlines, every line a pencil step, then the two
stages (the numbers, then the walk downhill), each a slide to predict on and a slide to
check against, the five paper tests, the break-it activity, and stopping the wave at the
start. Teacher notes from the page are in the slide notes.
"""


def step(title, bullets, predict, notes=None, size=24):
    s = {'kind': 'bullets', 'title': title, 'tag': 'Activity', 'bullets': bullets,
         'size': size, 'callout': '**Predict:** ' + predict, 'tone': 'orange'}
    if notes:
        s['notes'] = notes
    return s


def check(title, output, says, notes=None, size=20):
    s = {'kind': 'code', 'title': title, 'tag': 'Activity', 'code': output,
         'code_size': size, 'callout': says, 'tone': 'green'}
    if notes:
        s['notes'] = notes
    return s

DECK = {
    'module': 5, 'lesson': 3,
    'key': 'alt5-3',
    'doc': 'experimental/module-05-alt/lesson-03-compute-bfs-path',
    'title': 'Implementing compute_bfs_path()',
    'slides': [

        {'kind': 'title',
         'objectives': [
             'Use `append()` and `pop(0)` to add to the end of a list and take from the front',
             'Match each line of `bfs_distances()` and `compute_bfs_path()` to a step of the '
             'paper method',
             'Explain why `to_visit.pop(0)` (oldest first) matters, and what `pop()` would do '
             'instead',
             'Explain why `if neighbor not in distance` is the whole "numbered once" rule',
             'Follow the two rules every planner keeps: it is told the start, and its path '
             'leaves the start out',
             'Write the walk downhill, and return `[]` when the start can\'t be reached',
             'Stop the wave once the start comes off the to-visit list',
         ],
         'notes': '75 to 85 minutes. The heart of Module 5: the steps from Lesson 5-1\'s worksheet '
                  'become about twenty lines of Python, each a step students have done with a '
                  'pencil. Have both worksheets on the desk.'},

        {'kind': 'bullets', 'title': 'From pencil to Python',
         'bullets': [
             'The worksheet\'s two parts become two functions:',
             ['`bfs_distances()` **numbers the grid** from the destination',
              '`compute_bfs_path()` **walks downhill** from the start'],
             'Build and test them **in that order**',
         ],
         'size': 28,
         'callout': 'Every test prints. The robot stays on the desk.',
         'tone': 'teal'},

        # --- Activity · The to-visit list in Python ---
        {'kind': 'code', 'title': 'Try it: try_to_visit()', 'tag': 'Activity',
         'lead': 'Lesson 5-1\'s list: add to the end, take from the front. Above `RUN`; set the '
                 'run line to `try_to_visit()`.',
         'lead_h': 1.0,
         'code': 'def try_to_visit():\n'
                 '    to_visit = [(3, 3)]\n'
                 '    to_visit.append((2, 3))\n'
                 '    to_visit.append((3, 2))\n'
                 '    print(to_visit)',
         'code_size': 22,
         'callout': '**Predict:** what prints?',
         'tone': 'orange',
         'notes': 'Practice only: students delete it when done. The robot stays on the desk.'},
        check('Step 1 · Check your output', '[(3, 3), (2, 3), (3, 2)]',
              '`append()` puts each new one on the **end**', size=24),
        {'kind': 'code', 'title': 'Step 2 · Take from the front', 'tag': 'Activity',
         'lead': 'Add to the end of `try_to_visit()`:',
         'lead_h': 0.7,
         'code': '    current = to_visit.pop(0)\n'
                 '    print(current)\n'
                 '    print(to_visit)',
         'code_size': 22,
         'callout': '**Predict:** the two lines it prints',
         'tone': 'orange'},
        check('Step 2 · Check your output', '(3, 3)\n[(2, 3), (3, 2)]',
              '`pop(0)` takes the item at index 0, the **front**, out and hands it back',
              size=24),
        {'kind': 'code', 'title': 'Step 3 · `pop()` with no index', 'tag': 'Activity',
         'lead': 'Add one more line:',
         'lead_h': 0.7,
         'code': '    print(to_visit.pop())',
         'code_size': 22,
         'callout': '**Predict:** what prints?',
         'tone': 'orange'},
        check('Step 3 · Check your output', '(3, 2)',
              '`pop()` takes from the **end**: the newest one',
              notes='Add to the end with append(), take from the front with pop(0): Lesson 5-1\'s '
                    'rule in two lines. When done, delete try_to_visit(). Break it 1 at the end of the lesson comes '
                    'back to pop().', size=24),

        {'kind': 'bullets', 'title': 'Two rules every planner follows',
         'bullets': [
             '**Rule 1: the planner is told where the robot is**',
             ['It never remembers the position: the driving code owns it'],
             '**Rule 2: the path is the intersections to drive to**',
             ['No start: `len(path)` is the steps; "already there" is `[]`'],
         ],
         'size': 24,
         'callout': 'Module 4\'s planner follows both: `compute_manhattan_path((0, 0), (0, 2))` '
                    'returns `[(0, 1), (0, 2)]`',
         'tone': 'teal',
         'notes': 'Every planner looks like compute_something_path(start, destination). One owner. '
                  'Rule 1: the driving code already knows where the robot is. If the planner kept its '
                  'own copy, the two could disagree, and the planner would plan from the wrong place. '
                  'Rule 2: two steps, no start. Keep these two rules on the board all module. Nothing '
                  'later breaks them, including the class versions and Module 6.'},

        {'kind': 'check',
         'question': 'Why must a planner be TOLD the robot\'s position instead of remembering it?',
         'options': ['So the planner and the driving code can never disagree about where the robot is',
                     'Because functions cannot store values between calls',
                     'To make the path shorter',
                     'Because the position changes while the path is being computed'],
         'answer': 0,
         'explanation': 'The driving code owns the position. Two copies of the same fact is how a planner '
                        'ends up planning from an intersection the robot left three steps ago.'},

        {'kind': 'code', 'title': 'Add to robot.py: BFS PLANNER',
         'lead': 'A new section after GRID GRAPH, above `RUN`. The banner first:',
         'lead_h': 0.7,
         'code': '# ===== BFS PLANNER =====\n'
                 '# The second planner. compute_bfs_path(start, destination)\n'
                 '# has the same shape as the MANHATTAN PLANNER\'s function and\n'
                 '# keeps the same two promises (told the position; the path\n'
                 '# leaves the start out), but it numbers the grid as a wave\n'
                 '# from the destination, so it routes AROUND whatever is in\n'
                 '# BLOCKED. Pure dictionary work: every test here runs with\n'
                 '# the robot still.',
         'code_size': 18,
         'notes': 'A planner is different work from a graph, so it gets its own section. Under the '
                  'banner come two outlines and print_grid(), which is given.'},

        {'kind': 'code', 'title': 'Skeleton, part 1: the numbers',
         'code_size': 14,
         'code': 'def bfs_distances(destination):\n'
                 '    """Steps from every reachable intersection to\n'
                 '    destination, as a dictionary: the wave of numbers."""\n'
                 '    # Program only, not a step of the algorithm: return {}\n'
                 '    # if destination is blocked.\n'
                 '    #\n'
                 "    # The worksheet's steps (Lesson 5-1):\n"
                 '    # Get ready:\n'
                 '    #   Write 0 on the destination.\n'
                 '    #   Write the destination in the to-visit list.\n'
                 '    # Repeat until every filled box is crossed out\n'
                 '    # (the to-visit list is empty):\n'
                 '    #   1. Cross out the first box: take it off the\n'
                 '    #      front. It is the current intersection.\n'
                 '    #   2. For each neighbor of current, skipping\n'
                 '    #      blocked or numbered ones:\n'
                 "    #      a. Number it: one more than current's.\n"
                 '    #      b. Add it to the end of the to-visit list.\n'
                 '    # Return the numbers.\n'
                 '    pass',
         'code_size': 14,
         'notes': 'The outlines are deliberately the longest in the module: this is the one place '
                  'in Module 5 where students need the hand-holding. The comments are the worksheet\'s '
                  'steps from Lesson 5-1, word for word, not the code. Point a stuck student at the step, '
                  'not at the answer.'},

        {'kind': 'code', 'title': 'Skeleton, part 2: the walk downhill',
         'code': 'def compute_bfs_path(start, destination):\n'
                 '    """Shortest path from start to destination around\n'
                 '    BLOCKED, as the list of intersections to drive to."""\n'
                 '    # Walk downhill from the start (worksheet 2, Part A):\n'
                 '    #  1. Number the grid: call bfs_distances(destination).\n'
                 '    #  2. If the start has no number, there is no path.\n'
                 '    #  3. Start with an empty path, standing on the start.\n'
                 '    #  4. Until you are standing on the destination:\n'
                 '    #  5.     Find the open neighbor whose number is one less\n'
                 '    #  6.     and step onto it.\n'
                 '    #  7.     Add where you are standing to the path.\n'
                 '    #  8. That path is the answer.\n'
                 '    pass',
         'code_size': 15},

        {'kind': 'bullets', 'title': 'Skeleton, part 3: print_grid()',
         'bullets': [
             'Formatting, not pathfinding: given, and **Module 6 uses it unchanged**',
             '**Far row first**, so the picture lies like the grid in front of you',
             '`"{:>3}".format(cell)`: right-aligned in three spaces',
             'Blocked shows `X`; no entry shows `.`',
         ],
         'size': 20,
         'split': 0.45,
         'code_size': 17,
         'code': '    for i in range(rows):\n'
                 '        y = rows - 1 - i\n'
                 '        line = " " + str(y) + " | "\n'
                 '        for x in range(cols):\n'
                 '            if (x, y) in blocked:\n'
                 '                cell = "X"\n'
                 '            elif (x, y) in numbers:\n'
                 '                cell = numbers[(x, y)]\n'
                 '            else:\n'
                 '                cell = "."\n'
                 '            line = line + "{:>3}".format(cell)\n'
                 '        print(line)',
         'notes': 'print_grid(rows, cols, blocked, numbers). The slide shows the loop that draws the '
                  'rows; five more lines after it print the dashed line and the x numbers along the '
                  'bottom. Students paste the whole function from the lesson page.'},

        {'kind': 'bullets', 'title': 'Matching each line of code to a pencil step',
         'bullets': [
             'Under each comment, write the Python for that step: usually one line',
             'Names you\'ve practiced: `distance` for the numbers, `to_visit` for the list',
             '"Write 0 on the destination" makes `distance` with one entry: the destination, 0',
             'Crossing out the first box is `to_visit.pop(0)`',
             'Step 2\'s skipping: `get_neighbors(current)` never returns a blocked one, and '
             '`if neighbor not in distance` skips the numbered ones',
         ],
         'size': 26},

        {'kind': 'figure', 'title': 'Code on the left, pencil on the right',
         'figure': '/img/lesson-m5-05/code-pencil-downhill.svg',
         'caption': 'Nothing in the code is new: each line is a step you already did with a pencil.'},

        {'kind': 'check',
         'question': 'In `bfs_distances()`, what does `if neighbor not in distance:` mean in pencil '
                     'terms?',
         'options': ['"Only if this intersection has no number yet"',
                     '"Only if this intersection is not blocked"',
                     '"Only if this intersection is the destination"',
                     '"Only if the current intersection has been crossed out"'],
         'answer': 0,
         'explanation': 'An intersection gets an entry in distance the first time the wave reaches '
                        'it, so not-in-distance means not-yet-numbered. Blocked intersections never '
                        'come up at all: `get_neighbors()` never returns them.'},

        # --- Stage 1: the numbers ---
        step('Step 1 · The numbers',
             ['Write `bfs_distances()`',
              'Then `test_distances()` (next slide): it sets the blocked list it needs',
              'Set the run line to it'],
             'the grid it prints. You numbered it in Lesson 5-1.',
             notes='The numbers come first on purpose: test_distances() prints a grid students have '
                   'already drawn by hand, so a wrong number is found before there is a walk to '
                   'blame. Students who type the whole thing and then debug lose the mapping to the '
                   'paper method, which is the point.'),
        {'kind': 'code', 'title': 'Step 1 · A test sets its own blocked list', 'tag': 'Activity',
         'code': 'def test_distances():\n'
                 '    global BLOCKED\n'
                 '    BLOCKED = [(1, 0), (1, 1)]\n'
                 '    print_grid(ROWS, COLS, BLOCKED, bfs_distances((3, 0)))',
         'code_size': 22,
         'callout': '`BLOCKED = ...` points the name at a new list, so it needs `global BLOCKED`, '
                    'like `global THRESHOLD` in Lesson 2-7. Then set the top line back to '
                    '`BLOCKED = []`.',
         'tone': 'teal',
         'notes': 'Without global, the test makes a local BLOCKED that get_neighbors() never sees, '
                  'and the grid prints with no wall. From here on, each test sets its own '
                  'BLOCKED, so it means the same whatever ran before it.'},
        check('Step 1 · Check your grid',
              ' 3 |   6  5  4  3\n'
              ' 2 |   5  4  3  2\n'
              ' 1 |   6  X  2  1\n'
              ' 0 |   7  X  1  0\n'
              '    -------------\n'
              '       0  1  2  3',
              'A wrong number? The bug is in `bfs_distances()`: there\'s no walk yet to blame',
              size=24),

        # --- Watch the to-visit list ---
        {'kind': 'code', 'title': 'Step 2 · Watch the to-visit list', 'tag': 'Activity',
         'lead': 'Last line **inside** the `while` loop (after the `for`). `test_worksheet()` '
                 'sets `BLOCKED` to `[(2, 1), (2, 2)]`, calls `bfs_distances((3, 1))`.',
         'lead_h': 1.3,
         'code': '        print(current, to_visit)',
         'code_size': 24,
         'callout': '**Predict:** the first three lines, from your worksheet',
         'tone': 'orange',
         'notes': 'This is the Lesson 5-1 worksheet grid. Have the worksheets out.'},
        check('Step 2 · Check your output',
              '(3, 1) [(3, 0), (3, 2)]\n'
              '(3, 0) [(3, 2), (2, 0)]\n'
              '(3, 2) [(2, 0), (3, 3)]\n'
              '(2, 0) [(3, 3), (1, 0)]\n'
              '(3, 3) [(1, 0), (2, 3)]\n'
              '(1, 0) [(2, 3), (0, 0), (1, 1)]\n'
              '(2, 3) [(0, 0), (1, 1), (1, 3)]\n'
              '(0, 0) [(1, 1), (1, 3), (0, 1)]\n'
              '(1, 1) [(1, 3), (0, 1), (1, 2)]\n'
              '(1, 3) [(0, 1), (1, 2), (0, 3)]\n'
              '(0, 1) [(1, 2), (0, 3), (0, 2)]\n'
              '(1, 2) [(0, 3), (0, 2)]\n'
              '(0, 3) [(0, 2)]\n'
              '(0, 2) []',
              'One pass through the steps per line. Keep the print for Step 3',
              size=14),

        # --- Your own grid ---
        {'kind': 'bullets', 'title': 'Step 3 · Your own grid', 'tag': 'Activity',
         'bullets': [
             'Your worksheet has its own S, D and X\'s: do it on paper first, program out of sight',
             'Change `test_worksheet()`: set `BLOCKED` to your X\'s, number from your D',
             'Add `print_grid(ROWS, COLS, BLOCKED, bfs_distances(...))` with your D',
             'Each printed line = one crossed-out box, in order; the grid = your numbers',
         ],
         'size': 22,
         'callout': 'Different? Find the first line that differs: paper or code did that step wrong',
         'tone': 'orange',
         'notes': 'Hand out the worksheets you marked before class: S and D filled in, two to '
                  'four X\'s, different on each, never on S or D, one or two with D walled in '
                  '(no path). There is no key: the student\'s program is the check. If the paper '
                  'is right and the program is not, check the neighbor order first (left, right, '
                  'down, up): the numbers do not depend on it, the to-visit list does. About 15 '
                  'minutes. Then they delete the print inside the loop and keep test_worksheet() '
                  'for the walk.'},

        # --- Stage 2: the walk downhill ---
        {'kind': 'bullets', 'title': 'Step 4 · The walk downhill', 'tag': 'Activity',
         'bullets': [
             'Write `compute_bfs_path()`',
             'Start has no number? The wave never reached it: **no path**',
             ['One check covers a blocked start, a blocked destination and a wall between'],
             'Add an intersection to the path only **after** stepping onto it',
         ],
         'size': 24,
         'callout': 'So the start never goes in, and already there is `[]` for free',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Step 4 · A loop inside a loop', 'tag': 'Activity',
         'bullets': [
             'The outer `while`: keep walking until you\'re on the destination',
             'The inner `for`: look through the neighbors for one with a number **one less**',
             'Found it? Step onto it, and `break` to stop looking',
             'Check it has a number first: `neighbor in distance and ...`',
         ],
         'size': 24,
         'notes': 'The for with a break inside the while is the one genuinely new shape. Walk '
                  'through it once on the board with the numbers from the Lesson 5-1 worksheet.'},

        {'kind': 'bullets', 'title': 'Step 4 · Check it on your sheet', 'tag': 'Activity',
         'bullets': [
             'In `test_worksheet()`, print `compute_bfs_path()` from your S to your D',
             'Same number of steps as the path you drew',
             ['The path can differ where you had two neighbors with the same number'],
             'Then delete `test_worksheet()`',
         ],
         'size': 24},

        {'kind': 'check',
         'question': 'A classmate\'s walk adds current to the path BEFORE stepping. Their test, '
                     '(0,0) to (0,3), prints Steps: 3, but the path is [(0, 0), (0, 1), (0, 2)]. '
                     'What\'s wrong?',
         'options': ['The start is in the path and the destination is missing',
                     'Nothing: 3 steps is right',
                     'The path goes the wrong way',
                     'A blocked intersection got into the path'],
         'answer': 0,
         'explanation': 'Adding before stepping writes down where you were, not where you went. The '
                        'step count is right, which is why a test should check the list, not just '
                        'its length.',
         'notes': 'This is the exit ticket.'},

        # --- The five paper tests ---
        step('Run the five paper tests',
             ['`test_bfs_open()`: set `BLOCKED` to `[]`, then plan',
              ['(0,0) to (3,3), (0,0) to (0,3), (2,2) to (2,2)'],
              '`test_bfs_walls()`: set `BLOCKED` to (1,0) and (1,1), plan (0,0) to (3,0)',
              ['then set it to the whole column at x = 1 and plan again'],
              'Print each path, its `len()`, and the step count you expect'],
             'the step count of each. They\'re all grids you traced by hand.',
             size=22,
             notes='Each test sets BLOCKED first (with global BLOCKED), so it means the same '
                   'whatever ran before it. '
                   'Print the blocked list before each wall test.'),
        check('Tests 1 to 3 · Check your output',
              '=== Test 1: no obstacles, (0,0) to (3,3) ===\n'
              'Path: [(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]\n'
              'Steps: 6 (expect 6)\n'
              '\n'
              '=== Test 2: straight line, (0,0) to (0,3) ===\n'
              'Path: [(0, 1), (0, 2), (0, 3)]\n'
              'Steps: 3 (expect 3)\n'
              '\n'
              '=== Test 3: already there, (2,2) to (2,2) ===\n'
              'Path: []\n'
              'Steps: 0 (expect 0)',
              'Step counts must match. The exact path may differ from yours and still be right',
              size=16),
        check('Tests 4 and 5 · Check your output',
              '=== Test 4: wall across the grid, (0,0) to (3,0) ===\n'
              'Blocked: [(1, 0), (1, 1)]\n'
              'Path: [(0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0)]\n'
              'Steps: 7 (expect 7 -- around the wall)\n'
              '\n'
              '=== Test 5: destination walled off ===\n'
              'Blocked: [(1, 0), (1, 1), (1, 2), (1, 3)]\n'
              'Path: []\n'
              'Steps: 0 (expect 0 -- no way through)',
              'Tests 3 and 5 both return `[]`: already there, and the start never got a number',
              notes='Next lesson\'s harness tells the two empty paths apart. The finished functions '
                    'are behind the "Check your two functions" reveal on the lesson page.',
              size=16),

        # --- Break it on purpose ---
        step('Break it 1 · `pop(0)` becomes `pop()`',
             ['Once all five pass, change `pop(0)` to `pop()` in `bfs_distances()`',
              'Run Test 4'],
             'more steps, fewer, or the same?',
             notes='The break-it activity is not optional: seeing pop() give a longer path is what '
                   'makes "oldest first" stick.'),
        {'kind': 'figure', 'title': 'Break it 1 · Check: 9 steps, not 7', 'tag': 'Activity',
         'figure': '/img/lesson-m5-05/bfs-vs-dfs-downhill-xy.svg',
         'caption': '`pop()` takes the newest, so the numbers stop being shortest distances. The '
                    'walk is only as good as its numbers.',
         'notes': 'Have them run test_distances() too and compare the grid with theirs. On Test 1\'s '
                  'open grid, pop() happens to give 6 steps too: a test can pass by luck, which is '
                  'why you keep more than one case. Taking the newest makes the list a stack (last '
                  'in, first out), and a search done that way dives deep before it goes wide: '
                  'depth-first. Put pop(0) back before the next break.'},

        {'kind': 'check',
         'question': 'You change `pop(0)` to `pop()` and Test 4 prints Steps: 9 instead of 7. What '
                     'changed?',
         'options': ['Newest-first writes numbers that are not shortest distances, and the walk '
                     'follows them on a longer route',
                     'The graph lost some neighbors',
                     'The walk downhill went the wrong way',
                     'Nothing: 9 is also a shortest path'],
         'answer': 0,
         'explanation': 'Oldest first (a queue) moves the wave out one step at a time, so each number '
                        'is the fewest steps. Newest first (a stack) numbers along whatever route it '
                        'dives down.'},

        step('Break it 2 · Delete one line',
             ['Delete `if neighbor not in distance:`',
              'Keep the two lines under it, one indent level out',
              'Run Test 1'],
             'what happens?'),
        {'kind': 'bullets', 'title': 'Break it 2 · Check: it never finishes', 'tag': 'Activity',
         'bullets': [
             'Every neighbor goes back on the list **every time**',
             'The list never empties: the program hangs, or stops with a `MemoryError`',
             'Still running? Press **Ctrl-C** or Stop',
         ],
         'size': 28,
         'callout': 'That one line is the numbered-once rule',
         'tone': 'green',
         'notes': 'Seeing the program hang (or run out of memory) is what makes "numbered once" stick. Put the line back. '
                  'Keep 999999 and "closest first" out of the room; a student who asks about roads '
                  'that take longer gets "Module 6."'},

        # --- Activity · Stop the wave at the start ---
        {'kind': 'bullets', 'title': 'Could the wave stop early?', 'tag': 'Discuss',
         'bullets': [
             'Lesson 5-1 asked: could the wave stop as soon as S has a number?',
             'Which numbers does the walk downhill from S use?',
             'When have they all been written?',
         ],
         'size': 28,
         'notes': 'Let the class answer from their Lesson 5-1 grids before the next slide. The '
                  'walk only steps to a number one less, so it never needs a number bigger than '
                  'S\'s.'},
        {'kind': 'bullets', 'title': 'Yes: stop when S comes off the list', 'tag': 'Discuss',
         'bullets': [
             'The walk from S only uses numbers **smaller** than S\'s',
             'The wave writes all of those **before** S comes off the front of the list',
         ],
         'size': 28,
         'callout': 'So that is where the program stops',
         'tone': 'green',
         'notes': 'Why stop when the start comes off the list: stopping when S gets its number '
                  'would work too, for BFS. Stopping when it comes off the list is one if, right '
                  'after the pop(0), and it is the version Module 6 keeps: there a cheaper route '
                  'can still lower a number after it is written, but never after it comes off '
                  'the list.'},
        {'kind': 'bullets', 'title': 'Stop the wave · Steps 1 and 2', 'tag': 'Activity',
         'bullets': [
             'Give `bfs_distances()` a `start` parameter: `def bfs_distances(start, destination):`',
             'In `compute_bfs_path()`, call `bfs_distances(start, destination)`',
             'Right after `current = to_visit.pop(0)`, add the `if` on the right',
             '`break` ends the `while`, as it ended the `for` in the walk',
         ],
         'size': 22,
         'split': 0.55,
         'code': '        if current == start:\n'
                 '            break',
         'code_size': 20},
        step('Stop the wave · Step 3',
             ['In `test_distances()`, change the call to `bfs_distances((0, 0), (3, 0))`',
              'Add a second `print_grid()` line with `bfs_distances((3, 2), (3, 0))`'],
             'both grids.'),
        check('Stop the wave · Check your second grid',
              ' 3 |   .  .  .  .\n'
              ' 2 |   .  .  3  2\n'
              ' 1 |   .  X  2  1\n'
              ' 0 |   .  X  1  0\n'
              '    -------------\n'
              '       0  1  2  3',
              '(3,2) came off the list with a 3 still waiting behind it: the walk has all it needs',
              notes='Everything the walk from (3,2) needs is there: 2, 1 and 0 were all written '
                    'before (3,2) came off the front.',
              size=24),
        {'kind': 'bullets', 'title': 'Stop the wave · Last checks', 'tag': 'Activity',
         'bullets': [
             'The first grid is the same as before: (0,0) is the farthest, so it comes off the '
             'list **last**',
             'Run the five paper tests again',
         ],
         'size': 28,
         'callout': 'The **same five paths**',
         'tone': 'green'},

        # --- Optional extension ---
        {'kind': 'bullets', 'title': 'Optional: the BFS class',
         'tag': 'Optional extension',
         'bullets': [
             '`BFS` has setup to hold: grid size and blocked list',
             '`Manhattan` got a class in Lesson 4-3 **only** to have the same shape, so one main '
             'program and one test harness work with either: that is **the swap**',
             'Neither remembers the robot\'s position (Rule 1)',
             '**From here on, use your class**',
         ],
         'size': 24,
         'callout': '`compute_bfs_path(...)` becomes `planner.compute_path(...)`',
         'tone': 'teal',
         'notes': 'Optional extension. In code: planner = BFS(), then planner.blocked = [(1, 1)], '
                  'then path = planner.compute_path((0, 0), (3, 3)). The same four changes as every '
                  'extension so far: functions, get_neighbors() too, move inside class BFS and gain '
                  'self; shared variables move into __init__ as self.rows, self.cols, self.blocked; '
                  'inside methods they gain self.; outside, calls go through the object.'},

        {'kind': 'code', 'title': 'Optional: the class-track skeleton (1 of 2)',
         'tag': 'Optional extension',
         'code': 'class BFS:\n'
                 '    def __init__(self, rows=4, cols=4):\n'
                 '        self.rows = rows\n'
                 '        self.cols = cols\n'
                 '        self.blocked = []\n'
                 '\n'
                 '    def get_neighbors(self, position):\n'
                 '        # your function, with self.cols, self.rows and\n'
                 '        # self.blocked for COLS, ROWS and BLOCKED\n'
                 '        pass',
         'code_size': 18,
         'notes': 'Paste it in place of the BFS PLANNER banner, bfs_distances() and '
                  'compute_bfs_path(), and delete get_neighbors() and BLOCKED from GRID GRAPH: '
                  'they live in the object now. ROWS, COLS, print_grid() and your tests stay.'},

        {'kind': 'code', 'title': 'Optional: the class-track skeleton (2 of 2)',
         'tag': 'Optional extension',
         'code': '    def bfs_distances(self, start, destination):\n'
                 '        # your function, with self.blocked for BLOCKED and\n'
                 '        # self.get_neighbors(current)\n'
                 '        pass\n'
                 '\n'
                 '    def compute_path(self, start, destination):\n'
                 '        # your compute_bfs_path(), with\n'
                 '        # self.bfs_distances(start, destination) and\n'
                 '        # self.get_neighbors(current)\n'
                 '        pass\n'
                 '\n'
                 'planner = BFS()',
         'code_size': 16,
         'notes': 'The finished methods are in a reveal on the lesson page.'},

        {'kind': 'code', 'title': 'Optional: Manhattan gets a blocked list',
         'tag': 'Optional extension',
         'lead': 'In the `Manhattan` class from Lesson 4-3:',
         'lead_h': 0.7,
         'code': '    def __init__(self):\n'
                 '        # Manhattan cannot route around obstacles. This list\n'
                 '        # exists so every planner can be tested the same way.\n'
                 '        # compute_path() deliberately never reads it.\n'
                 '        self.blocked = []',
         'code_size': 18,
         'callout': 'Tests: `BLOCKED` becomes `planner.blocked`, set or read. '
                    '`planner.blocked = [(1, 0), (1, 1)]` needs **no** `global`',
         'tone': 'teal',
         'notes': 'Second edit: delete the planner = Manhattan() line, one object called planner, '
                  'and in Lesson 4-3\'s run_test() change planner.compute_path(...) to '
                  'Manhattan().compute_path(...). Tests change the usual way: planner.get_neighbors(, '
                  'planner.compute_path(, planner.bfs_distances(. Setting planner.blocked changes the '
                  'object\'s attribute, not a name in the file, so no global. Run all three tests '
                  'again: same five paths, same grid. Then test_two_planners(): a Manhattan() and a '
                  'BFS(), each with blocked set to [(1, 0), (1, 1)]; BFS goes around, Manhattan '
                  'drives straight through.'},

        {'kind': 'check',
         'question': 'Why is Manhattan given a blocked list that it never reads?',
         'options': ['So every planner has the same shape and the harness never has to know which '
                     'one it holds',
                     'Because Manhattan can route around obstacles if told about them',
                     'Python requires every class to have the same attributes',
                     'It is a bug'],
         'answer': 0,
         'explanation': 'The swap only works if every planner can be set up the same way. Manhattan '
                        'ignores its blocked list, and the harness shows the consequence: it drives '
                        'through the wall.'},

        {'kind': 'wrapup',
         'questions': [
             'Which line is "take the oldest one"? What would `pop()` do?',
             'Which line is "numbered once"?',
             'Why add an intersection only after stepping onto it?',
             'Two cases return `[]`. What are they?',
             'When can the wave stop?',
         ],
         'next': 'test it properly, and swap in Manhattan',
         'notes': 'Answers: to_visit.pop(0); pop() is newest first, not shortest. if neighbor not in '
                  'distance. So the start is never in the path: Rule 2. Already there, and the start '
                  'never got a number. When the start comes off the front of the list: every number the '
                  'walk needs is written by then. Formative: the line-to-pencil mapping, the grid and five '
                  'tests passing in order, the two breakages explained, not just observed. Next '
                  'lesson: on an open grid there are many shortest paths, so the harness checks what '
                  'must be true of any correct answer, then runs against Manhattan, which fails the '
                  'wall tests on screen.'},
    ],
}
