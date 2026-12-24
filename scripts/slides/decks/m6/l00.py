"""Module 6 overview. Stills: scripts/figures/stills/m6.js."""

FIG = './decks/m6/fig/'

DECK = {
    'module': 6, 'lesson': 0,
    'doc': 'module-06-dijkstra/lesson-00-overview',
    # The page's title is too long for one line at the title slide's size.
    'title': "The Shortest Isn't Always the Fastest",
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say why the path with the fewest steps can be the slower one',
             'Say what stays the same from Module 5',
         ],
         'notes': '10 to 15 minutes. This module is optional and takes one to two weeks. The course is '
                  'complete at the end of Module 5, and nothing later needs this. The grid has to '
                  'change: one segment must really be slow, so that students can time it. The best '
                  'idea so far is tape that winds back and forth between two neighboring '
                  'intersections. Try it on your own grid before you put the module on the '
                  'calendar. Lesson 6-1 says how long it has to be.'},

        {'kind': 'bullets', 'title': 'Fewest steps, or fastest?',
         'bullets': [
             'BFS finds the path with the **fewest steps**',
             'When every block takes the same time, that\'s also the **fastest** path',
             'Look at the tape between (0,\u00a01) and (0,\u00a02). It winds back and forth, so the '
             'robot takes much longer there.',
         ],
         'figure': FIG + 's6-0-road.svg', 'split': 0.55, 'size': 28},

        {'kind': 'bullets', 'title': 'Which robot wins?', 'tag': 'Predict',
         'bullets': [
             'Two robots go from S to D',
             '**Robot A** takes the route with the fewest steps',
             '**Robot B** goes around',
             'Which one wins?',
         ],
         'figure': FIG + 's6-0-race-start.svg', 'split': 0.55, 'size': 30,
         'notes': 'Take a vote before you go on. On the lesson page this is an animation: press Go.'},

        {'kind': 'bullets', 'title': 'Robot B wins',
         'bullets': [
             'Robot B drives **5 steps**. It takes as long as 5 blocks.',
             'Robot A drives **3 steps**. It takes as long as 7 blocks.',
         ],
         'figure': FIG + 's6-0-race-end.svg', 'split': 0.55, 'size': 30,
         'notes': 'The picture shows the moment when Robot B arrives. Here the winding road takes as '
                  'long as 5 ordinary blocks.'},

        {'kind': 'bullets', 'title': 'What this module builds',
         'bullets': [
             'Your BFS planner would choose Robot A\'s route. It counts the winding road as one step, '
             'like any other.',
             'You\'ll build a planner that chooses the **fastest** route',
             'It uses **Dijkstra\'s algorithm** (say "DIKE-struh")',
         ],
         'callout': 'You make it from a copy of your BFS, with two changes',
         'tone': 'teal', 'size': 30,
         'notes': 'Don\'t say what the two changes are. Students find them in Lesson 6-3.'},

        {'kind': 'bullets', 'title': 'What stays the same',
         'bullets': [
             'Almost everything',
             'The new planner takes a **start** and a **destination**, and returns a **list of '
             'intersections**',
             'So your driver and your tests work with it',
             'The wave still starts at the destination',
         ],
         'callout': 'There\'s no new Python in the planner',
         'tone': 'teal', 'size': 30},

        {'kind': 'table', 'title': 'The lessons',
         'headers': ['Lesson', 'What you do'],
         'widths': [5, 7], 'row_h': 0.8, 'size': 22,
         'rows': [
             ['**6-1 · Segments That Cost More**', 'Time the slow road, and turn it into a number'],
             ['**6-2 · Weights in the Graph**',
              'Put that number in the program, and show that BFS misses it'],
             ['**6-3 · From BFS to Dijkstra**', 'Copy your BFS, and make the two changes'],
             ['**6-4 · Driving the Dijkstra Path**', 'Race the two planners on the real grid'],
             ['**6-5 · Three Planners, One Harness**', 'Optional: the `Dijkstra` class'],
         ]},

        {'kind': 'check',
         'question': 'Every block on a grid takes the same time. How do BFS and Dijkstra\'s algorithm '
                     'compare?',
         'options': ['Dijkstra finds a shorter path',
                     'Their paths are the same length. They only differ when some roads are slower',
                     'BFS finds a shorter path',
                     'Dijkstra can\'t work on a grid'],
         'answer': 1,
         'explanation': 'When every block costs the same, the fewest steps and the least time are the '
                        'same thing.'},

        {'kind': 'wrapup',
         'questions': [
             'Why would BFS choose the slower route?',
             'What can you use again from Module 5?',
         ],
         'next': 'time the slow road, and turn it into a number',
         'notes': 'Answers: 1. It counts steps, and the slow road is one step. 2. get_neighbors(), the '
                  'blocked list, the wave from the destination, the walk downhill, the tests and the '
                  'driver. Before Lesson 6-1, change the tape on the grid.'},
    ],
}
