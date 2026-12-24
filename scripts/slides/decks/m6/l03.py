"""Module 6, Lesson 6-3. Stills: scripts/figures/stills/m6.js."""

FIG = './decks/m6/fig/'
FANOUT = '/img/lesson-m6-03/fanout-bfs-vs-dijkstra-3.svg'

DECK = {
    'module': 6, 'lesson': 3,
    'doc': 'module-06-dijkstra/lesson-03-from-bfs-to-dijkstra',
    'title': 'From BFS to Dijkstra',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what the two changes are, and why it takes both',
             'Find the smallest one in a list',
             'Change a copy of a working program, one step at a time',
             'Explain every number that your new planner writes',
         ],
         'notes': '55 to 65 minutes, robot on the desk. BFS never looks at a weight. Students don\'t '
                  'start again to fix that: they copy their BFS and change two things. The copy is '
                  'Dijkstra\'s algorithm.'},

        # --- Find the two changes ---
        {'kind': 'bullets', 'title': 'Two rules you can change', 'tag': 'Try it',
         'lead': 'These are your steps from Module 5, on a grid with a slow road.',
         'lead_h': 1.25,
         'bullets': [
             '**Take** the oldest, or the closest',
             '**Count** steps, or costs',
             'That makes **four** combinations. Try them all, and write down what each one gives you.',
         ],
         'figure': FIG + 's6-3-start.svg', 'split': 0.55, 'size': 30,
         'notes': 'On the lesson page this is an animation: choose a rule for Take and a rule for Count, '
                  'and step through it. Use the grid called One slow road. Without the page, give each '
                  'group one combination to do on paper.'},

        {'kind': 'table', 'title': 'What does each one give you?', 'tag': 'Try it',
         'headers': ['Take', 'Count', 'What happens?'],
         'widths': [3, 2, 6], 'row_h': 0.85, 'size': 26,
         'rows': [
             ['the oldest', 'steps', ''],
             ['the closest', 'steps', ''],
             ['the oldest', 'costs', ''],
             ['the closest', 'costs', ''],
         ]},

        {'kind': 'table', 'title': 'Check your table',
         'headers': ['Take', 'Count', 'What happens?'],
         'widths': [3, 2, 6], 'row_h': 0.85, 'size': 24,
         'rows': [
             ['the oldest', 'steps', 'That\'s BFS: a path with a cost of 7'],
             ['the closest', 'steps', 'The same path. Nothing looks at the slow road'],
             ['the oldest', 'costs', 'It gets stuck'],
             ['the closest', 'costs', 'A path with a cost of **5**'],
         ],
         'callout': 'You need both changes',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Look at the third one again', 'tag': 'Think about it',
         'lead': 'Take the oldest, and count costs.', 'lead_h': 0.7,
         'bullets': [
             '(0,\u00a01) gets a **6** from the slow road',
             'Later there\'s a cheaper way, and it gets a **4**',
             'What went wrong in between?',
         ],
         'figure': FIG + 's6-3-six.svg', 'split': 0.55, 'size': 30,
         'notes': 'On the page, step through this combination slowly. The picture shows the moment when '
                  '(0, 1) gets its 6.'},

        {'kind': 'figure', 'title': 'The cheaper way came too late',
         'figure': FIG + 's6-3-what-went-wrong.svg', 'still': True,
         'caption': '(0, 1) was the oldest one waiting, so it got its turn while it still had a 6. It '
                    'gave (0, 0) a 7.',
         'notes': 'Why does it get stuck? S gets its turn with a 7, and the wave stops. Its neighbor has '
                  'a 4 by then, so no road takes 7 down by the right amount. In a student\'s program, '
                  'the walk would never finish.'},

        {'kind': 'bullets', 'title': 'Why take the closest?',
         'bullets': [
             'When you always take the **closest** one, nothing that\'s still waiting can lead to a '
             'cheaper way',
             'So by the time an intersection gets its turn, its number is **final**',
         ],
         'figure': FIG + 's6-3-dijkstra.svg', 'split': 0.55, 'size': 30,
         'notes': 'The picture is the fourth combination: closest and costs.'},

        {'kind': 'check',
         'question': 'BFS takes the oldest one, and that works. Why?',
         'options': ['Every step costs 1, so the oldest one waiting is always one of the closest',
                     'BFS lists are shorter',
                     'BFS checks every number twice',
                     'It only works on small grids'],
         'answer': 0,
         'explanation': 'When some roads cost more, one that went on the list later can be closer than one '
                        'that went on earlier.'},

        # --- Activity: Get ready ---
        {'kind': 'bullets', 'title': 'Step 1 · A test that fails now', 'tag': 'Activity',
         'bullets': [
             'Before you change a program, have a test that **fails now** and **passes when you\'re '
             'done**',
             'Make four changes to your `run_all_tests()` from Lesson 5-4',
             'The six tests stay as they are',
         ],
         'size': 32},

        {'kind': 'code', 'title': 'Step 1 · Four changes', 'tag': 'Activity',
         'code': '''
    global BLOCKED
    global SLOW_EDGES                       # 1. a second list to set
    ...
    BLOCKED = []
    SLOW_EDGES = []                         # 2. open grid, no slow edges
    ...                                     #    the six cases, as they are
    BLOCKED = []
    SLOW_EDGES = [((0, 1), (0, 2), 5)]      # 3. the seventh case: slow grid
    path = planner((0, 0), (0, 3))
    if check_cost("slow grid: (0,0) to (0,3)", (0, 0), (0, 3), path, 5):
        passed = passed + 1
    SLOW_EDGES = []
    print(name + ":", passed, "of 7 passed")   # 4. seven now
''',
         'code_size': 16,
         'callout': 'Set the run line to `test_harness()`. **Success:** Manhattan passes 4 of 7, BFS '
                    'passes 6 of 7, and both fail the slow grid.',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 2 · Paste above `RUN` (1 of 3)', 'tag': 'Activity',
         'code': '''
# ===== DIJKSTRA PLANNER =====
# The third planner, made by copying the BFS PLANNER's two
# functions and changing two things: take the CLOSEST waiting
# intersection, not the oldest, and count the WEIGHTED GRAPH's
# weight() instead of one step, keeping the cheaper total
# when an intersection is reached twice.
# Same shape, same promises; the 5-4 harness tests all three.

def closest(intersections, distance):
    """Return the entry of intersections with the smallest
    value in distance: a plain find-the-minimum loop."""
    pass
''',
         'code_size': 19,
         'notes': 'It\'s one paste from the lesson page, shown here on three slides.'},

        {'kind': 'code', 'title': 'Step 2 · Paste above `RUN` (2 of 3)', 'tag': 'Activity',
         'code': '''
def dijkstra_distances(start, destination):
    """Cheapest cost to destination from every intersection
    the wave reaches before start comes off the list."""
    # As bfs_distances(), with two changes:
    #    CHANGE 1: current = the closest() one; remove it
    #    CHANGE 2: this way costs current's cost
    #                  + weight(current, neighbor)
    #              if neighbor has no cost yet, or this is less:
    #                  record the new cost
    #                  add it to to_visit if it is not already on
    pass
''',
         'code_size': 20},

        {'kind': 'code', 'title': 'Step 2 · Paste above `RUN` (3 of 3)', 'tag': 'Activity',
         'code': '''
def compute_dijkstra_path(start, destination):
    """Cheapest path from start to destination around
    BLOCKED, by weight(), as the intersections to drive to."""
    # As compute_bfs_path(), with dijkstra_distances(), and
    #    CHANGE 2: step to the neighbor whose cost is
    #              current's cost - weight(current, neighbor)
    pass

def compare(start, destination):
    """Print BFS's and Dijkstra's answers for one trip:
    steps, cost and path, one line each."""
    for (name, planner) in [("BFS", compute_bfs_path),
                            ("Dijkstra", compute_dijkstra_path)]:
        path = planner(start, destination)
        print(" ", "{:<9}".format(name), "steps:", len(path),
              " cost:", path_cost(start, path), " ", path)
''',
         'code_size': 17,
         'notes': 'compare() is finished.'},

        {'kind': 'steps', 'title': 'Step 2 · Make the copy', 'tag': 'Activity',
         'steps': [
             'Copy the body of `bfs_distances()` into `dijkstra_distances()`',
             'Copy the body of `compute_bfs_path()` into `compute_dijkstra_path()`',
             'In the second one, call `dijkstra_distances()`',
         ],
         'size': 28,
         'callout': 'Change nothing else yet',
         'notes': 'Copy first, and change second. Students who write Dijkstra from nothing get lost. With '
                  'a copy, most have it working in twenty minutes and can explain both changes.'},

        {'kind': 'code', 'title': 'Step 2 · Test all three', 'tag': 'Activity',
         'lead': 'Write `test_three_planners()`, and run it:',
         'code': '''
run_all_tests("Manhattan", compute_manhattan_path)
run_all_tests("BFS",       compute_bfs_path)
run_all_tests("Dijkstra",  compute_dijkstra_path)
''',
         'code_size': 24,
         'callout': '**Predict:** how many will the copy pass?',
         'tone': 'orange'},

        {'kind': 'bullets', 'title': 'Step 2 · 6 of 7, the same as BFS', 'tag': 'Activity',
         'bullets': [
             'It\'s the same program with another name',
             'Now you have a safe place to make changes',
         ],
         'size': 34},

        # --- Activity: Make the two changes ---
        {'kind': 'bullets', 'title': 'Step 3 · Find the biggest', 'tag': 'Predict',
         'lead': 'First, look at how a program finds the **biggest** number in a list.',
         'lead_h': 1.1,
         'bullets': [
             'How often does `best` change in the loop, for each list?',
             ['`[4, 9, 2, 7]`', '`[9, 4, 2, 7]`', '`[2, 4, 7, 9]`'],
         ],
         'code': '''
numbers = [4, 9, 2, 7]
best = numbers[0]
for n in numbers:
    if n > best:
        best = n
print(best)
''',
         'split': 0.5, 'size': 28, 'code_size': 22,
         'notes': 'Why: Change 1 needs a function that finds the waiting intersection with the '
                  'smallest number. On the lesson page this is an animation: choose a list for line 1, and press Run or '
                  'Step.'},

        {'kind': 'table', 'title': 'Step 3 · Check your predictions', 'tag': 'Activity',
         'headers': ['List', '`best` starts at', '`best` changes to', 'How often'],
         'widths': [3.4, 3, 3.4, 2], 'row_h': 0.9, 'size': 26,
         'rows': [
             ['`[4, 9, 2, 7]`', '4', '9', '**1**'],
             ['`[9, 4, 2, 7]`', '9', 'nothing', '**0**'],
             ['`[2, 4, 7, 9]`', '2', '4, 7, 9', '**3**'],
         ],
         'callout': 'It prints 9 every time', 'tone': 'green'},

        {'kind': 'bullets', 'title': 'Step 3 · Write `closest()`', 'tag': 'Activity',
         'lead': 'It\'s the same idea, with two differences:', 'lead_h': 0.7,
         'bullets': [
             'You want the **smallest**',
             'You don\'t compare the intersections. You compare **their numbers**, `distance[node]`.',
         ],
         'size': 32,
         'notes': 'closest() looks at the whole list each time. Real maps use a faster way, called a '
                  'priority queue. If a student asks, that\'s all there is to say.'},

        {'kind': 'bullets', 'title': 'Step 3 · Use it', 'tag': 'Activity',
         'bullets': [
             'Use `closest()` in `dijkstra_distances()`, in place of `to_visit.pop(0)`',
             '`pop(0)` did two jobs: it chose one, and it took it out of the list',
             '`closest()` only chooses. To take it out, use `to_visit.remove(current)`',
         ],
         'callout': '**Success:** the copy still passes 6 of 7. This change does nothing on its own.',
         'tone': 'green', 'size': 28,
         'notes': 'They saw this in the animation: closest and steps gives the same path as BFS.'},

        {'kind': 'steps', 'title': 'Step 4 · Count the cost', 'tag': 'Activity',
         'lead': 'Three places change. Do all three before you run it.', 'lead_h': 0.65,
         'steps': [
             '**In the wave,** work out what this way costs: `distance[current] + weight(current, '
             'neighbor)`. Write it if the neighbor has no number yet, **or** if this is less than the '
             'number it has.',
             '**Still in the wave,** put the neighbor on `to_visit` only if it isn\'t on it already.',
             '**In the walk,** one step used to take 1 off the number. Now it takes off the weight of '
             'that road.',
         ],
         'size': 24,
         'notes': 'Place 2: the neighbor may have been waiting there with its old number. This is the '
                  'part students forget. The tests still pass without it, but the list fills up with '
                  'copies.'},

        {'kind': 'bullets', 'title': 'Step 4 · Run it', 'tag': 'Activity',
         'bullets': [
             '**It never finishes?** Press Stop. Check that the walk uses `weight()` too.',
             '**It still passes 6 of 7?** Look at the `or`. Is a cheaper way really replacing the old '
             'number?',
         ],
         'callout': '**Success:** Dijkstra passes **7 of 7**',
         'tone': 'green', 'size': 30},

        {'kind': 'check',
         'question': 'The wave reaches an intersection that already has a number, by a cheaper way. What '
                     'does Dijkstra do?',
         'options': ['Nothing. The first number stays, as in BFS',
                     'It writes the smaller number',
                     'It stops, and returns the path',
                     'It blocks the intersection'],
         'answer': 1,
         'explanation': 'The walk trusts the numbers, so each one has to be the lowest cost found so far.'},

        {'kind': 'code', 'title': 'Step 5 · Look at the numbers', 'tag': 'Activity',
         'lead': 'Write `test_cost_grid()`. It empties `BLOCKED`, sets `SLOW_EDGES` to the slow road at a '
                 'weight of 5, and then:',
         'lead_h': 1.1,
         'code': '''
    compare((0, 0), (0, 3))
    print_grid(ROWS, COLS, BLOCKED, dijkstra_distances((0, 0), (0, 3)))
''',
         'code_size': 20,
         'callout': '**Predict:** (0, 1) is only two steps from D. What number will it get, and why?',
         'tone': 'orange'},

        {'kind': 'code', 'title': 'Step 5 · Check your output', 'tag': 'Activity',
         'code': '''
  BFS       steps: 3  cost: 7   [(0, 1), (0, 2), (0, 3)]
  Dijkstra  steps: 5  cost: 5   [(1, 0), (1, 1), (1, 2), (0, 2), (0, 3)]

 3 |   0  1  2  3
 2 |   1  2  3  4
 1 |   4  3  4  5
 0 |   5  4  5  .
    -------------
       0  1  2  3
''',
         'code_size': 19,
         'callout': 'Your path may go around another way. The cost has to be 5.',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Why (0, 1) gets a 4', 'tag': 'Activity',
         'bullets': [
             'Up the slow road: 5 + 1 = **6**',
             'Around through x = 1: 1 + 1 + 1 + 1 = **4**',
         ],
         'figure': FIG + 's6-3-numbers.svg', 'split': 0.55, 'size': 32},

        {'kind': 'code', 'title': 'Check your Dijkstra (1 of 3)', 'tag': 'Activity',
         'code': '''
def closest(intersections, distance):
    """Return the entry of intersections with the smallest
    value in distance: a plain find-the-minimum loop."""
    best = intersections[0]
    for node in intersections:
        if distance[node] < distance[best]:
            best = node
    return best
''',
         'code_size': 21,
         'notes': 'Show these three slides after they pass 7 of 7.'},

        {'kind': 'code', 'title': 'Check your Dijkstra (2 of 3)', 'tag': 'Activity',
         'code': '''
def dijkstra_distances(start, destination):
    """Cheapest cost to destination from every intersection
    the wave reaches before start comes off the list."""
    if destination in BLOCKED:
        return {}
    distance = {destination: 0}
    to_visit = [destination]
    while len(to_visit) > 0:
        current = closest(to_visit, distance)  # CHANGE 1: was pop(0)
        to_visit.remove(current)
        if current == start:
            break
        for neighbor in get_neighbors(current):
            new_distance = distance[current] + weight(current, neighbor)   # CHANGE 2
            if neighbor not in distance or new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                if neighbor not in to_visit:
                    to_visit.append(neighbor)
    return distance
''',
         'code_size': 14.5,
         'notes': 'Everything outside the lines marked CHANGE is their BFS.'},

        {'kind': 'code', 'title': 'Check your Dijkstra (3 of 3)', 'tag': 'Activity',
         'code': '''
def compute_dijkstra_path(start, destination):
    """Cheapest path from start to destination around
    BLOCKED, by weight(), as the intersections to drive to."""
    distance = dijkstra_distances(start, destination)
    if start not in distance:
        return []
    path = []
    current = start
    while current != destination:
        for neighbor in get_neighbors(current):
            # CHANGE 2: was distance[current] - 1
            if neighbor in distance and distance[neighbor] == distance[current] - weight(current, neighbor):
                current = neighbor
                break
        path.append(current)
    return path
''',
         'code_size': 16,
         'notes': 'The long line with CHANGE 2 is the only one that differs from their BFS walk, apart '
                  'from the call to dijkstra_distances(). The tests are in the solution, in the page\'s '
                  'teacher mode.'},

        # --- The same search on a bigger grid ---
        {'kind': 'figure', 'title': 'A bigger grid', 'tag': 'Predict',
         'figure': FANOUT, 'still': True, 'frame': 0.0, 'crop': (0.0, 0.1, 0.565, 1.0),
         'caption': 'A wall leaves two ways to get past it. The one at the top is a slow road. Which way '
                    'will each planner go?',
         'notes': 'On the lesson page this is an animation with two buttons, one for each planner. Each '
                  'of the two slow blocks costs 5.'},

        {'kind': 'figure', 'title': 'BFS goes over the top',
         'figure': FANOUT, 'still': True, 'frame': 0.415,
         'caption': '9 steps, with a cost of **17**'},

        {'kind': 'figure', 'title': 'Dijkstra goes around the bottom',
         'figure': FANOUT, 'still': True, 'frame': 0.975,
         'caption': '15 steps, with a cost of **15**',
         'notes': 'On the lesson page, watch how the Dijkstra wave slows down on the slow road.'},

        {'kind': 'check',
         'question': 'Nothing is blocked, and no road is slow. How do the paths of your three planners '
                     'compare?',
         'options': ['Dijkstra\'s paths are shorter',
                     'They all have the same length',
                     'Manhattan fails',
                     'BFS and Dijkstra return []'],
         'answer': 1,
         'explanation': 'Walls separate Manhattan from the other two. Slow roads separate BFS from '
                        'Dijkstra. Without either, all three find a shortest path.'},

        {'kind': 'cards',
         'cards': [
             ('History', 'Twenty minutes in a caf\u00e9',
              'Edsger Dijkstra worked this out in 1956, without pencil or paper, while he was having '
              'coffee. It\'s still used every day.'),
             ('Software', 'Small changes',
              'Most new software is old software with a few lines changed, and the same tests run '
              'again.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What are the two changes?',
             'Why does Dijkstra sometimes write a new number over an old one, when BFS never does?',
             'Which tests does each of your three planners fail?',
         ],
         'next': 'both planners drive the real grid, and you time them',
         'notes': 'Answers: 1. Take the closest one, not the oldest. Count the cost of each road, and '
                  'keep the cheaper number. 2. In BFS the first number is always the smallest. With slow '
                  'roads, a cheaper way can turn up later. 3. Manhattan fails the two with walls and the '
                  'slow grid. BFS fails the slow grid. Dijkstra fails none. Exit ticket: "(0, 1) got a 6 '
                  'first and a 4 later. Where did each one come from?" Students with a BFS class make '
                  'this copy of the class. That\'s Lesson 6-5, and they can do it now.'},
    ],
}
