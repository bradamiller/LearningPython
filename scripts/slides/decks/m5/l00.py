DECK = {
    'module': 5, 'lesson': 0,
    'doc': 'module-05-pathfinding/lesson-00-overview',
    'title': 'Planning Around Obstacles',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Describe what the robot will do by the end of Module 5',
             'Explain why the Module 4 planner can\'t get around a blocked intersection',
             'Name the module\'s three new pieces (a map of the grid, a planner that searches '
             'it, obstacle detection) and what each does',
             'Explain what it means to swap one planner for another without changing the rest '
             'of the program',
         ],
         'notes': '15 to 20 minutes, no coding yet. Keep it to the destination and the three '
                  'pieces. Do not say how the planner searches: students work it out in Lessons '
                  '5-1 and 5-2. The figure uses a different grid from Lesson 5-1\'s detour '
                  'activity, so it does not give that answer away. If students ask how the robot '
                  'finds the way around: "Lessons 5-1 and 5-2, with a pencil, before any code."'},

        {'kind': 'bullets', 'title': 'Module 4\'s one blind spot',
         'bullets': [
             'Module 4\'s robot plans its own routes',
             'Always the same way: **across, then up**',
             'It assumes **nothing is ever in the way**',
             'A box on its route? It drives straight at it',
         ],
         'callout': 'This module teaches it to go around',
         'tone': 'orange'},

        {'kind': 'figure', 'title': 'One box, two planners',
         'figure': '/img/lesson-m5-00/blocked-route-xy.svg',
         'caption': 'Module 4\'s planner has one route and it\'s blocked; this module\'s planner '
                    'finds a way around.',
         'notes': 'The box is at (2, 0). Manhattan goes across first and runs into it. The way '
                  'around is still 5 steps, the same as if the box were not there.'},

        {'kind': 'bullets', 'title': 'Where this module ends up',
         'bullets': [
             'Visit **several destinations** on a grid with obstacles',
             'Plan around the obstacles it knows about',
             'Spot new ones with the **rangefinder**, and re-plan',
             'Do better on its **second run**',
         ],
         'callout': 'The last required module: everything you\'ve built works together',
         'tone': 'teal',
         'notes': 'The rangefinder spots new boxes while the robot drives, and it re-plans on the '
                  'spot. The second run does better because it remembers what the first run '
                  'found.'},

        {'kind': 'cards', 'title': 'The map, the planner and the rangefinder',
         'height': 3.6,
         'cards': [
             ('Map', 'The grid as a graph',
              'Every intersection, what it connects to, and what\'s blocked.'),
             ('Planner', 'Breadth-first search',
              'A shortest route around every blocked intersection.'),
             ('Senses', 'Obstacle detection',
              'The rangefinder checks ahead; anything there goes on the map, and the robot '
              'plans again.'),
         ],
         'notes': 'Each piece gets its own section of robot.py: GRID GRAPH, BFS PLANNER and '
                  'OBSTACLES. The driving does not change: the NAVIGATOR section from Module 4 '
                  'comes across untouched. Like Manhattan, the new planner is tested on screen '
                  'before it drives anything.'},

        {'kind': 'bullets', 'title': 'Replacing the planner',
         'bullets': [
             'Both planners answer **the same request**',
             'Start and destination in; a list of intersections out',
             'The navigator doesn\'t care which planner made the list',
             'Swap it in by **changing one name**',
         ],
         'callout': 'The blocked route now goes around the box',
         'tone': 'teal',
         'notes': 'Once the new planner passes its tests, it replaces Manhattan by changing one '
                  'name, and the route that ran into the box goes around it. This is the payoff of four modules of reusable code, and of the decomposition '
                  'in Lesson 4-0: what passes between planner and driver was decided before '
                  'either was written, so either side can be replaced without touching the '
                  'other. Come back to the figure '
                  'in Lesson 5-6, when the swap happens on screen; from Lesson 5-7 the robot '
                  'drives it.'},

        {'kind': 'figure', 'title': 'One driver, any planner',
         'figure': '/img/lesson-m5-00/planner-and-driver-v2.svg',
         'caption': 'Any planner that hands the driver a list of intersections fits the Planner '
                    'slot. The driver never changes.',
         'notes': 'Point to the arrow: the list of intersections is the only thing the driver '
                  'sees. Manhattan already fills the slot. BFS is the planner this module builds. '
                  'Dijkstra is the optional Module 6, which fills the same slot a third time.'},

        {'kind': 'check',
         'question': 'Both planners take a position and a destination and return a list of '
                     'intersections. Why does that matter?',
         'options': ['It means they always return the same route',
                     'The code that drives the route works with either one, so swapping planners '
                     'changes one name, not the whole program',
                     'It means the new planner is just as fast as Manhattan',
                     'It means you can delete the Manhattan planner'],
         'answer': 1,
         'explanation': 'Everything that uses the list, the navigator, the tests and the main '
                        'program, works with either planner. Only the name changes.'},

        {'kind': 'table',
         'title': 'Lessons in this module (1 of 2)',
         'headers': ['Lesson', 'What happens'],
         'widths': [3.6, 7.8],
         'size': 20,
         'rows': [['**5-1** Finding a Way Around',
                   'Find a way around by eye; the steps to D are all a plan needs. No code.'],
                  ['**5-2** Finding the Path',
                   'Write the path down; how a computer numbers the grid. No code.'],
                  ['**5-3** Pencil to Program',
                   'The numbers in a dictionary; the neighbors from get_neighbors(). GRID GRAPH opens.'],
                  ['**5-4** Pathfinding Functions', 'A shared blocked list; BFS PLANNER opens'],
                  ['**5-5** compute_bfs_path()', 'The pencil method, line for line, in Python']]},

        {'kind': 'table',
         'title': 'Lessons in this module (2 of 2)',
         'headers': ['Lesson', 'What happens'],
         'widths': [3.6, 7.8],
         'size': 20,
         'rows': [['**5-6** Testing and Swapping',
                   'Test any planner on screen; swap by changing one name'],
                  ['**5-7** Obstacle Detection',
                   'Look before each block, and plan again. OBSTACLES opens.'],
                  ['**5-8** Remembering Obstacles Between Runs',
                   'Re-plan until arrival; start Run 2 knowing what Run 1 found'],
                  ['**5-9** Capstone Project',
                   'Several destinations, obstacles avoided, a better second run']],
         'notes': 'Materials: the 4 x 4 grid, and from Lesson 5-7 a few flat, firm boxes the '
                  'rangefinder can see. Lessons 5-1 to 5-6 never put a robot on the floor. Pacing: '
                  'about four weeks; the course is complete at the end of this module.'},

        {'kind': 'wrapup',
         'questions': [
             'What will the robot do by the end of the module?',
             'Why can\'t the Module 4 planner handle a box on its route?',
             'What are the three new pieces?',
         ],
         'next': 'see the grid as a graph, and find a way around by hand',
         'notes': 'Answers: visit several destinations, plan around known obstacles, find new '
                  'ones while driving, and improve on its second run. It always plans across then '
                  'up, and has no idea anything is blocked. A map of the grid, a planner that '
                  'searches it, and detection with the rangefinder.'},
    ],
}
