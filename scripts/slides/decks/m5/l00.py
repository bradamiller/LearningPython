"""Module 5 overview · Planning Around Obstacles."""

BOX = '/img/lesson-m5-00/obstacle-two-planners-v2.svg'   # 18.08 s: Manhattan to 6.34, BFS from 6.94

DECK = {
    'module': 5, 'lesson': 0,
    'doc': 'module-05-pathfinding/lesson-00-overview',
    'title': 'Planning Around Obstacles',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what the robot will do by the end of Module 5',
             'Explain why the Module 4 planner can\'t get around a blocked intersection',
             'Say which part of your program changes, and which part stays the same',
         ],
         'notes': '10 to 15 minutes, no coding. Keep it short. Don\'t explain how BFS finds its way. '
                  'Students work that out in Lesson 5-1, with a pencil, before any code.'},

        {'kind': 'bullets', 'title': 'When something is in the way',
         'bullets': [
             'Module 4\'s robot plans **one route**: across, and then up or down',
             'That works until something is in the way',
             'In this module, some intersections are **blocked**, with a box sitting on them',
         ],
         'size': 32},

        {'kind': 'figure', 'title': 'What will each planner do about the box?',
         'figure': BOX, 'still': True, 'frame': 0.01, 'crop': (0.02, 0.15, 0.54, 0.98),
         'caption': 'The robot has to get from (0, 0) to D. First Module 4\'s Manhattan planner, then '
                    'the new one, called BFS.',
         'notes': 'Take predictions for both before you go on. On the lesson page this is an '
                  'animation: press Manhattan, then BFS.'},

        {'kind': 'figure', 'title': 'The Manhattan planner',
         'figure': BOX, 'still': True, 'frame': 0.166, 'crop': (0.02, 0.15, 1, 0.98),
         'notes': 'It has one route, across and then up, and it never checks whether anything is in '
                  'the way.'},

        {'kind': 'figure', 'title': 'The BFS planner',
         'figure': BOX, 'still': True, 'frame': 0.9735, 'crop': (0.02, 0.15, 1, 0.98),
         'notes': 'If students ask how it finds the way: "Lesson 5-1, with a pencil." Come back to '
                  'this animation in Lesson 5-4, when students swap the planners themselves.'},

        {'kind': 'bullets', 'title': 'By the end of the module',
         'bullets': [
             'Your robot visits **four places** on a grid with boxes on it',
             'It plans around the boxes it knows about',
             'It finds the others with its **rangefinder**',
             'It does better on its **second run**',
         ],
         'size': 32},

        {'kind': 'bullets', 'title': 'Only the planner changes',
         'bullets': [
             'Your driver from Module 4 drives **any** list of intersections you give it',
             'It doesn\'t care who made the list',
             'So you can take the Manhattan planner out, put a new one in, and leave the rest of the '
             'program alone',
         ],
         'size': 32},

        {'kind': 'figure', 'title': 'One driver, any planner',
         'figure': '/img/lesson-m5-00/planner-and-driver-v2.svg',
         'caption': 'The new planner uses **breadth-first search**, or **BFS**. It finds a shortest '
                    'route around every blocked intersection it knows about.',
         'notes': 'Point to the arrow between the planner and the driver. The list of intersections is '
                  'all the driver ever sees.'},

        {'kind': 'check',
         'question': 'The Manhattan planner and the new planner both take a start and a destination, '
                     'and both return a list of intersections. Why does that matter?',
         'options': ['It means they always return the same route',
                     'The driver works with either one, so you can swap planners by changing one name',
                     'It means the new planner is just as fast as Manhattan',
                     'It means you can delete the Manhattan planner'],
         'answer': 1,
         'explanation': 'Everything that uses the list works with either planner, because the list has '
                        'the same form. Only the name of the planner changes.'},

        {'kind': 'table', 'title': 'Lessons in this module',
         'headers': ['Lesson', 'What you do'],
         'widths': [4.6, 7.2], 'size': 18, 'row_h': 0.53,
         'rows': [
             ['**5-1** Finding the Path by Hand',
              'Work out how to find the shortest way around, the way a computer does. No code'],
             ['**5-2** Numbers and Neighbors in Python',
              'Give the program what it has to know about the grid'],
             ['**5-3** `compute_bfs_path()`', 'Write the new planner'],
             ['**5-4** Testing and Swapping', 'Test any planner, and swap Manhattan for BFS'],
             ['**5-5** Obstacle Detection', 'Find a box with the rangefinder, and plan again'],
             ['**5-6** Remembering Obstacles Between Runs',
              'Keep going until the robot arrives, and use what it found on the next run'],
             ['**5-7** Capstone Project', 'Four stops, hidden boxes, two runs'],
         ],
         'callout': 'The robot stays on the desk until Lesson 5-5',
         'tone': 'teal',
         'notes': 'About four weeks. The course is complete at the end of this module, and Module 6 is '
                  'optional. Materials: the 4 x 4 grid, and from Lesson 5-5 a few flat, firm boxes '
                  'that the rangefinder can see and that fit on an intersection. Lessons 5-1 to 5-4 '
                  'are a good time for charging and repairs.'},

        {'kind': 'wrapup',
         'questions': [
             'Why can\'t the Module 4 planner get around a box?',
             'What stays the same when you change the planner?',
         ],
         'next': 'find the shortest way around, by hand',
         'notes': 'Answers: 1. It has one route, across and then up or down, and it never checks '
                  'whether anything is in the way. 2. The driver, and everything else that uses the '
                  'list of intersections.'},
    ],
}
