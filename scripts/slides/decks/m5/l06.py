"""Module 5, Lesson 5-6 · Remembering Obstacles Between Runs.

One slide per discussion question, then one with the answer.
Grids: scripts/figures/stills/m5c.js.
"""

FIG = './decks/m5/fig/'


BOARD = (0, 0, 0.365, 1)      # only the grid of a wide still


def qa(title, points, figure=None, notes=None, crop=None):
    s = {'kind': 'bullets', 'title': title, 'tag': 'Discuss', 'bullets': points, 'size': 30, 'notes': notes}
    if figure:
        s.update(figure=FIG + figure, split=0.5)
    if crop:
        s['crop'] = crop
    return s


DECK = {
    'module': 5, 'lesson': 6,
    'doc': 'module-05-pathfinding/lesson-06-building-experience',
    'title': 'Remembering Obstacles Between Runs',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write a loop that plans again until the robot arrives',
             'Start a run with the boxes that the last run found',
             'Show with numbers that the second run is better, and say why',
         ],
         'notes': '50 to 60 minutes, with robots. The loop is the hard part.'},

        {'kind': 'bullets', 'title': 'Today the robot keeps going',
         'bullets': [
             'In the last lesson the robot planned around **one** box, and then it stopped',
             'Today it keeps going until it **arrives**, no matter how many boxes it meets',
             'And the next run starts with everything this one found',
         ],
         'size': 30},

        # --- Keep going until you arrive ---
        {'kind': 'bullets', 'title': 'Three hidden boxes', 'tag': 'Try it',
         'bullets': [
             'The robot can\'t see this map',
             'It wants to get to D',
             '**Predict:** how often will it change its plan?',
         ],
         'figure': FIG + 's5-6-start.svg', 'split': 0.5, 'size': 30,
         'notes': '10 minutes for this and the four questions. On the lesson page this is an animation: '
                  'press Run and count. Let students run it before you say anything about memory.'},

        {'kind': 'figure', 'title': 'Run 1: it changes its plan three times', 'tag': 'Try it',
         'figure': FIG + 's5-6-run1.svg',
         'caption': 'It meets (2, 0), then (3, 1), then (2, 2), and has to go back a step'},

        qa('Question 1 of 4', ['When does the robot plan a **new** path?', 'When does it **stop** planning?'],
           's5-6-run1.svg', crop=BOARD),
        qa('Answer 1 of 4', ['Every time it finds a box, from the place where it\'s standing',
                             'It stops when it has driven a **whole path** without finding one'],
           's5-6-run1.svg', crop=BOARD),

        {'kind': 'figure', 'title': 'Question 2 of 4: what was different in Run 2?', 'tag': 'Discuss',
         'figure': FIG + 's5-6-run2.svg',
         'caption': 'Run 2, started with the list from Run 1. What was different? What was the same?',
         'notes': 'In the animation, press Run again with this list when Run 1 has arrived. Run 1 took 8 '
                  'steps and 3 reroutes.'},
        qa('Answer 2 of 4', ['**Different:** the list. It started with three intersections in it, so the '
                             'first path already went around them',
                             '**The same:** the program'], 's5-6-run2.svg', crop=BOARD),

        qa('Question 3 of 4', ['Close the robot in with boxes', 'What will it do?'], 's5-6-closed-start.svg',
           'In the animation, press Start over, empty list, and put boxes on (1, 0) and (0, 1).'),
        {'kind': 'figure', 'title': 'Answer 3 of 4', 'tag': 'Discuss',
         'figure': FIG + 's5-6-closed.svg',
         'caption': 'It says "No path" and stops. The list goes around all the ways out.'},

        qa('Question 4 of 4', ['Run it again with the list', 'But one box has **moved**, from (3,\u00a01) to '
                               '(1,\u00a01)', 'What does the robot get wrong?'], 's5-6-moved-start.svg',
           'The gray squares are on the robot\'s list. The brown box is really there, and it isn\'t on the '
           'list. In the animation, press Run again with this list, and click the grid to move a box '
           'before you press Run.'),
        qa('Answer 4 of 4', ['It still goes around the **old** place, because that\'s on its list',
                             'It doesn\'t know about the **new** place until it sees the box there'],
           's5-6-moved.svg',
           'This is worth a minute. The list is only as good as the last time somebody looked. Real '
           'robots have to forget, too.'),

        # --- Activity 1 ---
        {'kind': 'code', 'title': 'Paste this at the end of the OBSTACLES section', 'tag': 'Activity',
         'code': '''
# --- Lesson 5-6: re-plan until you arrive ---
# navigate_with_detection() is the 5-5 loop inside a while:
# plan, follow, and if something got in the way, plan again
# from here, until a whole path is driven with no reroute. It
# hands back position and heading, as drive_path() does, plus
# the step and reroute counts. Memory between runs is the
# BLOCKED line at the top: you type in what the last run found.

def navigate_with_detection(current_position, current_heading,
                            destination, rangefinder, obstacle_cm):
    """Drive from current_position (facing current_heading) to destination,
    re-planning around every obstacle the rangefinder finds;
    return (current_position, current_heading, step_count, reroute_count)."""
''',
         'code_size': 18,
         'notes': 'Students copy it from the lesson page. The outline of the function is on the next '
                  'slide.'},

        {'kind': 'code', 'title': 'The outline of the function', 'tag': 'Activity',
         'code': '''
    # step_count = 0 ; reroute_count = 0
    # arrived = False
    # while not arrived:
    #     plan from current_position; print the path
    #     if the path is empty, and you are not at the
    #         destination: say "No path"; return the four
    #     rerouted = False
    #     for each next_pos in path:          -- Lesson 5-5
    #         face it
    #         look ahead with rangefinder.distance()
    #         if closer than obstacle_cm:
    #             add_blocked(next_pos); count the reroute
    #             rerouted = True ; break
    #         else:
    #             arrive; current_position = next_pos; count the step
    #     if not rerouted: arrived = True
    # return current_position, current_heading, step_count, reroute_count
    pass
''',
         'code_size': 16,
         'notes': 'Trace it once on the board with one box: the for loop breaks, rerouted is True, and '
                  'the while loop plans again from the new place.'},

        {'kind': 'bullets', 'title': 'Step 1 · Write the loop', 'tag': 'Activity',
         'bullets': [
             'The inner `for` loop is yours from Lesson 5-5',
             'Around it goes a `while` loop',
             'Use the pretend sensor for now: `simulate_rangefinder(next_pos)`',
         ],
         'callout': 'Plan, follow the path, and if something was in the way, **do it again from here**',
         'tone': 'teal', 'size': 30},

        {'kind': 'bullets', 'title': 'Step 1 · How did the for loop end?', 'tag': 'Activity',
         'bullets': [
             '`rerouted` remembers it',
             ['`False` before the loop',
              'You set it to `True` when you find a box',
              'Still `False` afterwards? The robot drove the whole path'],
             'Why check for "No path"?',
             ['A robot that\'s closed in would do nothing, and then believe that it had arrived'],
         ],
         'size': 28},

        {'kind': 'steps', 'title': 'Step 2 · Write test_navigate()',
         'steps': [
             'Set the position to `(0, 0)`, the heading to `0` and the destination to `(3, 3)`',
             'Print the planned path, and wait for the button',
             'Call your function, and keep all **four** things it hands back',
             'Print where the robot is and which way it faces, the steps and reroutes, and '
             '`"All known obstacles:"` with `BLOCKED`',
         ],
         'size': 23,
         'notes': 'The call is on the next slide.'},

        {'kind': 'code', 'title': 'Step 2 · Keep all four', 'tag': 'Activity',
         'lead': 'Position, heading, steps and reroutes. This is the call:',
         'code': '''
position, heading, steps, reroutes = navigate_with_detection(
    position, heading, destination, rangefinder, OBSTACLE_CM
)
''',
         'code_size': 24},

        {'kind': 'bullets', 'title': 'Step 2 · A dry run', 'tag': 'Activity',
         'bullets': [
             '`SIMULATED_OBSTACLES` is still `[(2, 0), (2, 2)]`',
             '**Predict:** how many steps? How many reroutes?',
             'Then run it on an **empty** grid',
         ],
         'figure': FIG + 's5-6-dry-start.svg', 'split': 0.5, 'size': 28,
         'notes': 'Students set the same two boxes in the animation and predict before they press Run.'},

        {'kind': 'figure', 'title': 'Step 2 · Check your dry run', 'tag': 'Activity',
         'figure': FIG + 's5-6-dry-end.svg',
         'caption': '**Success:** your robot does what the animation does',
         'notes': 'Only one reroute: the new path never goes near (2, 2), so that box isn\'t on the '
                  'list. The students\' printout also has the lines that their own driving functions '
                  'print.'},

        {'kind': 'bullets', 'title': 'Step 2 · If it goes wrong', 'tag': 'Activity',
         'bullets': [
             '**It stops at the first box**',
             ['The `break` left the `for` loop, but the `while` loop ended too',
              'Check where you set `arrived`'],
             '**It plans the same path forever**',
             ['The box isn\'t getting into `BLOCKED`'],
         ],
         'size': 28},

        {'kind': 'steps', 'title': 'Step 3 · Real boxes',
         'steps': [
             'Change the look-ahead line back to `rangefinder.distance()`',
             'Put two boxes on the printed path',
             'Run it',
         ],
         'size': 26,
         'callout': '**Keep the last line it prints**',
         'tone': 'orange',
         'notes': 'Set up the boxes so that Run 1 has two or three reroutes. Then Run 2 is clearly '
                  'better.'},

        {'kind': 'code', 'title': 'Check your function: plan, or say "No path"', 'tag': 'Activity',
         'code': '''
def navigate_with_detection(current_position, current_heading,
                            destination, rangefinder, obstacle_cm):
    """Drive from current_position (facing current_heading) to destination,
    re-planning around every obstacle the rangefinder finds;
    return (current_position, current_heading, step_count, reroute_count)."""
    step_count = 0
    reroute_count = 0

    arrived = False
    while not arrived:
        path = compute_bfs_path(current_position, destination)
        print("  Path from", current_position, ":", path)

        if len(path) == 0 and current_position != destination:
            print("No path to", destination, "!")
            return current_position, current_heading, step_count, reroute_count
''',
         'code_size': 17,
         'notes': 'Show this and the next two slides after their robots arrive. Class versions: with a '
                  'Navigator, this function can be one of its methods. self.position and self.heading '
                  'take the place of the first two parameters, and it returns only the two counts.'},

        {'kind': 'code', 'title': 'Check your function: follow the path', 'tag': 'Activity',
         'code': '''
        rerouted = False
        for next_pos in path:
            desired_heading = get_desired_heading(current_position, next_pos)
            current_heading = turn_to(current_heading, desired_heading)

            ahead_cm = rangefinder.distance()          # look before driving
            if ahead_cm < obstacle_cm:
                add_blocked(next_pos)
                print("  OBSTACLE at", next_pos, "! Rerouting...")
                reroute_count = reroute_count + 1
                rerouted = True
                break
            else:
                track_to_intersection()
                current_position = next_pos
                step_count = step_count + 1
''',
         'code_size': 18},

        {'kind': 'code', 'title': 'Check your function: arrived?', 'tag': 'Activity',
         'lead': 'After the `for` loop, still inside the `while` loop. Then the `return`, after both loops:',
         'code': '''
        if not rerouted:
            arrived = True

    return current_position, current_heading, step_count, reroute_count
''',
         'code_size': 22},

        {'kind': 'check',
         'question': 'Why does the function hand back the position and the heading?',
         'options': ['So the next trip can be planned from where the robot really is',
                     'Python needs at least two return values',
                     'To set them back to (0, 0) and 0',
                     'Only so they can be printed'],
         'answer': 0,
         'explanation': 'They\'re the function\'s own variables. If nobody keeps them, the rest of the '
                        'program still thinks the robot is at the start.'},

        # --- Activity 2 ---
        {'kind': 'bullets', 'title': 'Give the next run a memory', 'tag': 'Activity',
         'bullets': [
             'When a program ends, its variables are **gone**',
             'So the robot can\'t remember, but **you** can',
             'Your test printed what it found',
         ],
         'size': 32,
         'notes': 'Typing the list is on purpose. The student is the one who carries the information, so '
                  'it\'s easy to see that nothing else changed.'},

        {'kind': 'code', 'title': 'Type the list into the BLOCKED line', 'tag': 'Activity',
         'lead': 'Run 1 printed `All known obstacles: [(2, 0), (3, 1), (2, 2)]`. So at the top of the program:',
         'code': '''
BLOCKED = [(2, 0), (3, 1), (2, 2)]      # what Run 1 discovered
''',
         'code_size': 24,
         'callout': 'Leave the boxes where they are, and run it again',
         'tone': 'teal',
         'notes': 'Students type in their own list. Class versions: with a BFS object, type the list in '
                  'as planner.blocked = [...] under planner = BFS(), and print planner.blocked at the '
                  'end.'},

        {'kind': 'table', 'title': 'Fill this in', 'tag': 'Activity',
         'headers': ['', 'Run 1', 'Run 2'],
         'widths': [5, 2.5, 2.5], 'row_h': 0.75, 'size': 24,
         'rows': [
             ['Blocked intersections at the start', '0', ''],
             ['Reroutes', '', ''],
             ['Steps', '', ''],
         ],
         'callout': '**Success:** Run 2 has fewer reroutes. Which line of the **program** made it better?',
         'tone': 'orange',
         'notes': 'Ask for the numbers. "It seemed faster" isn\'t enough.'},

        {'kind': 'bullets', 'title': 'Which line made it better?', 'tag': 'Activity',
         'bullets': [
             '**None.** Only the list changed',
             'It\'s the same program with better information',
         ],
         'size': 34},

        {'kind': 'check',
         'question': 'Run 1 took 12 steps and 3 reroutes. Run 2 took 8 steps and none. Why?',
         'options': ['The battery was fuller',
                     'Run 2 already knew where the boxes were, so its first path went around them',
                     'The robot found a better way to search',
                     'It was luck'],
         'answer': 1,
         'explanation': 'The search is the same. It started with more information.'},

        {'kind': 'check',
         'question': 'Run 1 prints [(1, 2), (2, 2)]. What has to happen before Run 2 knows about them?',
         'options': ['Nothing. The robot remembers',
                     'Someone types the list into the `BLOCKED` line',
                     'Run 2 has to drive the same route',
                     '`compute_bfs_path()` has to change'],
         'answer': 1,
         'explanation': 'Variables are gone when a program ends. A bigger robot would save the list '
                        'itself, but it would be the same list.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'Traffic reports',
              'One driver gets stuck, and the app sends everyone behind them another way. It has the '
              'same planner and better information.'),
             ('Home', 'Robot vacuums',
              'The first time around, a vacuum bumps into everything. After that it has a map of your '
              'rooms.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What does the `rerouted` variable tell the `while` loop?',
             'What changed between Run 1 and Run 2?',
             'How do you know that Run 2 was better?',
         ],
         'next': 'the capstone, with four stops, hidden boxes and two runs',
         'notes': 'Answers: 1. Whether the robot drove the whole path. If it did, the robot has arrived. '
                  '2. Only the list at the top. 3. Count the steps and the reroutes. Exit ticket: "Run '
                  '1 had 3 reroutes and Run 2 had none. Your friend says the robot got smarter. What do '
                  'you say?" It has the same program. It started with better information. The finished '
                  'section of robot.py is in the page\'s teacher mode.'},
    ],
}
