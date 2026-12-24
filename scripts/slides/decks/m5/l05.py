"""Module 5, Lesson 5-5 · Obstacle Detection with the Rangefinder.

One slide per discussion question, then one with the answer.
Grids: scripts/figures/stills/m5c.js.
"""

FIG = './decks/m5/fig/'
SENSOR = '/img/lesson-m5-07/rangefinder-sim-still.svg'


def qa(title, points, figure=None, notes=None, tag='Discuss', rule=None, crop=None, split=0.5):
    s = {'kind': 'bullets', 'title': title, 'tag': tag, 'bullets': points, 'size': 30, 'notes': notes}
    if figure:
        s.update(figure=figure, split=split)
    if crop:
        s['crop'] = crop
    if rule:
        s.update(callout=rule, tone='green')
    return s


DECK = {
    'module': 5, 'lesson': 5,
    'doc': 'module-05-pathfinding/lesson-05-obstacle-detection',
    'title': 'Obstacle Detection',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Measure a distance with the rangefinder',
             'Decide from one reading whether the next intersection is blocked',
             'Add to a list at the top of the file from inside a function',
             'Plan again from where the robot is',
         ],
         'notes': '60 to 70 minutes, with robots. Before class, measure a box on the next '
                  'intersection of your own grid and have a threshold ready. Soft boxes and boxes '
                  'at an angle don\'t send the echo back well.'},

        {'kind': 'bullets', 'title': 'Today the robot finds the boxes',
         'bullets': [
             'Until now **you** typed the blocked intersections into the program',
             'Today the robot **looks before it drives**',
             'If there\'s a box in the way, it adds that intersection to `BLOCKED` and plans again',
         ],
         'size': 30},

        # --- The rangefinder ---
        {'kind': 'bullets', 'title': 'The rangefinder',
         'bullets': [
             'It sends out a **sound** that\'s too high to hear',
             'It times the **echo**',
             'A longer wait means that the box is further away',
         ],
         'figure': SENSOR, 'crop': (0, 0.335, 0.625, 0.655), 'split': 0.45, 'size': 30,
         'notes': 'On the lesson page this is an animation: drag the box, or press Take the box '
                  'away. Let students try it before the next two questions.'},

        qa('Question 1 of 2', ['Leave the box still, and watch the last digit', '12.3, 11.8, 12.1, ...',
                               'Why would `== 12` be a bad test?'],
           SENSOR, 'Let the animation run without touching the box.', tag='Try it',
           crop=(0, 0, 0.625, 0.33), split=0.48),
        {'kind': 'figure', 'title': 'Answer 1 of 2', 'tag': 'Try it',
         'figure': SENSOR, 'crop': (0, 0, 1, 0.655),
         'caption': 'The reading changes a little, so it may never be exactly 12. Use a **threshold**: '
                    'closer than `OBSTACLE_CM` means that something is there.'},

        qa('Question 2 of 2', ['Take the box away', 'What does it read with **no box at all**?', 'Is that a problem?'],
           SENSOR, 'In the animation, press Take the box away.', tag='Try it',
           crop=(0, 0.335, 0.625, 0.655), split=0.48),
        {'kind': 'figure', 'title': 'Answer 2 of 2', 'tag': 'Try it',
         'figure': SENSOR, 'crop': (0, 0.665, 1, 1),
         'caption': 'It reads 65535. That\'s **not less** than the threshold, so it counts as clear. '
                    'That\'s what you want.'},

        {'kind': 'code', 'title': 'In Python it takes three lines',
         'code': '''
from XRPLib.rangefinder import Rangefinder

rangefinder = Rangefinder.get_default_rangefinder()
ahead_cm = rangefinder.distance()      # float, in cm
''',
         'code_size': 24,
         'callout': 'Put the first two in the **start block** at the top of `robot.py`, with the other '
                    'imports and objects',
         'tone': 'teal'},

        {'kind': 'check',
         'question': 'How does the rangefinder measure distance?',
         'options': ['It takes a picture and looks at the size of things',
                     'It sends out a sound and times the echo',
                     'It counts how far the wheels turn',
                     'It uses GPS'],
         'answer': 1,
         'explanation': 'Sound out, echo back. The time tells it how far away the thing is, and the '
                        'XRP gives you the answer in centimeters.'},

        # --- Look before you drive ---
        {'kind': 'bullets', 'title': 'Look before you drive', 'tag': 'Try it',
         'bullets': [
             'There\'s a box on (2,\u00a00)',
             'The robot **doesn\'t know** about it',
             'It wants to get to D',
             'Before each step, say what it will do **next**',
         ],
         'figure': FIG + 's5-5-start.svg', 'split': 0.5, 'size': 30,
         'notes': 'On the lesson page this is an animation: put down some boxes, then press One step '
                  'and predict before each press. Do it with two different boxes. The first path is '
                  '(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3).'},

        {'kind': 'bullets', 'title': 'It reads 8 cm. What does it do next?', 'tag': 'Try it',
         'bullets': [
             'The robot has driven to (1,\u00a00)',
             'It faces the next intersection on its path, and looks',
             'It reads **8.0 cm**, and `OBSTACLE_CM` is 15',
         ],
         'figure': FIG + 's5-5-look.svg', 'split': 0.5, 'size': 30,
         'notes': 'The green dashes are the path. Take a prediction from the class before the next '
                  'slide.'},

        {'kind': 'figure', 'title': 'It adds the box to the list, and plans again', 'tag': 'Try it',
         'figure': FIG + 's5-5-new-path.svg',
         'caption': '(2, 0) is in `BLOCKED` now. The new path goes around it.'},

        qa('Question 1 of 2', ['A reading only says that something is **close**',
                               'How does the robot know **which** intersection is blocked?'],
           FIG + 's5-5-look.svg',
           'Act it out. Stand on an intersection, turn to face the next one on the path, and point.'),
        qa('Answer 1 of 2', ['It turned to **face** the next intersection on its path, and then it looked',
                             'So whatever it sees is on that one'],
           FIG + 's5-5-look.svg'),
        qa('Question 2 of 2', ['Which intersection does it plan **from** the second time?'],
           FIG + 's5-5-look.svg'),
        qa('Answer 2 of 2', ['The one it\'s **standing on**: (1,\u00a00)', 'It hasn\'t driven to the blocked one'],
           FIG + 's5-5-new-path-board.svg'),

        {'kind': 'check',
         'question': 'The robot is at (2, 1). It turned to face the next step, (1, 1), and reads 8 cm. '
                     'Which intersection is blocked?',
         'options': ['(2, 1), where the robot is', '(1, 1), the one it is facing', '(3, 1)',
                     'You need the heading to know'],
         'answer': 1,
         'explanation': 'The robot always turns to face the next step before it looks. So the reading '
                        'is about that step.'},

        # --- Activity ---
        {'kind': 'code', 'title': 'Paste this above RUN', 'tag': 'Activity',
         'code': '''
# ===== OBSTACLES =====
# The robot adds to BLOCKED itself. Before each step of a path
# the rangefinder looks at the intersection ahead; if there is
# something, add_blocked() puts it in BLOCKED, which the BFS
# PLANNER reads, and a new path is planned from where the
# robot stands. Facing and driving are the NAVIGATOR's job.
OBSTACLE_CM = 15                         # closer than this = blocked
SIMULATED_OBSTACLES = [(2, 0), (2, 2)]   # pretend obstacles, for a dry run

def add_blocked(intersection):
    """Add intersection to BLOCKED, once, even if seen twice."""
    pass

def simulate_rangefinder(next_pos):
    """Stand-in for rangefinder.distance(): 8.0 if next_pos is
    in SIMULATED_OBSTACLES, otherwise 50.0."""
    pass
''',
         'code_size': 16,
         'notes': 'It goes after the BFS PLANNER section. Students copy it from the lesson page.'},

        {'kind': 'steps', 'title': 'Step 1 · The sensor',
         'steps': [
             'Write `test_rangefinder()`: print `rangefinder.distance()` fifty times, a tenth of a '
             'second apart, as `test_sensors()` did in Lesson 2-1',
             'Hold a box where the next intersection would be, and then take it away',
             'Write down both readings',
             '`OBSTACLE_CM` should be **between** them. Change it if it isn\'t',
         ],
         'size': 23,
         'notes': 'Compare with the threshold you measured before class.'},

        {'kind': 'code', 'title': 'Step 2 · Which line adds to the list?', 'tag': 'Activity',
         'lead': 'The robot adds one intersection to the list that\'s already there. Which version does that?',
         'code': '''
# 1: with =                   # 2: with append()
BLOCKED = [(1, 0)]            BLOCKED = [(1, 0)]

def found_one():              def found_one():
    BLOCKED = [(2, 0)]            BLOCKED.append((2, 0))

found_one()                   found_one()
print(BLOCKED)                print(BLOCKED)
''',
         'code_size': 22,
         'callout': '**Predict** what each version prints',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose = or append() for line 4, then '
                  'press Run and watch where the new list goes.'},

        {'kind': 'table', 'title': 'Step 2 · Check your prediction', 'tag': 'Activity',
         'headers': ['Version', 'It prints'],
         'widths': [5, 5], 'row_h': 0.8, 'size': 26,
         'rows': [
             ['`BLOCKED = [(2, 0)]`', '`[(1, 0)]`'],
             ['`BLOCKED.append((2, 0))`', '`[(1, 0), (2, 0)]`'],
         ],
         'callout': 'Why does `append()` work without `global`?',
         'tone': 'orange'},

        {'kind': 'bullets', 'title': 'Step 2 · Why append() needs no global', 'tag': 'Activity',
         'bullets': [
             '`append()` changes the list that `BLOCKED` **already names**',
             '`=` would make a **new name** inside the function',
             'So `=` needs `global`, as your tests do',
         ],
         'size': 32},

        {'kind': 'steps', 'title': 'Step 2 · Write add_blocked()',
         'steps': [
             'Write `add_blocked()`. The robot might see the same box twice, so add an intersection '
             '**only if it\'s not on the list yet**',
             'Write `test_add_blocked()`: empty `BLOCKED`, add `(2, 0)` **twice**, print `BLOCKED`',
             'Run the test',
         ],
         'size': 24,
         'callout': '**Success:** it prints `Blocked: [(2, 0)]`',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Step 3 · A pretend sensor', 'tag': 'Activity',
         'bullets': [
             'First, test the program **without any boxes**',
             'Write `simulate_rangefinder()`',
             ['It returns `8.0` if `next_pos` is in `SIMULATED_OBSTACLES`',
              'It returns `50.0` if it isn\'t'],
         ],
         'size': 30,
         'notes': 'Everyone does Step 3 before Step 4. With a pretend sensor, a wrong path can only be '
                  'a mistake in the program. With a real box, it could be the sensor too.'},

        {'kind': 'code', 'title': 'Step 3 · Write test_detect_once()', 'tag': 'Activity',
         'code': '''
def test_detect_once():
    # robot at (0, 0) facing North; destination (3, 3)
    # plan the path, print it, wait for the button
    # for each next_pos in path:
    #     face it: get_desired_heading(), then turn_to()
    #     NEW: look ahead -- ahead_cm = simulate_rangefinder(
    #          next_pos) for now; rangefinder.distance() later
    #     print current_position, HEADING_NAMES[current_heading], the distance
    #     if ahead_cm < OBSTACLE_CM:
    #         add_blocked(next_pos); say so
    #         new path from HERE: compute_bfs_path(current_position,
    #             destination); print it; then break
    #     else:
    #         arrive: track_to_intersection();
    #         current_position = next_pos
    # print the blocked list
    pass
''',
         'code_size': 16,
         'notes': 'It\'s the loop from drive_path(), with a look before the drive. break ends the loop, '
                  'so today the robot plans again once and then stops. If a turn goes wrong here, fix '
                  'it in the Module 4 functions. Class versions: the driving calls are tracker. or '
                  'navigator.line_track. calls, as in Lesson 4-6. BFS gets a method add_blocked(self, '
                  'intersection), with self.blocked for BLOCKED.'},

        {'kind': 'steps', 'title': 'Step 3 · Run it on an empty grid',
         'steps': [
             'Put the robot at (0, 0) on an **empty** grid, facing North',
             'First press: it prints the path. Read it, and check that (2, 0) is on it',
             'Second press: the robot starts',
         ],
         'size': 24,
         'callout': '**Success:** it drives to (1, 0), faces (2, 0), prints a new path that goes '
                    'around it, and stops',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'Step 3 · If it goes wrong', 'tag': 'Activity',
         'bullets': [
             '**It drives through (2, 0)**',
             ['Print `ahead_cm` and `OBSTACLE_CM`'],
             '**The new path still goes through (2, 0)**',
             ['Plan **after** `add_blocked()`, not before'],
             '**The new path starts from (0, 0)**',
             ['Plan from `current_position`'],
         ],
         'size': 28},

        {'kind': 'steps', 'title': 'Step 4 · A real box',
         'steps': [
             'Change the look-ahead line to `rangefinder.distance()`',
             'Put a box on (2, 0)',
             'Run it again',
         ],
         'size': 26,
         'callout': '**Success:** the robot stops in front of the box, and prints a path around it',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Check your short functions', 'tag': 'Activity',
         'code': '''
def add_blocked(intersection):
    """Add intersection to BLOCKED, once, even if seen twice."""
    if intersection not in BLOCKED:
        BLOCKED.append(intersection)

def test_add_blocked():
    global BLOCKED
    BLOCKED = []
    add_blocked((2, 0))
    add_blocked((2, 0))
    print("Blocked:", BLOCKED)

def simulate_rangefinder(next_pos):
    """Stand-in for rangefinder.distance(): 8.0 if next_pos is
    in SIMULATED_OBSTACLES, otherwise 50.0."""
    return 8.0 if next_pos in SIMULATED_OBSTACLES else 50.0
''',
         'code_size': 18,
         'notes': 'Show this after they have run their own. 8.0 if ... else 50.0 is a one-line if that '
                  'picks one of two values. A four-line if/else with two returns works the same.'},

        {'kind': 'code', 'title': 'Check your test: plan, face and look', 'tag': 'Activity',
         'code': '''
def test_detect_once():
    current_position = (0, 0)
    current_heading = 0
    destination = (3, 3)

    path = compute_bfs_path(current_position, destination)
    print("Planned path:", path)
    board.wait_for_button()

    for next_pos in path:
        desired_heading = get_desired_heading(current_position, next_pos)
        current_heading = turn_to(current_heading, desired_heading)

        ahead_cm = simulate_rangefinder(next_pos)     # rangefinder.distance() on the robot
        print("At", current_position, "facing", HEADING_NAMES[current_heading],
              "- ahead:", ahead_cm, "cm")
''',
         'code_size': 18,
         'notes': 'The last print() is one line on the lesson page. It\'s split here to fit.'},

        {'kind': 'code', 'title': 'Check your test: blocked or clear', 'tag': 'Activity',
         'code': '''
        if ahead_cm < OBSTACLE_CM:
            add_blocked(next_pos)
            print("Obstacle at", next_pos, "! Rerouting...")
            path = compute_bfs_path(current_position, destination)
            print("New path:", path)
            break      # Lesson 5-6 keeps going instead
        else:
            track_to_intersection()
            current_position = next_pos
            print("Drove to", current_position)
    print("All known obstacles:", BLOCKED)
''',
         'code_size': 21},

        {'kind': 'check',
         'question': 'Nobody tells the planner that there\'s a new box. Why does its next path go around it?',
         'options': ['`get_neighbors()` reads `BLOCKED` every time it is called, and `add_blocked()` changed that list',
                     'The planner looks at the rangefinder',
                     '`add_blocked()` also plans a path',
                     'It was lucky'],
         'answer': 0,
         'explanation': 'The planner only reads the list. It can\'t tell whether you typed an '
                        'intersection in or the robot found it.'},

        {'kind': 'cards',
         'cards': [
             ('Cars', 'Parking sensors',
              'The beeping in a car\'s bumper is this sensor. It beeps faster as the echo comes back '
              'sooner.'),
             ('Space', 'Mars rovers',
              'A rover looks at the ground ahead, and plans a new way around rocks that it can\'t '
              'cross.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why does the robot turn before it looks?',
             'Which two lines let the robot get around a box?',
             'Why doesn\'t `add_blocked()` need `global`?',
         ],
         'next': 'the robot doesn\'t stop after one box. It goes on until it arrives.',
         'notes': 'Answers: 1. So that the reading is about the next step on its path. 2. '
                  'add_blocked(next_pos), and then compute_bfs_path(current_position, destination). 3. '
                  'It changes the list. It doesn\'t store a new one under the name. Exit ticket: "The '
                  'robot is at (1, 2), and the next step is (1, 3). It reads 9 cm. What goes on the '
                  'list, and where does the new path start?" (1, 3), and (1, 2). The finished section '
                  'of robot.py is in the page\'s teacher mode.'},
    ],
}
