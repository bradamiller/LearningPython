DECK = {
    'module': 5, 'lesson': 4,
    'doc': 'module-05-pathfinding/lesson-04-pathfinding-functions',
    'title': 'The Pathfinding Functions',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write `add_blocked(intersection)`: recorded **once**, even if told twice',
             'Add a blocked check to each of `get_neighbors()`\'s four `if`s, so a blocked '
             'intersection is **nobody\'s neighbor**',
             'State the **two planner rules**: the position is passed in; the path leaves the start out',
             'Explain why the blocked list is shared, and why `get_neighbors()` reads it on every call',
         ],
         'notes': '45 minutes. The concept turns into code, in stages. Today the GRID GRAPH '
                  'section becomes a toolkit like Module 2\'s sensor code: a shared blocked list, '
                  'a function that adds to it, and one more check in each of get_neighbors()\'s '
                  'four ifs. A new BFS PLANNER section opens with a placeholder that Lesson 5-5 '
                  'fills in.'},

        {'kind': 'bullets', 'title': 'Where do obstacles go?', 'tag': 'Discuss',
         'bullets': [
             'Three lessons from now: the robot sees an obstacle with its rangefinder '
             '**while driving**',
             'It has to plan around it',
             'Where does it write down that the obstacle is there?',
         ],
         'size': 28,
         'notes': 'Most students say "pass the list to the function". Agree that it is half right, then '
                  'ask when the robot finds out about each obstacle: one at a time, in the middle of '
                  'driving.'},

        {'kind': 'bullets', 'title': 'Answer', 'tag': 'Discuss',
         'bullets': [
             '"Pass the list in" is **half right**',
             'Obstacles arrive **one at a time**, while driving',
             'So the list has to last **between** one path and the next',
         ],
         'size': 28,
         'callout': 'One list at the top of the section, where every function can see it',
         'tone': 'green'},

        {'kind': 'code', 'title': 'One list at the top of the section',
         'lead': 'At the top of GRID GRAPH, where every function can see it, like `ROWS` and `COLS`:',
         'lead_h': 1.2,
         'code': 'BLOCKED = []     # intersections the robot must not drive through',
         'code_size': 24,
         'callout': 'Capitals, like `THRESHOLD`: it is a setting. It grows only through **one function**.',
         'tone': 'teal',
         'notes': 'A variable at the top of the section that every function can see is the same idea '
                  'students used for the sensor toolkit in Module 2 (reflectance and THRESHOLD at the '
                  'top of LINE SENSOR). Capitals because it is a setting, not something that changes '
                  'in the middle of a calculation.'},

        {'kind': 'figure', 'title': 'One list, three ways in, one way out',
         'figure': '/img/lesson-m5-04/blocked-list-2.svg',
         'caption': 'Every plan reads BLOCKED as it stands right now.',
         'notes': 'Point at the three sources: a paper test in Lesson 5-6, the rangefinder in Lesson 5-7, '
                  'and the student typing in a list in Lesson 5-8. All three call add_blocked(), and '
                  'get_neighbors() reads BLOCKED on every call.'},

        {'kind': 'bullets', 'title': 'Two rules we will never break',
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

        {'kind': 'code', 'title': 'Add to robot.py: the blocked list',
         'lead': 'At the end of GRID GRAPH, under your Lesson 5-3 test:',
         'lead_h': 0.7,
         'code': '# --- Lesson 5-4: the blocked list ---\n'
                 '# BLOCKED is the one record of where the robot must not go.\n'
                 '# add_blocked() is the one way in: tests, the rangefinder and\n'
                 '# you all use it. get_neighbors() reads it on every call, so a\n'
                 '# blocked intersection is never anyone\'s neighbor.\n'
                 'BLOCKED = []             # intersections the robot must not drive through\n'
                 '\n'
                 'def add_blocked(intersection):\n'
                 '    """Record intersection in BLOCKED, once, even if told twice."""\n'
                 '    pass\n'
                 '\n'
                 'def clear_blocked():\n'
                 '    """Empty BLOCKED in place, so a test can start fresh."""\n'
                 '    pass',
         'code_size': 18,
         'notes': 'Two pastes today and one change. This is the first paste. Both bodies are written '
                  'in Step 1.'},

        {'kind': 'code', 'title': 'Add to robot.py: BFS PLANNER',
         'lead': 'After GRID GRAPH, above `RUN`. The placeholder body is given: Lesson 5-5 replaces it.',
         'lead_h': 0.7,
         'code': '# ===== BFS PLANNER =====\n'
                 '# The second planner. compute_bfs_path(start, destination)\n'
                 '# has the same shape as the MANHATTAN PLANNER\'s function and\n'
                 '# keeps the same two promises (told the position; the path\n'
                 '# leaves the start out), but it numbers the grid as a wave\n'
                 '# from the destination, so it routes AROUND whatever is in\n'
                 '# BLOCKED. Pure dictionary work: every test here runs with\n'
                 '# the robot still.\n'
                 '\n'
                 'def compute_bfs_path(start, destination):\n'
                 '    """Shortest path from start to destination around\n'
                 '    BLOCKED, as the list of intersections to drive to."""\n'
                 '    print("compute_bfs_path is not written yet!")\n'
                 '    return []',
         'code_size': 17,
         'notes': 'A planner is a different kind of work from a graph, so it gets its own section. The '
                  'placeholder is given because it is not the function yet. The change to '
                  'get_neighbors() is Step 2.'},

        {'kind': 'bullets', 'title': 'Activity · Build the toolkit',
         'bullets': [
             '**Step 1:** write `add_blocked()` and `clear_blocked()`',
             '**Step 2:** add a blocked check to each of `get_neighbors()`\'s four `if`s',
             '**Step 3:** read the placeholder; test with a wall',
         ],
         'callout': 'All paper tests: the robot stays on the desk',
         'tone': 'teal',
         'notes': 'The thing to listen for during the activity is a blocked check missing from one '
                  'of the four ifs. Budget time for Step 2.'},

        {'kind': 'steps', 'title': 'Step 1 · add_blocked()',
         'notes': 'Why the if: the robot may see the same wall twice. (2, 0) in the list twice is '
                  'harmless but untidy. Students write both bodies now and test them in Step 3. If '
                  'anyone asks why there is no global, hold it for the next slide.',
         'lead': 'The one way to tell the planner about an obstacle.',
         'lead_h': 0.65,
         'steps': [
             'An `if` and an `append`: add it **only if not already there**',
             'The robot may see the same wall twice',
             '`clear_blocked()`: `pop()` until empty, **in place**',
         ],
         'callout': 'Write both bodies. Step 3 gives you the test.',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Does it need `global`?',
         'lead': 'In Lesson 2-7, `set_threshold()` needed `global THRESHOLD`. What does each do to the name?',
         'lead_h': 1.2,
         'code': '    THRESHOLD = new_value              # Lesson 2-7: REASSIGNS the name -- needs global\n'
                 '    BLOCKED.append(intersection)       # today: CHANGES the list -- no global needed',
         'code_size': 18,
         'callout': '`global` is only for **reassigning** a name. `append` changes the list '
                    '`BLOCKED` already names.',
         'tone': 'teal',
         'notes': 'append reassigns nothing: BLOCKED still names the same list, which just has one more '
                  'thing in it. clear_blocked() is the same idea the other way. Writing BLOCKED = [] '
                  'inside it would reassign the name and need global; popping does not. This is the '
                  'exit ticket question, so give it time.'},

        {'kind': 'figure', 'title': 'Change the list, or the name?',
         'figure': '/img/lesson-m5-04/append-vs-assign.svg',
         'caption': '`append` changes the list the name points at. `=` points a name at something else, '
                    'and inside a function that name is a new local.',
         'notes': 'Right side: BLOCKED = [] inside a function makes a new local name pointing at a new '
                  'empty list, gone when the function returns. The real BLOCKED is untouched. That is '
                  'the case that needs global.'},

        {'kind': 'check',
         'question': 'Why does `add_blocked()` not need `global BLOCKED`, when `set_threshold()` in '
                     'Lesson 2-7 needed `global THRESHOLD`?',
         'options': ['`append` changes the list in place; `set_threshold` reassigns the name',
                     'Lists are always global',
                     '`BLOCKED` is in capital letters',
                     'It does need it: the code above is wrong'],
         'answer': 0,
         'explanation': '`global` is needed only to reassign a module-level name. Appending to a list changes '
                        'the list that BLOCKED already names; the name itself is untouched.'},

        # --- Step 2 · get_neighbors(): blocked intersections are nobody's neighbor ---
        {'kind': 'bullets', 'title': 'Step 2 · Blocking removes a node', 'tag': 'Activity',
         'bullets': [
             'A blocked intersection is **removed**: the node and all its edges',
             'Block (1,1) on a 3×3 grid',
             '(0,1), (1,0), (1,2) and (2,1) each lose a neighbor',
         ],
         'split': 0.55, 'size': 24,
         'figure': '/img/lesson-m5-01/graph-blocked-xy.svg',
         'notes': 'The node goes, and so do the edges into it. In code both are the one check: a '
                  'blocked intersection is never anyone\'s neighbor, and the search only ever '
                  'reaches an intersection as somebody\'s neighbor. The one way in that is left, '
                  'starting the search on a blocked destination, is a single if in Lesson 5-5.'},

        {'kind': 'check',
         'question': 'After (1,1) is blocked, how many neighbors does (0,1) have?',
         'options': ['3: nothing changed', '2: it lost its connection to the right, to (1,1)',
                     '4', '0'],
         'answer': 1,
         'explanation': '(0,1) used to connect to (0,0), (0,2) and (1,1). With (1,1) removed, two '
                        'remain.'},

        {'kind': 'bullets', 'title': 'Step 2 · One more test in each `if`', 'tag': 'Activity',
         'bullets': [
             'Each `if` already asks: is it **on the grid**?',
             'Now it also asks: is it **open**?',
             'Add `and` and a second test: the neighbor is **not in** `BLOCKED`',
             'Keep the order **left, right, down, up** (Lesson 5-2\'s trace)',
         ],
         'size': 26,
         'callout': 'Then `get_neighbors()` never hands back a blocked intersection',
         'tone': 'teal',
         'notes': 'The change is in place, in GRID GRAPH: no new function. The order matters '
                  'because it is why the Lesson 5-2 trace\'s path matched the table. A check '
                  'missing from one of the four ifs only shows up in Lesson 5-5, as a search that '
                  'walks into a wall in that one direction. Catch it today.'},

        {'kind': 'steps', 'title': 'Step 2 · Test it again', 'tag': 'Activity',
         'notes': 'Nothing is blocked yet, so the new tests change nothing: the output must be '
                  'exactly Lesson 5-3\'s.',
         'steps': [
             'Run `test_neighbors()` again',
             'Nothing blocked: the four lines match **Lesson 5-3**',
         ],
         'callout': 'Don\'t go on until they do',
         'tone': 'orange'},

        {'kind': 'check',
         'question': '(1,1) is blocked on the 4×4 grid. What does `get_neighbors((1, 2))` return?',
         'options': ['[(0, 2), (2, 2), (1, 3)]: down is (1, 1), which is blocked',
                     '[(0, 2), (2, 2), (1, 1), (1, 3)]',
                     '[(0, 2), (2, 2)]',
                     '[]: (1, 2) touches a blocked intersection'],
         'answer': 0,
         'explanation': 'Left (0, 2), right (2, 2) and up (1, 3) are on the grid and open. Down is '
                        '(1, 1): on the grid, but in BLOCKED, so its if fails and it is never '
                        'appended.'},

        # --- Step 3 · The placeholder, and a test with a wall in it ---
        {'kind': 'bullets', 'title': 'Step 3 · Why read BLOCKED every call?', 'tag': 'Activity',
         'notes': 'This is the fourth wrap-up question. Point back at the blocked-list figure: one '
                  'way in, and every plan reads the list fresh. On a 4×4 grid, working out four '
                  'neighbors costs nothing worth measuring.',
         'lead': 'Why not work out every intersection\'s neighbors **once**, at the top of the '
                 'file, and keep them?',
         'lead_h': 1.0,
         'bullets': [
             'A wall found on the third move must be out of the plan for the fourth',
             '`get_neighbors()` reads `BLOCKED` every time it is called',
             'A new wall counts at once: no "forgot to update" bug',
         ],
         'callout': 'Every plan uses the list **as it stands right now**',
         'tone': 'teal'},

        {'kind': 'steps', 'title': 'Step 3 · test_blocked_neighbors()',
         'notes': 'The lesson page describes the test in words; students write it. It exercises all '
                  'three functions. The expected output is on the next slide.',
         'lead': 'Write it, and set the run line to it.',
         'lead_h': 0.65,
         'steps': [
             'Block `(1, 1)` with `add_blocked()`',
             'Print the blocked list, then the neighbors of `(0, 1)` and of `(1, 0)`',
             'Call `add_blocked((1, 1))` again and print the list',
             'Print what `compute_bfs_path((0, 0), (3, 3))` returns',
         ]},

        {'kind': 'code', 'title': 'Step 3 · Check your output', 'tag': 'Activity',
         'code': 'Blocked: [(1, 1)]\n'
                 'Neighbors of (0,1): [(0, 0), (0, 2)]\n'
                 'Neighbors of (1,0): [(0, 0), (2, 0)]\n'
                 'Blocked after adding (1,1) again: [(1, 1)]\n'
                 'compute_bfs_path is not written yet!\n'
                 'Path: []',
         'code_size': 22, 'width': 9,
         'callout': 'Check: `(1, 1)` gone from both lists of neighbors, and the blocked list still '
                    '**one** entry long',
         'tone': 'green',
         'notes': 'The two neighbor lines each check a different direction: (0,1) loses its right '
                  'neighbor, (1,0) its up neighbor. A missing check shows here. The empty path is '
                  'the placeholder\'s: for now, the right answer to nothing.'},

        {'kind': 'bullets', 'title': 'Before you leave',
         'lead': 'Write down (don\'t run) what these should return once Lesson 5-5 is done, with '
                 'nothing blocked:',
         'lead_h': 1.5,
         'bullets': [
             '`compute_bfs_path((0, 0), (0, 2))`',
             '`compute_bfs_path((2, 2), (2, 2))`',
         ],
         'size': 32,
         'callout': 'Use the two rules: what is in the path, and what is left out?',
         'tone': 'teal',
         'notes': 'Answers: [(0, 1), (0, 2)] and [], Rule 2 both times. Challenge for early finishers: '
                  'add_blocked((1, 0)), add_blocked((1, 1)), and print the neighbors of every '
                  'intersection in the left column (x = 0). Which of them can still reach the column '
                  'at x = 2, and through what? Then: using only get_neighbors() and the wave idea, '
                  'write is_reachable(a, b). They will write most of Lesson 5-5 a day early, which '
                  'is fine.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'notes': 'Rule 1 and the shared list are the same idea at any scale: one owner for each fact. '
                  'A navigation app keeps one shared list of closed roads and routes around it: '
                  'this toolkit at city scale.',
         'cards': [
             ('Maps', 'Closures', 'One shared list of closed roads; every route goes around '
                                  'it.'),
             ('Software', 'One owner', 'Keep one copy of each fact and tell everything '
                                                'else. Copies drift apart.'),
             ('Robotics', 'Vacuums', 'A robot vacuum\'s map fills in as it bumps walls: '
                                            'a huge BLOCKED list.'),
         ],
         'height': 4.0},

        {'kind': 'wrapup',
         'questions': [
             'What does blocking a node remove?',
             'What are the two planner rules?',
             'Who calls `add_blocked()`?',
             'Why does `get_neighbors()` read `BLOCKED` on every call?',
             'Why no `global` in `add_blocked()`?',
         ],
         'next': 'the placeholder becomes real: compute_bfs_path()',
         'notes': 'Answers: the node and all its edges, so it is nobody\'s neighbor. Told the '
                  'position, and the path excludes the start. A paper test in 5-6, the '
                  'rangefinder in 5-7, and you in 5-8, typing in what the last run found. So a '
                  'just-found obstacle is already nobody\'s neighbor. Appending changes the list; '
                  'it does not reassign the name. Formative: the two rules from memory, a missed '
                  'blocked check caught, the global explanation. Exit ticket: "Why doesn\'t '
                  'add_blocked() need global?" Next lesson: the wave of numbers from the '
                  'destination and the walk downhill from Lesson 5-2, in about twenty lines.'},
    ],
}
