BFS_PENCIL = [
    '# for each neighbor of current:',
    '#     only if it has no number yet:',
    '#         write current\'s number + 1',
    '#         put it on the END of the list',
]
DIJKSTRA_PENCIL = [
    '# for each neighbor of current:',
    '#     this way costs: current\'s cost',
    '#         + weight(current, neighbor)',
    '#     if no cost yet, OR this is cheaper:',
    '#         write the cost',
    '#         put it on the list, if not on it',
]
# The lesson's <SideBySide>: the two pencil loops as two columns of one code block.
PENCIL = '\n'.join(
    (f'{l:<41}{r}').rstrip()
    for l, r in zip(['BFS (Module 5)', ''] + BFS_PENCIL + [''] * 2,
                    ['Dijkstra', ''] + DIJKSTRA_PENCIL))

DECK = {
    'module': 6, 'lesson': 3,
    'doc': 'module-06-dijkstra/lesson-03-from-bfs-to-dijkstra',
    'title': 'From BFS to Dijkstra',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Add the cost check to `run_all_tests()` as its seventh case',
             'Copy `bfs_distances()` and `compute_bfs_path()` as `dijkstra_distances()` and '
             '`compute_dijkstra_path()`, and keep the parts that don\'t change',
             'Make change 1: take the **closest** intersection off `to_visit`, not the oldest',
             'Make change 2: count the segment\'s **weight** instead of one step, in the wave and in '
             'the walk, and keep the cheaper total when an intersection is reached again',
             'Read a `print_grid()` of costs and explain each number',
             'Run Manhattan, BFS and Dijkstra through the same harness and say where they agree and disagree',
         ],
         'notes': '60 minutes. No robot needed. The lesson\'s shape is the point: a working thing, '
                  'copied, changed in two marked places, tested after each. Students who try to '
                  'write Dijkstra fresh get lost in to_visit bookkeeping; students who copy BFS and '
                  'change two lines have it working in twenty minutes and can explain both changes.'},

        {'kind': 'bullets', 'title': 'Not a new algorithm: your BFS, upgraded',
         'bullets': [
             'BFS fails the cost check because it **never looks at a weight**',
             'The fix is your BFS, **copied**, **renamed**, and changed in **two places**',
             'Everything else stays exactly as you wrote it in Module 5: `get_neighbors()`, '
             'the `BLOCKED` list, the wave from the destination, the walk downhill',
             'The result is **Dijkstra\'s algorithm**',
         ],
         'callout': 'By the end of the lesson: three planners running through one harness',
         'tone': 'teal'},

        {'kind': 'code', 'title': 'Skeleton, paste above `RUN` (1 of 3)',
         'lead': 'It starts the DIJKSTRA PLANNER section: a helper, the cost wave, the planner, and '
                 'one given printer.',
         'lead_h': 1.0,
         'code': '# ===== DIJKSTRA PLANNER =====\n'
                 '# The third planner, made by copying the BFS PLANNER\'s two\n'
                 '# functions and changing two things: take the CLOSEST waiting\n'
                 '# intersection, not the oldest, and count the WEIGHTED GRAPH\'s\n'
                 '# weight() instead of one step, keeping the cheaper total\n'
                 '# when an intersection is reached twice.\n'
                 '# Same shape, same promises; the 5-4 harness tests all three.\n'
                 '\n'
                 'def closest(intersections, distance):\n'
                 '    """Return the entry of intersections with the smallest\n'
                 '    value in distance: a plain find-the-minimum loop."""\n'
                 '    pass',
         'code_size': 17},

        {'kind': 'code', 'title': 'Skeleton (2 of 3): the cost wave',
         'code': 'def dijkstra_distances(start, destination):\n'
                 '    """Cheapest cost to destination from every intersection\n'
                 '    the wave reaches before start comes off the list."""\n'
                 '    # As bfs_distances(), with two changes:\n'
                 '    #    CHANGE 1: current = the closest() one; remove it\n'
                 '    #    CHANGE 2: this way costs current\'s cost\n'
                 '    #                  + weight(current, neighbor)\n'
                 '    #              if neighbor has no cost yet, or this is less:\n'
                 '    #                  record the new cost\n'
                 '    #                  add it to to_visit if it is not already on\n'
                 '    pass',
         'code_size': 17,
         'notes': 'The outline is only the two changes: the BFS bodies go in first, and the comments '
                  'are a checklist, not a second algorithm.'},

        {'kind': 'code', 'title': 'Skeleton (3 of 3): the planner, the printer',
         'code': 'def compute_dijkstra_path(start, destination):\n'
                 '    """Cheapest path from start to destination around\n'
                 '    BLOCKED, by weight(), as the intersections to drive to."""\n'
                 '    # As compute_bfs_path(), with dijkstra_distances(), and\n'
                 '    #    CHANGE 2: step to the neighbor whose cost is\n'
                 '    #              current\'s cost - weight(current, neighbor)\n'
                 '    pass\n'
                 '\n'
                 'def compare(start, destination):\n'
                 '    """Print BFS\'s and Dijkstra\'s answers for one trip:\n'
                 '    steps, cost and path, one line each."""\n'
                 '    for (name, planner) in [("BFS", compute_bfs_path),\n'
                 '                            ("Dijkstra", compute_dijkstra_path)]:\n'
                 '        path = planner(start, destination)\n'
                 '        print(" ", "{:<9}".format(name), "steps:", len(path),\n'
                 '              " cost:", path_cost(start, path), " ", path)',
         'code_size': 15,
         'callout': '`compare()` is given: a print, not a planner. Its `for` line unpacks each pair as '
                    'it loops (Lesson 6-2): a label, and the planner function to call with it.',
         'tone': 'teal',
         'notes': '"{:<9}".format(name) is "this name, left-aligned in nine spaces", the same trick as '
                  'print_grid()\'s "{:>3}".'},

        {'kind': 'code', 'title': 'Adding a cost test to the harness',
         'lead': 'Four edits to `run_all_tests()` in the BFS PLANNER section. None of them touches '
                 'the six cases it already runs.',
         'lead_h': 1.0,
         'code': '    global BLOCKED\n'
                 '    global SLOW_EDGES                       # 1. a second list to set\n'
                 '    ...\n'
                 '    BLOCKED = []\n'
                 '    SLOW_EDGES = []                         # 2. open grid, no slow edges\n'
                 '    ...                                     #    the six cases, as they are\n'
                 '    BLOCKED = []\n'
                 '    SLOW_EDGES = [((0, 1), (0, 2), 5)]      # 3. the seventh case: slow grid\n'
                 '    path = planner((0, 0), (0, 3))\n'
                 '    if check_cost("slow grid: (0,0) to (0,3)", (0, 0), (0, 3), path, 5):\n'
                 '        passed = passed + 1\n'
                 '    SLOW_EDGES = []\n'
                 '    print(name + ":", passed, "of 7 passed")   # 4. seven now',
         'code_size': 15,
         'callout': 'Run Module 5\'s `test_harness()`: Manhattan drops to **4 of 7** and BFS to **6 of '
                    '7**, each failing the new case',
         'tone': 'orange',
         'notes': 'The slow list is emptied at the start as well as the end for the same reason the '
                  'blocked list is: a harness has to set up its own grid, not trust whatever ran '
                  'before. The harness edit comes first deliberately: a copy that fails 6 of 7 '
                  'exactly as BFS does is the proof that the copy is faithful.'},

        {'kind': 'code', 'title': 'Copying the BFS planner',
         'lead': 'Copy the bodies of `bfs_distances()` and `compute_bfs_path()` into '
                 '`dijkstra_distances()` and `compute_dijkstra_path()`, under the comments: they are '
                 'your checklist. In the copied '
                 'walk, call `dijkstra_distances(start, destination)`. Change nothing else yet. Then '
                 '`test_three_planners()`: Lesson 5-4\'s `test_harness()` with a third line.',
         'lead_h': 1.7,
         'code': 'run_all_tests("Manhattan", compute_manhattan_path)\n'
                 'run_all_tests("BFS",       compute_bfs_path)\n'
                 'run_all_tests("Dijkstra",  compute_dijkstra_path)',
         'code_size': 22,
         'callout': 'The copy passes everything BFS passes and fails the same cost check. Now you have '
                    'a **safe place** to make two changes.',
         'tone': 'teal',
         'notes': 'Copy the bodies in place of pass. Set the run line to test_three_planners(). '
                  'Identical code, identical results: that is what students should expect, and see.'},

        {'kind': 'bullets', 'title': 'Change 1 · Closest first, not oldest first',
         'bullets': [
             'BFS takes intersections off `to_visit` in the order they went on: `to_visit.pop(0)`',
             'That works because every step costs the same: the oldest entry is always one of the '
             'closest to D',
             'With weights that is no longer true',
             'An intersection reached by a **cheap detour** may be closer, in cost, than one that went '
             'on the list earlier by a **slow road**',
         ],
         'callout': 'So Dijkstra takes the waiting intersection that is **cheapest so far**, whenever '
                    'it went on the list',
         'tone': 'orange'},

        {'kind': 'bullets', 'title': 'Change 1 · `closest()`',
         'bullets': [
             '`distance` now holds the cheapest cost found so far **to D**, not a step count',
             'Dijkstra takes the waiting intersection with the smallest value: '
             '`closest(to_visit, distance)`',
             ['Assume the first entry is best, loop over the rest, keep any entry whose `distance` is smaller',
              'Finding the biggest number in a list (Module 1), with the comparison turned round'],
         ],
         'callout': '`pop(0)` did two jobs, choosing **and** removing. `closest()` only chooses, so the '
                    'line after it has to `remove()` the chosen one from `to_visit`.',
         'tone': 'teal',
         'notes': 'closest() is a linear scan. Real implementations use a priority queue, and the old '
                  'version of this material taught one; don\'t. For a 4 by 4 grid the scan is '
                  'instant, and the queue is machinery that hides the two ideas. If a student asks: '
                  '"a priority queue is a faster way to do what closest() does" is the whole answer.'},

        {'kind': 'figure', 'title': 'The moment the two choices differ',
         'figure': '/img/lesson-m6-03/closest-vs-oldest-2.svg',
         'caption': 'Taking the oldest would settle (0, 1) at 6; taking the closest leaves it waiting '
                    'long enough for a cheaper way to turn up.',
         'notes': 'Dijkstra\'s wave from D at (0, 3), partway through on the slow grid. to_visit holds '
                  '(0, 1) at cost 6, the oldest, then three intersections at cost 3. pop(0) would '
                  'take (0, 1); closest() takes (3, 3). Before (0, 1) comes up, (1, 1) reaches it '
                  'for 4.'},

        {'kind': 'check',
         'question': 'Why can BFS get away with taking the oldest intersection off `to_visit`, and '
                     'Dijkstra cannot?',
         'options': ['BFS lists are shorter',
                     'Every step costing 1 keeps the oldest among the closest; with weights, a later '
                     'entry reached cheaply can be closer than an earlier one reached by a slow road',
                     'Dijkstra uses a dictionary and BFS uses a list',
                     'It can; the change is only for speed'],
         'answer': 1,
         'explanation': 'In BFS, the wave front is the same number of steps and the same cost from D at '
                        'once. Weights break that: cost no longer grows in step with order of '
                        'discovery, so the planner has to look up which waiting intersection is '
                        'cheapest.'},

        {'kind': 'bullets', 'title': 'Change 2 · Count the weight, keep the cheaper way',
         'bullets': [
             'BFS **numbers** a neighbor the first time it sees it and never reconsiders',
             'That is safe for BFS: the first way to reach it is always a shortest way, in steps',
             'Dijkstra adds the edge\'s **weight** to get the cost of reaching the neighbor **this** way',
             'If that beats what it already had, it **updates**',
         ],
         'callout': 'A neighbor reached again by a **cheaper** route gets a new cost',
         'tone': 'teal',
         'notes': 'Lesson heading: "Change 2 · Count the weight, and keep the cheaper way". The next '
                  'slide compares the pencil versions of the two neighbor loops.'},

        {'kind': 'code', 'title': 'The two neighbor loops, in pencil',
         'code': PENCIL,
         'code_size': 18,
         'notes': 'On the lesson page these are two blocks side by side; the slide sets them in two '
                  'columns of one block.'},

        {'kind': 'bullets', 'title': 'Three things to notice',
         'bullets': [
             'The `+ 1` becomes `+ weight(current, neighbor)`',
             'The **or** is the rest of change 2: a neighbor that already has a cost is reconsidered, '
             'and loses its old cost if this way is cheaper',
             '"If not on it" matters now: a neighbor can be reached a second time while still waiting '
             'on `to_visit`, and must not be listed twice',
         ],
         'notes': 'The "if not on it" check is the line students skip. Without it the open-grid cases '
                  'still pass but to_visit fills with duplicates, so ask them why BFS never needed it.'},

        {'kind': 'bullets', 'title': 'The walk downhill changes the same way',
         'bullets': [
             'BFS stepped to a neighbor **one less**',
             'Dijkstra steps to a neighbor whose cost is current\'s cost **minus the weight** of the '
             'block between them',
             'So the walk\'s `- 1` becomes `- weight(current, neighbor)`',
         ],
         'callout': 'The stop stays: once the start comes off the list, no cheaper way to it can turn up',
         'tone': 'orange'},

        {'kind': 'check',
         'question': 'In Dijkstra, what happens when the wave reaches an intersection it has already '
                     'given a cost, by a cheaper route?',
         'options': ['Nothing: the first cost is kept, as in BFS',
                     '`distance` for that intersection is overwritten with the cheaper total',
                     'The planner stops and returns the path',
                     'The intersection is added to `BLOCKED`'],
         'answer': 1,
         'explanation': 'That is change 2. BFS never reconsiders because its first number is already '
                        'the fewest steps. Dijkstra may find a cheaper way later and must keep it, '
                        'because the walk downhill trusts the numbers.'},

        {'kind': 'steps', 'title': 'Activity · Make the two changes',
         'lead': 'Work on your copy, in order. Run `test_three_planners()` after each step, and don\'t '
                 'go on until the result matches.',
         'steps': [
             'Write `closest()`. In `dijkstra_distances()`, swap `to_visit.pop(0)` for `closest()` + '
             '`remove()`. Harness: still **6 of 7**: the cost case still fails, because nothing adds '
             'a weight yet.',
             'Replace the neighbor loop with the weighted version, and change the walk\'s `- 1` to '
             '`- weight(current, neighbor)`. Change **both** now: a walk still looking for one less '
             'can find no neighbor to step to, and never ends. Harness: **7 of 7**.',
             'Read all three planners\' results. Manhattan fails the two blocked cases and the cost '
             'case; BFS fails only cost on the slow grid; Dijkstra passes everything.',
         ],
         'size': 20,
         'notes': 'At step 2 the cost check passes with a five-step path where BFS printed three. On '
                  'the open grid with no slow edges, all three agree on every path length. Watching '
                  'the seventh case flip to PASS at step 2 is the lesson\'s payoff. Class track: if '
                  'you built the BFS class in Lesson 5-3, the copy is of the class. Lesson 6-5 is '
                  'this lesson\'s class-track version, with the same two changes inside its '
                  'dijkstra_distances() and compute_path(), and can be done now in place of the '
                  'function version.'},

        {'kind': 'code', 'title': 'Last test: `test_cost_grid()`',
         'lead': 'Add the slow segment and call `compare((0, 0), (0, 3))`:',
         'code': '  BFS       steps: 3  cost: 7   [(0, 1), (0, 2), (0, 3)]\n'
                 '  Dijkstra  steps: 5  cost: 5   [(1, 0), (1, 1), (1, 2), (0, 2), (0, 3)]',
         'code_size': 20,
         'callout': 'Your Dijkstra path may go round a different way, back left at `(0, 2)` or on to '
                    '`(1, 3)` first, and still be right. **Cost 5** is what matters.',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'On a grid with no blocked intersections and no slow edges, how do the three '
                     'planners\' paths compare?',
         'options': ['Dijkstra\'s paths are shorter',
                     'All three are the same length; the planners only disagree when a wall or a slow '
                     'segment gives them a reason to',
                     'Manhattan fails',
                     'BFS and Dijkstra return `[]`'],
         'answer': 1,
         'explanation': 'Without obstacles, every planner finds a shortest Manhattan route. Walls '
                        'separate Manhattan from the other two; weights separate BFS from Dijkstra. '
                        'Each upgrade earns its keep on exactly the grid that needs it.'},

        {'kind': 'code', 'title': 'The cost grid',
         'lead': 'Add one line to `test_cost_grid()`:',
         'code': 'print_grid(ROWS, COLS, BLOCKED, dijkstra_distances((0, 0), (0, 3)))',
         'code_size': 22,
         'callout': '`dijkstra_distances()` is the cost wave itself: the cheapest cost from each '
                    'intersection **to D**',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Read down the left edge from D at (0, 3)',
         'bullets': [
             '(0, 2) costs 1, then (0, 1) costs **4**, not 2',
             'Through the slow segment it would be 5 + 1 = 6',
             'Right to (1, 1), up to (1, 3) and back left costs 1 + 1 + 1 + 1 = 4, so 4 is kept',
             'That one cell is **change 2** doing its job, and (0, 0), one block below it, is one more',
             'Everywhere else, the numbers are Module 5\'s BFS numbers',
             '(3, 0) has none: the wave stopped when (0, 0) came off the list',
         ],
         'size': 22,
         'split': 0.55,
         'code': ' 3 |   0  1  2  3\n'
                 ' 2 |   1  2  3  4\n'
                 ' 1 |   4  3  4  5\n'
                 ' 0 |   5  4  5  .\n'
                 '    -------------\n'
                 '       0  1  2  3',
         'code_size': 26,
         'notes': 'The cost grid is where the understanding shows. Ask students to point at the one '
                  'cell that differs from BFS and say why before they look at the explanation.'},

        {'kind': 'figure', 'title': 'Why (0, 1) is 4, not 2',
         'figure': '/img/lesson-m6-03/cost-grid-3.svg',
         'caption': 'The one cell that is not its BFS distance, and the two ways of reaching it.'},

        {'kind': 'check',
         'question': 'In the cost grid, why is (0, 1) a 4 rather than a 2?',
         'options': ['A typo in the grid',
                     'Straight up the left edge to D costs 5 + 1 = 6 because of the slow segment; the '
                     'detour through x = 1 costs 4, and Dijkstra keeps the cheaper total',
                     'Because (0, 1) is blocked',
                     'Because the grid is 4 wide'],
         'answer': 1,
         'explanation': '(0, 1) is the one place the slow segment is on the direct route, and the '
                        'printed 4 is the cheaper way round it. (0, 0) is one block further, so it is '
                        '5; every other cell matches the BFS numbers.'},

        {'kind': 'frames', 'title': 'A bigger grid: how the two waves spread',
         'figure': '/img/lesson-m6-03/fanout-bfs-vs-dijkstra-3.svg',
         'crop': (0.0, 0.1, 0.565, 1.0),
         'frames': [(0.415, '**BFS**, by steps: over the top, 9 steps, cost 17'),
                    (0.975, '**Dijkstra**, by cost: round the bottom, 15 steps, cost 15')],
         'callout': 'BFS spreads by steps, so the slow road looks like any other street. Dijkstra '
                    'spreads by cost, so its wave slows down where the road is slow.',
         'tone': 'teal',
         'notes': 'On the lesson page this is an animation with two buttons, on the 8 by 6 grid from '
                  'Lesson 5-1: a wall of four blocked intersections at x = 3, a slow road (5 per '
                  'block) across the top gap, S at (0, 4) and D at (7, 4). Both waves start at D and '
                  'stop when S comes off the list; then the walk downhill from S is drawn. These are '
                  'its two end states: BFS finished and Dijkstra finished. On the 4 by 4 floor grid '
                  'one slow segment changes one number; a bigger grid shows what change 1 does to '
                  'the shape of the search.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('History', '1956',
              'Edsger Dijkstra designed this in about twenty minutes, in his head, in a cafe, as a '
              'demonstration for a new computer. It is still the standard.'),
             ('Maps', 'Under every route',
              'Map apps run Dijkstra\'s algorithm (and descendants of it) over road networks with '
              'millions of weighted edges.'),
             ('Engineering', 'Upgrade by diff',
              'Changing two lines of tested code and re-running the tests is how most real '
              'improvements ship. The copy you kept is the rollback.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What are the two changes?',
             'What is `distance`?',
             'Where do the three planners disagree?',
         ],
         'next': 'the robot drives the slow grid twice, and the class times both runs',
         'notes': 'Answers: closest first; add the weight and keep the cheaper total. The cheapest cost '
                  'found so far from each intersection to D. Walls split off Manhattan; weights split '
                  'BFS from Dijkstra. Formative: point to the two changed regions in the copy; explain '
                  'closest(); explain one cell of the cost grid. Exit ticket: "Why does Dijkstra '
                  'sometimes overwrite distance[neighbor], when BFS never does?" Next: a BFS run and a '
                  'Dijkstra run on the slow grid, timed.'},
    ],
}
