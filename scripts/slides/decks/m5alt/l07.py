DECK = {
    'module': 5, 'lesson': 7,
    'key': 'alt5-7',
    'doc': 'experimental/module-05-alt/lesson-07-capstone-project',
    'title': 'Capstone Project',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Integrate the BFS planner, Module 4\'s driving toolkit and rangefinder detection into **one program**',
             'Visit four or more destinations while detecting and avoiding obstacles',
             'Start a run from the obstacles a previous run discovered, and report what this one found',
             'Demonstrate learning: Run 2 outperforms Run 1, **with numbers** to prove it',
             'Debug integration issues: parts that work alone but not together',
         ],
         'notes': 'Multi-day: for 50-minute periods this spans 2 to 3 days (assembly and simulation, '
                  'robot testing, demos). This is the module\'s graduation project.'},

        {'kind': 'bullets', 'title': 'Every piece, one system',
         'bullets': [
             'The robot visits **several destinations**, plans with BFS, senses obstacles, and '
             'reroutes on the fly',
             'It starts the next run knowing what this one found',
             'You won\'t write much new code',
         ],
         'callout': 'The challenge is **integration**: making working parts work together',
         'tone': 'teal',
         'notes': 'That is exactly what real software engineers do. Students underestimate how hard '
                  'connecting working parts is. Say so up front.'},

        {'kind': 'bullets', 'title': 'The project',
         'lead': 'Your robot is an **autonomous delivery vehicle**. It visits four or more '
                 'destinations in order. For each leg:',
         'lead_h': 1.05,
         'bullets': [
             'plan a path',
             'drive it while watching for obstacles',
             'reroute whenever the rangefinder finds one',
         ],
         'callout': 'Everything you need is in `robot.py`. Today you **connect** it.',
         'tone': 'teal',
         'notes': 'Where each piece came from: the planner (Lessons 5-2 and 5-3) and its tests '
                  '(5-4), detection (5-5), the drive-until-you-arrive function and carrying '
                  'knowledge between runs (5-6).'},

        {'kind': 'bullets', 'title': 'Two runs',
         'bullets': [
             '**Run 1**: empty blocked list. Discovers obstacles the hard way and prints what it found',
             '**Run 2**: that list typed in. Plans around them and reroutes less',
         ],
         'callout': 'The drop in steps between runs **is** the learning',
         'tone': 'green'},

        {'kind': 'check',
         'question': 'What is the main challenge of the capstone?',
         'options': ['Inventing a new pathfinding algorithm',
                     'Integrating components you already built so they work together as one system',
                     'Building a new robot from parts',
                     'Rewriting BFS from scratch'],
         'answer': 1,
         'explanation': 'Every component already exists and was tested in earlier lessons. The '
                        'capstone is about connecting them correctly: integration, not new algorithms.'},

        {'kind': 'code', 'title': 'Add to robot.py: this lesson\'s skeleton',
         'lead': 'At the end of OBSTACLES, above `RUN`. Nothing new is defined: one setting, a '
                 'paper test, and the project itself.',
         'lead_h': 1.25,
         'code': '# --- Lesson 5-7: capstone, the delivery run ---\n'
                 '# The module project: visit CAPSTONE_DESTINATIONS in order,\n'
                 '# each leg with navigate_with_detection(), starting from what\n'
                 '# the last run found (typed into BLOCKED) and printing what\n'
                 '# this run found for the next one. Nothing new is defined; the\n'
                 '# sections above did the work, and this test connects them.\n'
                 'CAPSTONE_DESTINATIONS = [(1, 3), (3, 3), (3, 0), (0, 0)]\n'
                 '\n'
                 'def test_capstone_paper():\n'
                 '    # no robot: from (0, 0), with BLOCKED as typed in at\n'
                 '    # the top, plan each leg with the BFS planner, print it\n'
                 '    # with its step count, and move position on to that\n'
                 '    # destination for the next leg\n'
                 '    pass',
         'code_size': 16,
         'notes': 'The name is CAPSTONE_DESTINATIONS because Module 4\'s test_delivery() still '
                  'reads DELIVERY_STOPS, and a finished section is not edited '
                  'from another one. test_capstone() is the rest of the skeleton, on the next slide. '
                  'The paper test prints every leg\'s path without moving the robot.'},

        {'kind': 'code', 'title': 'The project is a test: test_capstone()',
         'lead': 'Like every program in this course, a test function. The outline is the whole '
                 'program:',
         'lead_h': 0.95,
         'code': 'def test_capstone():\n'
                 '    # BLOCKED at the top: empty on Run 1, last run\'s list on Run 2\n'
                 '    # 1. position (0, 0), heading 0; both totals at 0\n'
                 '    # 2. print the plan for leg 1; wait for the button\n'
                 '    # 3. for each destination, with its leg number:\n'
                 '    #        navigate_with_detection() -- plan, follow,\n'
                 '    #        re-plan until arrived (Lesson 5-6)\n'
                 '    #        ... keeping position and heading up to date\n'
                 '    #        add its steps and reroutes to the totals\n'
                 '    # 4. print the blocked list -- what you type in next run\n'
                 '    # 5. print the totals: steps, reroutes\n'
                 '    pass',
         'code_size': 17},

        {'kind': 'bullets', 'title': 'The blocked list is the thread',
         'bullets': [
             'You **type** last run\'s list into the `BLOCKED` line',
             'The planner **reads** it on every call',
             'Detection **adds** to it with `add_blocked()`',
             'Step 4 **prints** it for the next run',
         ],
         'callout': 'The planner reads only `BLOCKED`: it never knows whether an entry came from you or the rangefinder.',
         'tone': 'teal',
         'notes': 'Class track: type last run\'s list in as planner.blocked = [...] under planner = '
                  'BFS(), and print planner.blocked at the end.'},

        {'kind': 'figure', 'title': 'One list, leg by leg',
         'figure': '/img/lesson-m5-09/capstone-thread-xy-v3.svg',
         'caption': 'The dry run with `SIMULATED_OBSTACLES = [(1, 0), (2, 2), (3, 1)]`. One list '
                    'grows across the run and starts the next.',
         'notes': 'Left: the robot at home, the four destinations numbered in order, and the three '
                  'pretend obstacles. Right: leg 1 adds (1, 0); leg 3 adds (3, 1) and (2, 2). Run 1 '
                  'totals 20 steps and 3 reroutes and prints the list; Run 2 starts with all three '
                  'and takes 18 steps with 0 reroutes. Useful numbers to have when a team\'s dry run '
                  'looks off.'},

        {'kind': 'check',
         'question': 'What single data structure connects the start of the run, pathfinding, '
                     'detection, and what you carry into the next run?',
         'options': ['The distance dictionary',
                     'The blocked list: filled at the start, planned from, added to on detection, then printed',
                     'The to_visit list',
                     'The heading number'],
         'answer': 1,
         'explanation': '`BLOCKED` flows through every stage: start, planner, detection, the next run. '
                        'If it doesn\'t flow correctly, the whole system breaks.'},

        {'kind': 'code', 'title': 'The destination loop',
         'lead': '`navigate_with_detection()` handles one trip. The new loop calls it **once per '
                 'destination**, feeding each trip\'s end pose into the next:',
         'lead_h': 1.25,
         'code': '        position, heading, steps, reroutes = navigate_with_detection(\n'
                 '            position, heading, dest, rangefinder, OBSTACLE_CM\n'
                 '        )',
         'code_size': 20,
         'callout': 'The call from your Lesson 5-6 test, with the leg\'s `dest`',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Two details that are easy to get wrong',
         'bullets': [
             '**Assign the pose** (`position`, `heading`) from the return value',
             ['Forget it, and leg 2 plans from (0, 0)'],
             'Print only the **first** leg before the button',
             ['Later legs start wherever the robot actually ends up'],
         ],
         'size': 26,
         'notes': 'Forget the position, heading, ... = part and leg 2 plans from (0, 0) while the '
                  'robot sits somewhere else. Later legs are also planned around obstacles it '
                  'hasn\'t found yet. Class track: with the Navigator class there is no position, heading line to get '
                  'wrong. navigate_with_detection() is a method that updates navigator.position '
                  'and navigator.heading itself and returns the two counts. With the BFS class, the '
                  'planner calls are planner.compute_path() and planner.add_blocked(), you type last '
                  'run\'s list in as planner.blocked = [...] under planner = BFS(), and the list '
                  'printed at the end is planner.blocked.'},

        {'kind': 'check',
         'question': 'Why can the program print the plan for leg 1 before the button, but not for '
                     'legs 2 to 4?',
         'options': ['`compute_bfs_path` only works once per program',
                     'Later legs depend on where leg 1 ends and what it finds on the way: neither is known yet',
                     'Printing more than one path would overflow the screen',
                     'The button only allows one print'],
         'answer': 1,
         'explanation': 'Each leg is planned when it starts, from the robot\'s real position and the '
                        'current `BLOCKED` list. Only leg 1\'s inputs are known before the robot '
                        'moves.'},

        {'kind': 'check',
         'question': 'A team\'s robot drives leg 1 correctly, then on leg 2 turns the wrong way and '
                     'tracks off the grid. The most likely cause?',
         'options': ['The rangefinder threshold is too low',
                     'They didn\'t assign the returned `position` and `heading`, so leg 2 was planned from the start',
                     'BFS found a non-shortest path',
                     'The destinations list is too long'],
         'answer': 1,
         'explanation': 'If `position` and `heading` aren\'t updated from the return value, the '
                        'planner thinks the robot is still at (0, 0) facing north. Its path is right '
                        'for that spot and wrong for where the robot is.'},

        {'kind': 'steps', 'title': 'Activity · Test in three levels',
         'lead': 'Do **not** jump straight to the full run. One test on the run line at a time:',
         'lead_h': 0.65,
         'steps': [
             '**Planner alone.** `test_capstone_paper()`: four paths and step counts. Then type a '
             'pretend list into `BLOCKED`',
             '**Dry run.** `test_capstone()`, simulated sensor, `SIMULATED_OBSTACLES = [(1, 0), (2, 2), '
             '(3, 1)]`, no obstacles. Does the list grow?',
             '**The real thing.** Real sensor, obstacles. Run 1 with `BLOCKED = []`, then Run 2 '
             'with the printed list typed into the `BLOCKED` line',
         ],
         'size': 20,
         'notes': 'If something breaks in the full run, you won\'t know which piece. Level 1 is Module '
                  '4\'s on-screen run on today\'s destinations with the BFS planner; with nothing '
                  'blocked the four legs are 4, 2, 3 and 3 steps (the page has that in a closed '
                  'reveal). Level 2: the simulated sensor goes in navigate_with_detection()\'s '
                  'look-ahead line (Lesson 5-6, step 1); verify paths compute, pretend obstacles '
                  'register, and the list printed at the end is the one to start the next run with. '
                  'Insist everyone gets the dry run working before an obstacle touches the grid: logic '
                  'first, hardware second. Level 1 runs with no robot; in level 2 the blocked list '
                  'should grow across all four legs; level 3 puts rangefinder.distance() back.'},

        {'kind': 'bullets', 'title': 'Watch for the classic integration bugs',
         'bullets': [
             'The blocked list **reset** between legs',
             ['One `BLOCKED` serves the whole run: never set it back to `[]` between legs'],
             '`position` and `heading` **not assigned** from the return value',
             'A destination that is itself in `BLOCKED`',
             ['`[]` comes back: the leg is skipped with "No path"'],
         ],
         'size': 26,
         'callout': 'Check these first when working parts don\'t cooperate',
         'tone': 'orange',
         'notes': 'One BLOCKED serves the whole run.'},

        {'kind': 'check',
         'question': 'Which is a classic capstone integration bug to watch for?',
         'options': ['Using too few comments',
                     'Resetting the blocked list between destinations, so the robot forgets obstacles mid-run',
                     'Naming the robot',
                     'Printing the path'],
         'answer': 1,
         'explanation': '`BLOCKED` must persist across all destinations in a run. Clearing it each '
                        'leg throws away everything learned so far. (Also common: not assigning '
                        '`position` and `heading` from the return value.)',
         'notes': 'Answer: B. test_capstone() is the graded work, and there is no student reveal '
                  'for it; the teacher copy of the solution is for unsticking a team, not a handout.'},

        {'kind': 'table', 'title': 'The rubric',
         'lead': 'You\'re graded on the integrated system, component by component:',
         'lead_h': 0.7,
         'headers': ['Category', 'Points', 'What it takes'],
         'widths': [2.6, 1.1, 6.3],
         'rows': [
             ['BFS pathfinding', '10', 'Correct shortest paths; the Lesson 5-4 tests pass'],
             ['Driving integration', '10', 'Robot physically drives the computed paths, leg after leg'],
             ['Obstacle detection', '10', 'Rangefinder detects and `add_blocked()` adds to `BLOCKED`'],
             ['Re-planning', '10', 'Reroutes correctly around discovered obstacles'],
             ['Experience', '10', 'Run 1 prints what it found; Run 2 starts from that list'],
             ['Demonstration', '5', 'Run 1 discovers & reroutes; Run 2 avoids known obstacles'],
             ['Code quality', '5', 'Readable, uses functions, meaningful comments'],
         ],
         'size': 20,
         'notes': 'Use the rubric as a self-assessment checklist: each row maps to a lesson. '
                  'Students who did the class extensions run the capstone with their Navigator and '
                  'BFS objects; nothing in the rubric changes.'},

        {'kind': 'bullets', 'title': 'The demo, and finished early?',
         'lead': 'Run twice and have your numbers ready:',
         'lead_h': 0.6,
         'bullets': [
             '"Run 1 took X steps with Y reroutes; Run 2 took A steps with B reroutes."',
             '**Finished early?** Try an extension:',
             ['visit the nearest destination next',
              'obstacle expiration',
              'a `print_grid()` map after each leg',
              'a `Navigator` object that owns the pose (class track)'],
         ],
         'size': 24,
         'notes': 'Extensions in full: obstacle expiration re-checks old obstacles after a few runs; '
                  'the print_grid() map shows the rings; the Navigator object owns position and '
                  'heading, for students who did the class extensions. At the demo, ask why Run 2 is better and listen for "better data," not "the robot '
                  'is smarter." With a Navigator object the destination loop has nothing to pass '
                  'back and forth.'},

        {'kind': 'check',
         'question': 'In the demo, what evidence shows the robot "learned"?',
         'options': ['It drives faster',
                     'Run 2 has fewer reroutes and/or steps, because it started out knowing the obstacles',
                     'It makes a sound at each intersection',
                     'Run 2 visits fewer destinations'],
         'answer': 1,
         'explanation': 'The measured improvement from Run 1 to Run 2 (fewer reroutes and steps) is '
                        'the evidence. Same algorithm, better data to start from.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Robotics', 'SLAM', 'Real robots build and reuse maps of their surroundings: the '
                                  'grown-up version of your obstacle memory.'),
             ('Vehicles', 'Self-driving', 'Sense, plan, act, and learn from fleet data: the same '
                                          'loop at massive scale.'),
             ('Engineering', 'System integration', 'Connecting tested components into a reliable '
                                                   'whole is the core of professional software work.'),
         ],
         'notes': 'You\'ve built, in miniature, what real autonomous systems do.'},

        {'kind': 'wrapup',
         'questions': [
             'What connects all the components?',
             'Why test in simulation before the robot?',
             'What proves the robot learned?',
         ],
         'next': 'Module 6 · Dijkstra\'s Algorithm (optional)',
         'notes': 'Answers: the blocked list (filled at the start, planned from, added to on '
                  'detection, printed for the next run); to separate logic bugs from hardware bugs; '
                  'Run 2\'s measured improvement over Run 1. Course wrap-up: take a moment to trace '
                  'the arc. Module 1 Python foundations, Module 2 sensors and functions, Module 3 '
                  'the grid, Module 4 Manhattan pathfinding and turning at intersections, Module 5 '
                  'graphs, BFS, sensing and learning, and one file, robot.py, that grew a section '
                  'at a time from Lesson 2-1. The plan-vs-drive split and the shared planner '
                  'interface are ideas they will meet again in any serious software work. From '
                  '"Hello, World" to an autonomous robot that navigates, senses and learns is a '
                  'real accomplishment. If there is time, Module 6 adds Dijkstra\'s algorithm as a '
                  'third planner behind the same interface.'},
    ],
}
