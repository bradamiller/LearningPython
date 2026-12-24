"""Module 6, Lesson 6-1. Stills: scripts/figures/stills/m6.js."""

FIG = './decks/m6/fig/'

DECK = {
    'module': 6, 'lesson': 1,
    'doc': 'module-06-dijkstra/lesson-01-fewest-steps-isnt-fastest',
    'title': 'Segments That Cost More',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Measure how slow a segment is, and write it as one number',
             'Add up what a route costs',
             'Say how slow a segment must be before it\'s worth going around',
         ],
         'notes': '40 to 45 minutes, with a stopwatch, paper and the robot. Set the grid up before '
                  'class: take up the tape between (0, 1) and (0, 2), and lay tape that winds back and '
                  'forth between them. It has to take at least four normal blocks\' time. Five is '
                  'better. Keep the curves gentle, use the same width of tape, and check that the '
                  'robot can follow it. Both intersections still have to look like crosses to the '
                  'sensors. This setup hasn\'t been tried in a class yet, so test it first.'},

        {'kind': 'bullets', 'title': 'A planner needs a number',
         'bullets': [
             'One segment of your grid now winds back and forth',
             'The robot can still follow it, but it takes longer',
             'A planner can\'t use "it\'s slow." It needs a **number**.',
         ],
         'callout': 'Today you measure it',
         'tone': 'teal',
         'figure': FIG + 's6-0-road.svg', 'split': 0.55, 'size': 30},

        {'kind': 'steps', 'title': 'Measure the slow segment',
         'steps': [
             'Time your robot on one **normal** block, from intersection to intersection, with '
             '`track_to_intersection()`. Do it three times.',
             'Time it on the **slow** segment, three times.',
             'Work out the average of each. Then divide: slow time ÷ normal time. Round to a whole '
             'number.',
         ],
         'size': 26,
         'notes': 'The number has to come from the students\' own timing. Without that, the rest is only '
                  'arithmetic. More support: let one group time the normal block and another the slow '
                  'one, and share the numbers.'},

        {'kind': 'table', 'title': 'Write down your times', 'tag': 'Activity',
         'headers': ['', '1st', '2nd', '3rd', 'Average'],
         'widths': [3, 2, 2, 2, 2], 'row_h': 1.0, 'size': 26,
         'rows': [
             ['Normal block', '', '', '', ''],
             ['Slow segment', '', '', '', ''],
         ],
         'callout': 'slow average ÷ normal average = your number'},

        {'kind': 'bullets', 'title': 'The weight of a segment',
         'bullets': [
             'Your number is the segment\'s **weight**',
             'It says how many normal blocks the segment is worth',
             'An example: a normal block takes 4.1 seconds, and the slow segment takes 20.1',
             ['20.1 ÷ 4.1 = 4.9, so call it **5**'],
         ],
         'callout': 'Write your weight down. You\'ll need it in the next lesson.',
         'tone': 'orange', 'size': 30,
         'notes': 'Show this after they have measured. If a weight is 3 or less, the tape has to be '
                  'longer.'},

        {'kind': 'check',
         'question': 'A normal block takes 4 seconds, and the slow segment takes 16. What is its weight?',
         'options': ['16', '4', '12', '20'],
         'answer': 1,
         'explanation': 'It takes as long as four normal blocks. A weight is counted in blocks and not in '
                        'seconds, so it still works if the robot drives faster.'},

        {'kind': 'bullets', 'title': 'What a route costs', 'tag': 'Work it out',
         'bullets': [
             'A normal block has a weight of 1. Add up the weights along a route, and you get its '
             '**cost**.',
             'Say the winding road has a weight of 5. What does each route cost?',
             '**Route A**, straight up: (0,\u00a01), (0,\u00a02), (0,\u00a03)',
             '**Route B**, around: (1,\u00a00), (1,\u00a01), (1,\u00a02), (0,\u00a02), (0,\u00a03)',
             'Which one would BFS choose?',
         ],
         'figure': FIG + 's6-1-routes.svg', 'split': 0.56, 'size': 25,
         'notes': 'Both routes start at (0, 0). Red is Route A and blue is Route B. Have them add up both '
                  'before the next slide.'},

        {'kind': 'table', 'title': 'Check your costs',
         'headers': ['Route', 'Weights', 'Cost', 'Steps'],
         'widths': [2, 5, 2, 2], 'row_h': 0.9, 'size': 28,
         'rows': [
             ['A', '1 + 5 + 1', '**7**', '3'],
             ['B', '1 + 1 + 1 + 1 + 1', '**5**', '5'],
         ],
         'callout': 'BFS chooses Route A, because 3 steps is less than 5. It never works out the 7.',
         'tone': 'green'},

        {'kind': 'bullets', 'title': 'How slow is slow enough?', 'tag': 'Try it',
         'bullets': [
             'Robot A takes Route A, and Robot B takes Route B',
             'Try weights from 1 to 8. Before each race, work out both costs.',
             'At which weight do the robots **tie**?',
         ],
         'figure': FIG + 's6-0-race-start.svg', 'split': 0.55, 'size': 30,
         'notes': 'On the lesson page this is an animation: move the slider to change the weight, then '
                  'press Go. Without the page, have them make a table of the two costs for each weight.'},

        {'kind': 'bullets', 'title': 'They tie at 3', 'tag': 'Think about it',
         'bullets': [
             'Route A costs 1 + 3 + 1 = 5',
             'Route B costs 5',
             '**Why 3?**',
         ],
         'figure': FIG + 's6-1-tie.svg', 'split': 0.55, 'size': 32,
         'notes': 'The picture shows both robots at (0, 2) at the same moment. Let them look at the '
                  'blocks that Robot B drives in place of the slow segment.'},

        {'kind': 'bullets', 'title': 'Why 3',
         'bullets': [
             'To go around one segment, you always drive **three** normal blocks: over, along and back',
             'So a segment with a weight of 3 costs the same either way',
             'Is your own weight 3 or less? Tell your teacher. The tape has to be longer.',
         ],
         'callout': 'It\'s only worth going around when the weight is **4 or more**',
         'tone': 'green', 'size': 32,
         'notes': 'Ask each group for its own weight.'},

        {'kind': 'check',
         'question': 'The slow segment has a weight of 4. What do the two routes cost from (0,\u00a00) to '
                     '(0,\u00a03)?',
         'options': ['Straight up costs 6, and going around costs 5',
                     'Straight up costs 4, and going around costs 5',
                     'Both cost 5',
                     'Straight up costs 3, and going around costs 5'],
         'answer': 0,
         'explanation': '1 + 4 + 1 is 6. Going around never uses the slow segment, so it\'s five blocks '
                        'of 1.'},

        {'kind': 'cards',
         'cards': [
             ('Maps', 'The highway',
              'A maps app often sends you a longer way, because every road has a weight: the time it '
              'takes right now.'),
             ('Internet', 'Fast cables',
              'A message takes many short, fast links before it takes one slow one.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'What does a weight of 5 mean?',
             'How do you find what a route costs?',
             'Why isn\'t it worth going around a segment with a weight of 3?',
         ],
         'next': 'the weight goes into the program, and BFS fails a new test',
         'notes': 'Answers: 1. The segment takes as long as five normal blocks. 2. Add up the weights of '
                  'its segments. 3. Going around costs 3 too. Exit ticket: the weight of 4 question.'},
    ],
}
