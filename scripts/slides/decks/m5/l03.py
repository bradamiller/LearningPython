"""Module 5, Lesson 5-3 · Implementing compute_bfs_path().

Same order as the lesson page: the list as a queue, bfs_distances() and its
tests, the walk downhill and its five tests, front against end, and stopping
the wave at the start. Pictures: scripts/figures/stills/m5b.js.
"""

FIG = './decks/m5/fig/'

DECK = {
    'module': 5, 'lesson': 3,
    'doc': 'module-05-pathfinding/lesson-03-compute-bfs-path',
    'title': 'Implementing compute_bfs_path()',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Use a list as a queue: add to the end, and take from the front',
             'Turn each step of a method you can do by hand into a line of Python',
             'Change a setting at the top of the file from inside a function',
             'Plan a shortest path around blocked intersections',
         ],
         'notes': '70 to 85 minutes, about two periods. Steps 1 to 3 are the first. The robot stays '
                  'on the desk. Students need their wave worksheet from Lesson 5-1 and worksheet 2 '
                  'from Lesson 5-2. Print the "your own grid" worksheet and mark it before class (see '
                  'the notes at Step 3).'},

        {'kind': 'bullets', 'title': 'Today: the worksheet becomes Python',
         'bullets': [
             '`bfs_distances()` **writes the numbers**',
             '`compute_bfs_path()` **walks downhill**',
         ],
         'size': 32,
         'callout': 'You test each one before you go on',
         'tone': 'teal'},

        # --- The to-visit list in Python ---
        {'kind': 'code', 'title': 'The to-visit list in Python', 'tag': 'Try it',
         'lead': '`append()` adds to the end of a list. `pop()` takes something **out** of a list and '
                 'hands it to you. Line 2 has two versions:',
         'lead_h': 1.1,
         'code': '''
to_visit = [(3, 3), (2, 3), (3, 2)]
current = to_visit.pop(0)              # or: to_visit.pop()
to_visit.append((1, 3))
print(current)
print(to_visit)
''',
         'code_size': 24,
         'callout': '**Predict** what both versions print',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose pop(0) or pop() for line 2, '
                  'then press Run and watch the list. Have students write down both predictions '
                  'first.'},

        {'kind': 'table', 'title': 'Check your prediction', 'tag': 'Try it',
         'headers': ['Line 2', '`current`', '`to_visit`'],
         'widths': [3, 2.5, 5], 'row_h': 0.85, 'size': 26,
         'rows': [
             ['`pop(0)`', '`(3, 3)`', '`[(2, 3), (3, 2), (1, 3)]`'],
             ['`pop()`', '`(3, 2)`', '`[(3, 3), (2, 3), (1, 3)]`'],
         ],
         'callout': 'Which one does your worksheet need?',
         'tone': 'orange',
         'notes': 'Let the class answer before the next slide.'},

        {'kind': 'bullets', 'title': 'The worksheet needs pop(0)', 'tag': 'Try it',
         'bullets': [
             '`pop(0)` takes the **first** one. That\'s the one you cross out on paper.',
             'With nothing in the parentheses, `pop()` takes the **last** one',
         ],
         'size': 32},

        # --- Activity · Write the numbers ---
        {'kind': 'table', 'title': 'Add the BFS PLANNER section', 'tag': 'Activity',
         'lead': 'Paste it from the lesson page, after GRID GRAPH and above `RUN`.',
         'headers': ['Function', 'What it does', 'Who writes it'],
         'widths': [3.4, 5, 2.4], 'row_h': 0.8, 'size': 24,
         'rows': [
             ['`bfs_distances()`', 'writes the numbers', 'you, first'],
             ['`compute_bfs_path()`', 'walks downhill', 'you, second'],
             ['`print_grid()`', 'draws the grid in the shell', 'finished'],
         ]},

        {'kind': 'code', 'title': 'The outline of bfs_distances()', 'tag': 'Activity',
         'code': '''
def bfs_distances(destination):
    # Program only, not a step of the algorithm: return {}
    # if destination is blocked.
    #
    # The worksheet's steps (Lesson 5-1):
    # Get ready:
    #   Write 0 on the destination.
    #   Write the destination in the to-visit list.
    # Repeat until every filled box is crossed out
    # (the to-visit list is empty):
    #   1. Cross out the first box: take it off the
    #      front. It is the current intersection.
    #   2. For each neighbor of current, skipping
    #      blocked or numbered ones:
    #      a. Number it: one more than current's.
    #      b. Add it to the end of the to-visit list.
    # Return the numbers.
''',
         'code_size': 16,
         'notes': 'The skeleton on the lesson page also has a docstring and a pass line. The comments are the worksheet\'s steps. When a student is stuck, point at the '
                  'worksheet step, and not at the answer.'},

        {'kind': 'bullets', 'title': 'One new word in print_grid(): elif', 'tag': 'Activity',
         'bullets': [
             '`elif` is short for "else if"',
             'Python goes down the list and does only the **first** one that\'s true',
             'So each intersection prints an `X`, a number or a dot, and never two of them',
         ],
         'size': 26, 'split': 0.5,
         'code': '''
if (x, y) in blocked:
    cell = "X"
elif (x, y) in numbers:
    cell = numbers[(x, y)]
else:
    cell = "."
''',
         'code_size': 20,
         'notes': 'Students only have to use print_grid(). If someone asks: "{:>3}".format(cell) '
                  'prints a value three spaces wide, so the columns line up.'},

        {'kind': 'bullets', 'title': 'Step 1 · Write bfs_distances()', 'tag': 'Activity',
         'bullets': [
             'Write the Python under each comment. Most need **one line**.',
             'Keep the numbers in a dictionary called `distance`',
             'Keep the to-visit list in a list called `to_visit`. It isn\'t empty while '
             '`len(to_visit) > 0`.',
             '`get_neighbors(current)` already leaves out the blocked ones',
         ],
         'size': 28,
         'callout': 'The only question left for each neighbor: does it have a number yet?',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Step 1 · A test has to set the wall', 'tag': 'Activity',
         'lead': 'A test should set the list it needs. But there\'s a catch. The two versions differ '
                 'only on line 4:',
         'code': '''
# line 4: nothing             # line 4: global BLOCKED
BLOCKED = []                  BLOCKED = []

def build_wall():             def build_wall():
                                  global BLOCKED
    BLOCKED = [(1, 0), (1, 1)]    BLOCKED = [(1, 0), (1, 1)]

build_wall()                  build_wall()
print(BLOCKED)                print(BLOCKED)
''',
         'code_size': 17.5,
         'callout': '**Predict** what each version prints',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose "nothing" or "global BLOCKED" for '
                  'line 4, then press Run. Why a test sets its own list: then it means the same no '
                  'matter what ran before it.'},

        {'kind': 'table', 'title': 'Step 1 · Check your prediction', 'tag': 'Activity',
         'headers': ['Line 4', 'It prints'],
         'widths': [4, 6], 'row_h': 0.85, 'size': 26,
         'rows': [
             ['nothing', '`[]`'],
             ['`global BLOCKED`', '`[(1, 0), (1, 1)]`'],
         ],
         'callout': 'So what does `global` do?',
         'tone': 'orange',
         'notes': 'Ask before the next slide.'},

        {'kind': 'figure', 'title': 'Step 1 · What does global do?', 'tag': 'Activity',
         'figure': FIG + 's5-3-global-or-not.svg',
         'caption': 'Without it, the function makes a **new** `BLOCKED`, and it\'s gone when the '
                    'function ends. `global BLOCKED` says "I mean the one at the top of the file."',
         'notes': 'The picture shows the variables while build_wall() is running. A name that you '
                  'store to inside a function belongs to that function. You only need global to '
                  'store to the name. get_neighbors() just reads BLOCKED, so it doesn\'t need it.'},

        {'kind': 'code', 'title': 'Step 1 · Test the numbers', 'tag': 'Activity',
         'lead': 'Put the line at the top of GRID GRAPH back to `BLOCKED = []`. Add this test, and set '
                 'the run line to it:',
         'code': '''
def test_distances():
    global BLOCKED
    BLOCKED = [(1, 0), (1, 1)]
    print_grid(ROWS, COLS, BLOCKED, bfs_distances((3, 0)))
''',
         'code_size': 22,
         'callout': 'It\'s the wall grid from Lesson 5-1. **Predict** the numbers.',
         'tone': 'orange',
         'notes': 'Stop at this test. The numbers come first because this prints a grid students '
                  'have already done by hand. A wrong number is found before there\'s a walk to '
                  'blame.'},

        {'kind': 'code', 'title': 'Step 1 · Check your grid', 'tag': 'Activity',
         'code': '''
 3 |   6  5  4  3
 2 |   5  4  3  2
 1 |   6  X  2  1
 0 |   7  X  1  0
    -------------
       0  1  2  3
''',
         'code_size': 28,
         'callout': '**Success:** the numbers match the ones you wrote in Lesson 5-1',
         'tone': 'green'},

        {'kind': 'table', 'title': 'Step 1 · If it goes wrong', 'tag': 'Activity',
         'headers': ['What you see', 'Where to look'],
         'widths': [3.6, 7], 'row_h': 1.1, 'size': 24,
         'rows': [
             ['Only D has a number', 'The loop stopped too soon, or the neighbors never went on the '
                                     'list'],
             ['It never finishes', 'Press Stop. Nothing checks whether an intersection already has a '
                                   'number, so it goes on the list again and again.'],
             ['Numbers go through the wall', 'Run `test_blocked_neighbors()` from Lesson 5-2'],
         ]},

        # --- Step 2 ---
        {'kind': 'code', 'title': 'Step 2 · Watch your list', 'tag': 'Activity',
         'lead': 'Add this as the **last line** inside the `while` loop, after the `for` loop:',
         'lead_h': 0.8,
         'code': '''
        print(current, to_visit)
''',
         'code_size': 24,
         'callout': 'Then write `test_worksheet()`: set `BLOCKED` to `[(2, 1), (2, 2)]`, and call '
                    '`bfs_distances((3, 1))`',
         'tone': 'teal',
         'notes': 'It\'s the grid from the wave worksheet. Get the worksheets out. Students compare '
                  'it line by line.'},

        {'kind': 'bullets', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'bullets': [
             'Each line has the **current intersection** first',
             'Then the boxes that aren\'t crossed out yet',
             'Compare it with your worksheet, line by line',
         ],
         'size': 26, 'split': 0.4,
         'code': '''
(3, 1) [(3, 0), (3, 2)]
(3, 0) [(3, 2), (2, 0)]
(3, 2) [(2, 0), (3, 3)]
(2, 0) [(3, 3), (1, 0)]
(3, 3) [(1, 0), (2, 3)]
(1, 0) [(2, 3), (0, 0), (1, 1)]
(2, 3) [(0, 0), (1, 1), (1, 3)]
(0, 0) [(1, 1), (1, 3), (0, 1)]
(1, 1) [(1, 3), (0, 1), (1, 2)]
(1, 3) [(0, 1), (1, 2), (0, 3)]
(0, 1) [(1, 2), (0, 3), (0, 2)]
(1, 2) [(0, 3), (0, 2)]
(0, 3) [(0, 2)]
(0, 2) []
''',
         'code_size': 18},

        # --- Step 3 ---
        {'kind': 'steps', 'title': 'Step 3 · Your own grid', 'tag': 'Activity',
         'steps': [
             'Your worksheet has a grid that nobody else has. Do it **on paper first**.',
             'Change `test_worksheet()` to your grid',
             'Add `print_grid(ROWS, COLS, BLOCKED, bfs_distances((3, 1)))`, with your D in place of '
             '`(3, 1)`',
             'Paper and program disagree? Find the **first** line that\'s different.',
         ],
         'size': 24,
         'callout': 'When they agree, take the `print()` out of the `while` loop',
         'tone': 'green',
         'notes': 'Allow 15 minutes. Before class, print one worksheet for each student from the '
                  'lesson page. Fill in S and D, and put a big X on two to four intersections, '
                  'different on every sheet. Never block S or D. On one or two sheets, close D in '
                  'completely, so the answer is "no path." There\'s no answer key, because the '
                  'student\'s program is the check. If the paper is right and the program isn\'t, '
                  'look at the order of the neighbors first. The numbers don\'t depend on it, but the '
                  'list does.'},

        {'kind': 'check',
         'question': 'A student leaves out the check for whether a neighbor already has a number. What '
                     'happens?',
         'options': ['Nothing. It only saves time',
                     'Every neighbor goes back on the list each time, so the list never gets empty',
                     'Blocked intersections get numbers',
                     'The numbers come out one too small'],
         'answer': 1,
         'explanation': 'Two neighbors keep putting each other back on the list. The program runs until '
                        'you stop it, or until the robot runs out of memory.'},

        # --- Activity · Walk downhill ---
        {'kind': 'bullets', 'title': 'Step 4 · The planner\'s promises', 'tag': 'Activity',
         'lead': 'The same three as the Manhattan planner:', 'lead_h': 0.8,
         'bullets': [
             'The start **isn\'t** in the path',
             'The path **ends at the destination**',
             'It\'s **empty** if the robot is already there',
         ],
         'size': 30,
         'callout': 'It never remembers where the robot is. It\'s told, every time.',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Step 4 · The outline of compute_bfs_path()', 'tag': 'Activity',
         'code': '''
def compute_bfs_path(start, destination):
    """Shortest path from start to destination around
    BLOCKED, as the list of intersections to drive to."""
    # Walk downhill from the start (worksheet 2, Part A):
    #  1. Number the grid: call bfs_distances(destination).
    #  2. If the start has no number, there is no path.
    #  3. Start with an empty path, standing on the start.
    #  4. Until you are standing on the destination:
    #  5.     Find the open neighbor whose number is one less
    #  6.     and step onto it.
    #  7.     Add where you are standing to the path.
    #  8. That path is the answer.
    pass
''',
         'code_size': 19,
         'notes': 'The comments are Part A of worksheet 2, from Lesson 5-2.'},

        {'kind': 'bullets', 'title': 'Step 4 · A loop inside a loop', 'tag': 'Activity',
         'bullets': [
             'The outer `while` goes on until you\'re standing on the destination',
             'The inner `for` looks through the neighbors for one that\'s **one less**',
             'When it finds one, it steps there, and `break` stops the `for` loop',
         ],
         'size': 28,
         'callout': 'A neighbor might not have a number. Ask `neighbor in distance and` before you '
                    'compare.',
         'tone': 'orange',
         'notes': 'A for loop with a break, inside a while loop, is the new shape. Do one walk on the '
                  'board with the numbers from the worksheet.'},

        {'kind': 'bullets', 'title': 'Step 4 · Try it on your own grid', 'tag': 'Activity',
         'bullets': [
             'Add a line to `test_worksheet()` that prints the path from your S to your D',
             'Is it as long as the one you drew?',
         ],
         'size': 30,
         'callout': 'It may go another way where two neighbors had the same number',
         'tone': 'teal'},

        # --- Step 5 ---
        {'kind': 'table', 'title': 'Step 5 · Five tests: how many steps?', 'tag': 'Activity',
         'headers': ['Test', 'Blocked', 'From, to', 'Steps'],
         'widths': [1, 4, 4, 1.6], 'row_h': 0.62, 'size': 22,
         'rows': [
             ['1', 'nothing', '(0, 0) to (3, 3)', ''],
             ['2', 'nothing', '(0, 0) to (0, 3)', ''],
             ['3', 'nothing', '(2, 2) to (2, 2)', ''],
             ['4', '(1, 0), (1, 1)', '(0, 0) to (3, 0)', ''],
             ['5', 'the whole column x = 1', '(0, 0) to (3, 0)', ''],
         ],
         'callout': 'You know the right number for all five. Fill it in first.',
         'tone': 'orange',
         'notes': 'The answers come two and three slides on: 6, 3, 0, 7, 0.'},

        {'kind': 'steps', 'title': 'Step 5 · Write the tests', 'tag': 'Activity',
         'steps': [
             '`test_bfs_open()` for the first three, `test_bfs_walls()` for the last two',
             'Each one sets `BLOCKED` first',
             'For every trip, print the path and `len(path)`',
         ],
         'size': 26,
         'callout': '**Success:** all five have the number of steps you wrote. Then delete '
                    '`test_worksheet()`.',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 5 · Check tests 1 to 3', 'tag': 'Activity',
         'code': '''
=== Test 1: no obstacles, (0,0) to (3,3) ===
Path: [(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]
Steps: 6 (expect 6)

=== Test 2: straight line, (0,0) to (0,3) ===
Path: [(0, 1), (0, 2), (0, 3)]
Steps: 3 (expect 3)

=== Test 3: already there, (2,2) to (2,2) ===
Path: []
Steps: 0 (expect 0)
''',
         'code_size': 18,
         'callout': 'Your paths may be different and still be right. The number of steps has to match.',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 5 · Check tests 4 and 5', 'tag': 'Activity',
         'code': '''
=== Test 4: wall across the grid, (0,0) to (3,0) ===
Blocked: [(1, 0), (1, 1)]
Path: [(0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0)]
Steps: 7 (expect 7 -- around the wall)

=== Test 5: destination walled off ===
Blocked: [(1, 0), (1, 1), (1, 2), (1, 3)]
Path: []
Steps: 0 (expect 0 -- no way through)
''',
         'code_size': 20,
         'callout': 'All five pass? Look at the next two slides. If your code is different, keep yours.',
         'tone': 'green',
         'notes': 'Tests 3 and 5 both give an empty path. Why each one does is a wrap-up question.'},

        {'kind': 'code', 'title': 'Check your bfs_distances()', 'tag': 'Activity',
         'code': '''
def bfs_distances(destination):
    """Steps from every reachable intersection to
    destination, as a dictionary: the wave of numbers."""
    if destination in BLOCKED:
        return {}
    distance = {destination: 0}
    to_visit = [destination]
    while len(to_visit) > 0:
        current = to_visit.pop(0)
        for neighbor in get_neighbors(current):
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                to_visit.append(neighbor)
    return distance
''',
         'code_size': 18,
         'notes': 'Show this only after students pass all five tests.'},

        {'kind': 'code', 'title': 'Check your compute_bfs_path()', 'tag': 'Activity',
         'code': '''
def compute_bfs_path(start, destination):
    """Shortest path from start to destination around
    BLOCKED, as the list of intersections to drive to."""
    distance = bfs_distances(destination)
    if start not in distance:
        return []
    path = []
    current = start
    while current != destination:
        for neighbor in get_neighbors(current):
            if neighbor in distance and distance[neighbor] == distance[current] - 1:
                current = neighbor
                break
        path.append(current)
    return path
''',
         'code_size': 18},

        {'kind': 'check',
         'question': 'A classmate adds `current` to the path BEFORE stepping. From (0, 0) to (0, 3) they '
                     'get 3 steps, but the path is `[(0, 0), (0, 1), (0, 2)]`. What\'s wrong?',
         'options': ['The start is in the path, and the destination is missing',
                     'Nothing. 3 steps is right',
                     'The path goes the wrong way',
                     'A blocked intersection got into the path'],
         'answer': 0,
         'explanation': 'It writes down where the robot was, not where it went. The length is right, so a '
                        'test that only checks the length would miss it.',
         'notes': 'Answer: A. This is also the exit ticket.'},

        # --- Why the front of the list matters ---
        {'kind': 'bullets', 'title': 'Why the front of the list matters', 'tag': 'Try it',
         'bullets': [
             'Number this grid twice:',
             ['take from the **front** of the list',
              'take from the **end** of the list'],
             'Which numbers will be different?',
             'What will that do to the path?',
         ],
         'figure': FIG + 's5-3-wall-start.svg', 'split': 0.5, 'size': 30,
         'notes': 'On the lesson page this is an animation: choose "Take from: the front" or "the '
                  'end", then press One step or Run. Predict first.'},

        {'kind': 'figure', 'title': 'Check your prediction', 'tag': 'Try it',
         'figure': FIG + 's5-3-front-or-end.svg',
         'caption': 'Some intersections get a number along a roundabout way, and it\'s **too big**. The '
                    'walk trusts the numbers.',
         'notes': 'Different from the end: (1, 2), (0, 2), (0, 1) and (0, 0). The path takes 9 steps '
                  'and not 7.'},

        {'kind': 'bullets', 'title': 'Depth-first', 'tag': 'Try it',
         'bullets': [
             'Taking the newest one means going **deep** before going wide',
             'A search that does that is called **depth-first**',
             'To see it in your program, change `pop(0)` to `pop()` and run `test_bfs_walls()`',
             'Then change it back',
         ],
         'size': 28,
         'callout': 'With no walls, it happens to give the right length. So one test isn\'t enough.',
         'tone': 'teal'},

        # --- Activity · Stop the wave at the start ---
        {'kind': 'bullets', 'title': 'Stop the wave at the start', 'tag': 'Activity',
         'bullets': [
             'The walk only uses numbers **smaller** than the one on S',
             'So once S comes off the front of the list, nothing after it matters',
         ],
         'size': 32,
         'notes': 'Why stop when S comes off the list, and not when it gets its number? For BFS both '
                  'work. Module 6 needs this version, because there a number can still get smaller '
                  'while it\'s waiting.'},

        {'kind': 'bullets', 'title': 'Stop the wave: change the code', 'tag': 'Activity',
         'bullets': [
             'Give `bfs_distances()` one more parameter: `def bfs_distances(start, destination):`',
             'Change the call in `compute_bfs_path()` to match',
             'Right after `current` comes off the list, add the two lines on the right',
         ],
         'size': 26, 'split': 0.58,
         'code': '''
        if current == start:
            break
''',
         'code_size': 18},

        {'kind': 'bullets', 'title': 'Stop the wave: test it', 'tag': 'Activity',
         'lead': 'In `test_distances()`:', 'lead_h': 0.75,
         'bullets': [
             'Change the call to `bfs_distances((0, 0), (3, 0))`',
             'Add a second `print_grid()` line that starts from (3, 2)',
         ],
         'size': 30,
         'callout': '**Predict** which intersections stay dots',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Stop the wave: check your second grid', 'tag': 'Activity',
         'lead': 'The first grid is the same as before, because (0, 0) is the last one on the list. The '
                 'second one stops early:',
         'lead_h': 1.0,
         'code': '''
 3 |   .  .  .  .
 2 |   .  .  3  2
 1 |   .  X  2  1
 0 |   .  X  1  0
    -------------
       0  1  2  3
''',
         'code_size': 24,
         'callout': 'Run the five tests again. **Success:** all five paths are the same as before.',
         'tone': 'green',
         'notes': 'The finished BFS PLANNER section is in the page\'s teacher mode.'},

        # --- Optional extension ---
        {'kind': 'bullets', 'title': 'Optional: the BFS class', 'tag': 'Optional extension',
         'bullets': [
             '`BFS` holds two things: the size of the grid and the blocked list',
             'It has the same methods as `Manhattan`, so one program can use either',
             'Neither one remembers where the robot is',
         ],
         'size': 25, 'split': 0.43,
         'code': '''
class BFS:
    def __init__(self, rows=4, cols=4):
        self.rows = rows
        self.cols = cols
        self.blocked = []

planner = BFS()
planner.blocked = [(1, 1)]
path = planner.compute_path((0, 0), (3, 3))
''',
         'code_size': 17,
         'callout': 'Paste the outline from the lesson page, and move your function bodies into it',
         'tone': 'teal',
         'notes': 'For students whose functions pass all five tests. The outline goes in place of the '
                  'BFS PLANNER banner, bfs_distances() and compute_bfs_path(). It has three more '
                  'methods: get_neighbors(), bfs_distances() and compute_path(). Delete get_neighbors() '
                  'and BLOCKED from GRID GRAPH, because they live in the object now. ROWS, COLS, '
                  'print_grid() and the tests stay. The three finished methods are in a Reveal on the '
                  'page. From here on, these students use the class.'},

        {'kind': 'code', 'title': 'Optional: two changes in the Manhattan part', 'tag': 'Optional extension',
         'lead': '**1.** Give the `Manhattan` class a blocked list:', 'lead_h': 0.65,
         'code': '''
    def __init__(self):
        # Manhattan cannot route around obstacles. This list
        # exists so every planner can be tested the same way.
        # compute_path() deliberately never reads it.
        self.blocked = []
''',
         'code_size': 19,
         'callout': '**2.** Delete `planner = Manhattan()`. In `run_test()`, change '
                    '`planner.compute_path(...)` to `Manhattan().compute_path(...)`.',
         'tone': 'teal', 'callout_size': 20,
         'notes': 'run_test() is from Lesson 4-3. In the tests, put planner. in front of the function '
                  'names, use compute_path for compute_bfs_path, and planner.blocked for BLOCKED. That '
                  'one doesn\'t need global, because it changes the object and not a name in the file. '
                  'Last, students write test_two_planners(): set blocked on a Manhattan() and a BFS() to '
                  '[(1, 0), (1, 1)], and print each compute_path((0, 0), (3, 0)). BFS goes around, and '
                  'Manhattan drives straight through.'},

        {'kind': 'check', 'tag': 'Optional extension',
         'question': 'Why does `Manhattan` get a blocked list that it never reads?',
         'options': ['So you can set up either planner the same way, without knowing which one it is',
                     'Because Manhattan can go around obstacles if you tell it about them',
                     'Python requires every class to have the same attributes',
                     'It is a mistake'],
         'answer': 0,
         'explanation': 'A program that sets `planner.blocked` works with both. Manhattan ignores the '
                        'list, and drives through the wall.'},

        {'kind': 'cards',
         'cards': [
             ('Phones', 'Friends of friends',
              'A social app that suggests "people you may know" does a breadth-first search: your '
              'friends are 1 step away, and their friends are 2.'),
             ('Printers', 'Queues',
              'A printer keeps the jobs in a queue. The first one sent is the first one printed.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Which line takes the oldest intersection off the list?',
             'How does the program know whether an intersection has a number yet?',
             'Two of the five tests give an empty path. Why does each one?',
         ],
         'next': 'a test that works for any planner, and then you swap Manhattan for BFS',
         'notes': 'Answers: 1. current = to_visit.pop(0). 2. neighbor in distance: it gets a key '
                  'only when it gets a number. 3. In Test 3 the robot is already there. In Test 5 the '
                  'start never gets a number, so there\'s no way through. Exit ticket: the "adds current '
                  'before stepping" question.'},
    ],
}
