"""Module 6, Lesson 6-5, for students who built the classes."""

SHAPE = '''
class Dog:
    def speak(self):
        return "Woof"

class Cat:
    def speak(self):
        return "Meow"

def meet(pet):
    print(pet.speak())

meet(Dog())
'''

DECK = {
    'module': 6, 'lesson': 5,
    'doc': 'module-06-dijkstra/lesson-05-three-planners-one-harness',
    'title': 'Three Planners, One Harness',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Turn your Dijkstra functions into a class',
             'Say why one program can use three different classes',
         ],
         'notes': '40 to 45 minutes. This lesson is an optional extension, for students who built the '
                  'Manhattan and BFS classes in Lessons 4-3 and 5-3. Students who finished Lesson 6-3 '
                  'need about half an hour. It\'s the same code with self. in front.'},

        {'kind': 'bullets', 'title': 'A third class',
         'bullets': [
             'You built the `Manhattan` and `BFS` classes in Lessons 4-3 and 5-3',
             'Now you\'ll write the third one, `Dijkstra`',
             'You\'ll test all three with the **same program**. It never finds out which one it has.',
         ],
         'size': 32},

        {'kind': 'bullets', 'title': 'One name, different objects', 'tag': 'Predict',
         'lead': '`meet()` calls `speak()` on whatever you hand it. What does each version print?',
         'lead_h': 1.35,
         'bullets': [
             'As it is here',
             'The last line is `meet(Cat())`',
             'The `Cat` method is called `purr`, and the last line is `meet(Dog())`',
             'The `Cat` method is called `purr`, and the last line is `meet(Cat())`',
         ],
         'code': SHAPE, 'split': 0.52, 'size': 26, 'code_size': 20,
         'notes': 'On the lesson page this is an animation: choose what line 6 and line 12 say, and press '
                  'Run or Step.'},

        {'kind': 'table', 'title': 'Check your predictions',
         'headers': ['Cat has', 'Last line', 'It prints'],
         'widths': [2.2, 3, 7], 'row_h': 0.9, 'size': 24,
         'rows': [
             ['`speak()`', '`meet(Dog())`', '`Woof`'],
             ['`speak()`', '`meet(Cat())`', '`Meow`'],
             ['`purr()`', '`meet(Dog())`', '`Woof`'],
             ['`purr()`', '`meet(Cat())`',
              "`AttributeError: 'Cat' object has no attribute 'speak'`"],
         ],
         'callout': 'What does `meet()` need to know about the object?',
         'tone': 'orange'},

        {'kind': 'bullets', 'title': 'What `meet()` needs to know',
         'bullets': [
             'Only that the object **has** a `speak()`. It doesn\'t ask what kind of object it is.',
             'This is called **polymorphism**: you write a program for anything that has the right '
             'methods',
             'Your planners all have `compute_path(start, destination)`, so one test can use any of '
             'them',
         ],
         'size': 30,
         'notes': 'Keep the word light. Students have already used it twice: with functions in Lesson '
                  '5-4, and with objects in its extension. Now it gets a name.'},

        {'kind': 'bullets', 'title': 'Step 1 · Paste the Dijkstra class', 'tag': 'Activity',
         'bullets': [
             'Paste it **in place of** the DIJKSTRA PLANNER banner, `dijkstra_distances()` and '
             '`compute_dijkstra_path()`',
             'Keep `closest()`, `compare()`, the Lesson 6-4 part and your tests',
             'The WEIGHTED GRAPH section stays, too',
         ],
         'size': 30},

        {'kind': 'code', 'title': 'Step 1 · The class (1 of 3)', 'tag': 'Activity',
         'code': '''
# ===== DIJKSTRA PLANNER (class version) =====
# One Dijkstra object holds the grid size, ITS OWN blocked
# list and ITS OWN slow list, and plans by cost around both:
# the BFS class with a slow list and weight() added and the two
# Lesson 6-3 changes inside its two planning methods. Same
# names as the function version, with planner. in front; the 5-4 class
# harness tests all three planners without naming one.
class Dijkstra:
    def __init__(self, rows=4, cols=4):
        self.rows = rows
        self.cols = cols
        self.blocked = []
        self.slow_edges = []       # NEW: lives inside the planner
''',
         'code_size': 18,
         'notes': 'It\'s one paste from the lesson page, shown here on three slides.'},

        {'kind': 'code', 'title': 'Step 1 · The class (2 of 3)', 'tag': 'Activity',
         'code': '''
    def get_neighbors(self, position):
        # as in BFS
        pass

    def add_blocked(self, intersection):
        # as in BFS
        pass

    def weight(self, a, b):
        # your function, reading self.slow_edges
        pass
''',
         'code_size': 22},

        {'kind': 'code', 'title': 'Step 1 · The class (3 of 3)', 'tag': 'Activity',
         'code': '''
    def dijkstra_distances(self, start, destination):
        # your function, with self.blocked, self.get_neighbors()
        # and self.weight(); closest() stays a function
        pass

    def compute_path(self, start, destination):
        # your compute_dijkstra_path(), with
        # self.dijkstra_distances(start, destination),
        # self.get_neighbors() and self.weight()
        pass

planner = Dijkstra()
''',
         'code_size': 21},

        {'kind': 'bullets', 'title': 'Step 1 · Fill it in', 'tag': 'Activity',
         'bullets': [
             'Copy `get_neighbors()` and `add_blocked()` from your `BFS` class',
             'The other three are your functions from Lessons 6-2 and 6-3, with `self.` where the '
             'comments say',
             'Delete `planner = BFS()`',
         ],
         'callout': 'There\'s only one object called `planner`, and it\'s always the newest',
         'tone': 'orange', 'size': 30,
         'notes': 'The mistake to look for is a planner = BFS() left below the Dijkstra class. It quietly '
                  'puts the old planner back.'},

        {'kind': 'code', 'title': 'Step 2 · The same shape for all three', 'tag': 'Activity',
         'lead': 'The test will set `slow_edges` on every planner. So give `Manhattan` and `BFS` one too, '
                 'in their `__init__()`:',
         'lead_h': 1.2,
         'code': '''
        self.slow_edges = []    # never read: does not plan by cost
''',
         'code_size': 22},

        {'kind': 'steps', 'title': 'Step 3 · Three changes to the test', 'tag': 'Activity',
         'steps': [
             '`run_all_tests()` says `global SLOW_EDGES` too. Next to its first `planner.blocked = '
             'HARNESS_BLOCKED`, set `SLOW_EDGES = []` and `planner.slow_edges = SLOW_EDGES`.',
             'The seventh test sets `SLOW_EDGES = [((0, 1), (0, 2), 5)]` and `planner.slow_edges = '
             'SLOW_EDGES`. It plans with `planner.compute_path((0, 0), (0, 3))`, and sets `SLOW_EDGES = '
             '[]` when it\'s done.',
             '`compare()` makes a new `BFS()` and a new `Dijkstra()`, and gives each one `slow_edges = '
             'SLOW_EDGES` before it plans.',
         ],
         'size': 22,
         'callout': '`SLOW_EDGES` is still needed because `path_cost()` reads it'},

        {'kind': 'code', 'title': 'Step 3 · Hand over three objects', 'tag': 'Activity',
         'code': '''
def test_three_planners():
    run_all_tests("Manhattan", Manhattan())
    run_all_tests("BFS",       BFS())
    run_all_tests("Dijkstra",  Dijkstra())
''',
         'code_size': 26,
         'callout': '**Success:** they pass 4, 6 and 7 of 7',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Step 3 · `test_cost_grid()`', 'tag': 'Activity',
         'bullets': [
             'Set `planner.blocked` and `planner.slow_edges`',
             'Draw `planner.dijkstra_distances((0, 0), (0, 3))`',
         ],
         'size': 32},

        {'kind': 'bullets', 'title': 'Step 4 · On the robot', 'tag': 'Activity',
         'bullets': [
             'In `test_drive_slow_grid()`, choose an **object**: `planner = Dijkstra()` or '
             '`planner = BFS()`',
             'Give it the slow roads, and plan with `planner.compute_path()`',
             'Drive both, as in Lesson 6-4',
         ],
         'size': 30,
         'notes': 'With the Navigator class, use navigator = Navigator(position, heading) before the '
                  'button, and navigator.drive_path(path) between the two times.'},

        {'kind': 'code', 'title': 'Check your class (1 of 3)', 'tag': 'Activity',
         'code': '''
    def get_neighbors(self, position):
        x, y = position
        neighbors = []
        if x > 0 and (x - 1, y) not in self.blocked:
            neighbors.append((x - 1, y))     # left
        if x < self.cols - 1 and (x + 1, y) not in self.blocked:
            neighbors.append((x + 1, y))     # right
        if y > 0 and (x, y - 1) not in self.blocked:
            neighbors.append((x, y - 1))     # down
        if y < self.rows - 1 and (x, y + 1) not in self.blocked:
            neighbors.append((x, y + 1))     # up
        return neighbors
''',
         'code_size': 19,
         'notes': 'Show these after they get 7 of 7.'},

        {'kind': 'code', 'title': 'Check your class (2 of 3)', 'tag': 'Activity',
         'code': '''
    def add_blocked(self, intersection):
        if intersection not in self.blocked:
            self.blocked.append(intersection)

    def weight(self, a, b):
        for (end1, end2, cost) in self.slow_edges:
            if (a == end1 and b == end2) or (a == end2 and b == end1):
                return cost
        return 1
''',
         'code_size': 20},

        {'kind': 'code', 'title': 'Check your class (3 of 3)', 'tag': 'Activity',
         'code': '''
    def dijkstra_distances(self, start, destination):
        if destination in self.blocked:
            return {}
        distance = {destination: 0}
        to_visit = [destination]
        while len(to_visit) > 0:
            current = closest(to_visit, distance)
            to_visit.remove(current)
            if current == start:
                break
            for neighbor in self.get_neighbors(current):
                new_distance = distance[current] + self.weight(current, neighbor)
                if neighbor not in distance or new_distance < distance[neighbor]:
                    distance[neighbor] = new_distance
                    if neighbor not in to_visit:
                        to_visit.append(neighbor)
        return distance
''',
         'code_size': 17},

        {'kind': 'bullets', 'title': 'Check your `compute_path()`', 'tag': 'Activity',
         'lead': 'It\'s your `compute_dijkstra_path()`, with `self.` in three places:', 'lead_h': 0.7,
         'bullets': [
             '`self.dijkstra_distances(start, destination)`',
             '`self.get_neighbors(current)`',
             '`self.weight(current, neighbor)`',
         ],
         'size': 30,
         'notes': 'The whole method is on the lesson page, in the Check your Dijkstra and the harness '
                  'box.'},

        {'kind': 'code', 'title': 'Check your seventh test', 'tag': 'Activity',
         'code': '''
    HARNESS_BLOCKED = []
    planner.blocked = HARNESS_BLOCKED
    SLOW_EDGES = [((0, 1), (0, 2), 5)]
    planner.slow_edges = SLOW_EDGES
    path = planner.compute_path((0, 0), (0, 3))
    if check_cost("slow grid: (0,0) to (0,3)", (0, 0), (0, 3), path, 5):
        passed = passed + 1
    SLOW_EDGES = []
''',
         'code_size': 20,
         'notes': 'The rest of the changed harness and compare() are in the solution, in the page\'s '
                  'teacher mode.'},

        {'kind': 'check',
         'question': 'Why does `BFS` get a `slow_edges` list that it never reads?',
         'options': ['Python requires every class to have the same attributes',
                     'So that every planner has the same shape, and the test never has to ask which one '
                     'it has',
                     'Because `BFS` uses weights too',
                     'It doesn\'t. The test skips `BFS`'],
         'answer': 1,
         'explanation': 'It\'s the same reason that `Manhattan` has a `blocked` list. Without it, the test '
                        'would need an `if` for each class.'},

        {'kind': 'wrapup',
         'questions': [
             'What does `Dijkstra` have that `BFS` doesn\'t use?',
             'Why can one test use all three classes?',
         ],
         'notes': 'Answers: 1. A slow list that it reads, a weight() method, and the two changes from '
                  'Lesson 6-3. 2. They all have compute_path(start, destination), a blocked list and a '
                  'slow_edges list. Exit ticket: "What would the test need if only Dijkstra had a slow '
                  'list?" An if for each class. '
                  'This is the last lesson in the course.'},
    ],
}
