DECK = {
    'module': 3, 'lesson': 0,
    'doc': 'module-03-grid-driving/lesson-00-overview',
    'title': 'Driving on a Grid',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what the robot will do by the end of Module 3',
             'Explain why the module needs so little new driving code',
             'Describe a route on the grid as drives and turns',
         ],
         'notes': '10 to 15 minutes, no coding yet. Tape the 4 x 4 grid before Lesson 3-1 (see '
                  'Setting up in the teacher guide). It stays down for Modules 3 to 6. Module 3 is '
                  'the lightest module, and the one to shorten if you are short of time.'},

        {'kind': 'bullets', 'title': 'Where this module ends up',
         'split': 0.5,
         'bullets': [
             'The floor becomes a **grid** of taped lines',
             'Your robot will drive a square around it, two intersections on each side',
             'It ends exactly where it started',
         ],
         'figure': '/img/lesson-m3-04/square-path.svg',
         'callout': 'Watch it go around once. Which of the things it does can your robot already do?',
         'tone': 'orange',
         'notes': 'This is the Lesson 3-3 project. The picture plays by itself in PowerPoint, and is '
                  'also on the lesson page. Have students make a list before the next slide.'},

        {'kind': 'bullets', 'title': 'What your robot can already do: all of it',
         'bullets': [
             'Follow a line',
             'Stop at an intersection',
             'Turn onto the next line',
         ],
         'callout': 'These are the functions you finished in Module 2. You won\'t change a line.',
         'tone': 'green',
         'notes': 'That is how bigger programs get built: write a part well once, test it, and then '
                  'use it for things you had not thought of when you wrote it.'},

        {'kind': 'bullets', 'title': 'Giving directions on a grid',
         'lead': '"Go two intersections, turn right, go two intersections, turn right."',
         'lead_h': 0.9,
         'size': 28,
         'bullets': [
             'Your programs will say the same thing',
             'The numbers count **intersections**, so the directions work on a grid of any size',
         ]},

        {'kind': 'steps', 'title': 'Direct a partner around the grid', 'tag': 'Try it',
         'steps': [
             'Choose two corners of the taped grid',
             'Give your partner directions, using only "go" with a number, "turn right" and '
             '"turn left"',
             'Did they end up where you meant?',
         ],
         'notes': 'If they end up somewhere else, have the pair find the direction that went wrong.'},

        {'kind': 'check',
         'question': 'How will the robot know to go two intersections and then turn right?',
         'options': ['Its sensors see the corner of the square',
                     'You plan the route, and write it in your program',
                     'It measures the grid with its rangefinder',
                     'It remembers the route from Module 2'],
         'answer': 1,
         'explanation': 'The sensors tell the robot when it reaches an intersection. Where to go from '
                        'there is up to you in this module. In Module 4 the robot will plan the route '
                        'itself.'},

        {'kind': 'table', 'title': 'Lessons in this module',
         'headers': ['Lesson', 'What your robot learns to do'],
         'widths': [4.4, 7.4],
         'size': 22, 'row_h': 0.9,
         'rows': [
             ['**3-1** Driving on the Grid', 'Drive any number of intersections with one call'],
             ['**3-2** Turning on the Grid', 'Drive a route that you planned on paper'],
             ['**3-3** Final Project', 'Drive a square, and finish where it started'],
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What will your robot do by the end of the module?',
             'Why is there so little new driving code to write?',
             'Who plans the route in this module?',
         ],
         'next': 'Lesson 3-1, driving on the grid',
         'notes': 'Answers: 1. Drive a square on the grid and finish where it started. 2. The Module 2 '
                  'functions already follow lines, stop at intersections and turn. 3. The students do. '
                  'In Module 4 the robot does.'},
    ],
}
