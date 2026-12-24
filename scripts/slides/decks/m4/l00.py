"""Module 4, Lesson 4-0 · Planning and Driving a Route.

Tree slides: topdown-decomp-N.svg from scripts/figures/fdecomp_topdown.py, one level a slide.
Grids: scripts/figures/stills/m4a.js.
"""

FIG = './decks/m4/fig/'


def ask(n, question, figure, notes):
    return {'kind': 'bullets', 'title': f'Question {n} of 3', 'tag': 'Discuss',
            'bullets': [question], 'size': 32, 'figure': FIG + figure, 'split': 0.5,
            'notes': notes}


def answer(n, points, rule, notes):
    return {'kind': 'bullets', 'title': f'Answer {n} of 3', 'tag': 'Discuss',
            'bullets': points, 'size': 30, 'callout': rule, 'tone': 'green', 'notes': notes}


DECK = {
    'module': 4, 'lesson': 0,
    'doc': 'module-04-manhattan/lesson-00-overview',
    'title': 'Planning and Driving a Route',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Say what the robot will do by the end of Module 4',
             'Plan a route on the grid with one rule',
             'Split a big problem into smaller ones',
             'Say what it means to build a program from the top down',
         ],
         'notes': '15 to 20 minutes. A class discussion, no coding yet. Students plan three trips by '
                  'hand, split the problem into planning and driving, and see the order in which '
                  'they will build the program.'},

        {'kind': 'bullets', 'title': 'What\'s new in this module',
         'bullets': [
             'In Module 3, **you** planned the route and your robot drove it',
             'Now you only tell the robot **where to go**',
             'It works out the route itself',
         ],
         'size': 32},

        {'kind': 'figure', 'title': 'A taxi has the same problem',
         'figure': FIG + 'manhattan-grid.svg',
         'caption': 'A taxi can\'t cut through the buildings, and your robot can\'t leave the tape.',
         'notes': 'Ask how to get the taxi from A to B before you show the next slide.'},

        {'kind': 'bullets', 'title': 'One rule gets the taxi anywhere',
         'bullets': [
             '**Go east or west** until you\'re at the destination avenue',
             '**Then north or south** until you\'re at the destination street',
         ],
         'callout': 'That rule is called the **Manhattan algorithm**',
         'tone': 'teal', 'size': 32},

        # --- Be the planner ---
        {'kind': 'bullets', 'title': 'Every intersection has two numbers',
         'bullets': [
             'Written **(x, y)**',
             '**x** counts across from the corner nearest you',
             '**y** counts away from you',
             'Both start at 0',
         ],
         'figure': FIG + 's4-0-trip1.svg', 'split': 0.5, 'size': 28,
         'notes': 'Ask for the numbers of S and D. S is (0, 0) and D is (2, 3).'},

        {'kind': 'figure', 'title': 'Be the planner', 'tag': 'Try it',
         'figure': FIG + 's4-0-three-trips.svg',
         'caption': 'Use the rule. List each intersection the robot will drive to, in order, from S to D.',
         'notes': 'On the lesson page this is an animation: click each intersection in order, then '
                  'press Drive the plan. Another trip goes to the next one. Students can also write '
                  'the three lists on paper.'},

        {'kind': 'figure', 'title': 'Check your three plans', 'tag': 'Try it',
         'figure': FIG + 's4-0-three-plans.svg',
         'caption': 'The robot is already at S, so S isn\'t in the plan.',
         'notes': 'Every plan starts with the first place the robot drives to.'},

        # --- Discuss ---
        {'kind': 'bullets', 'title': 'How would you split it?', 'tag': 'Discuss',
         'bullets': [
             '"Drive over there" is too much to write in one go',
             'A big problem gets easier when you break it into smaller ones. That\'s called '
             '**problem decomposition**',
             'Think about what happened when you planned a trip and drove it',
         ],
         'size': 30,
         'notes': '5 to 8 minutes for the three questions. Ask them in order and let the class answer.'},

        ask(1, 'What did you have to finish before the robot could move?', 's4-0-trip1.svg',
            'If someone says the robot should decide as it goes, ask: "Does it need to? Nothing on '
            'the grid changes."'),
        answer(1, ['**The whole plan**'], 'First job: **plan** the route',
               'Nothing on the grid changes, so the whole route can be planned first.'),

        ask(2, 'How could you check your plan without driving it?', 's4-0-plan1.svg',
            'Steer to: no driving is needed, so the robot can stay on the desk.'),
        answer(2, ['Read it, and trace it with a finger', 'On the computer, print it'],
               'The robot can stay on the desk', ''),

        ask(3, 'What was left for the robot to do once it had the plan?', 's4-0-plan1.svg',
            'Ideas about motors, sensors and turning belong here, to the driving half.'),
        answer(3, ['**Follow it**', 'At each intersection, face the next one and drive there',
                   'It doesn\'t have to decide where to go'],
               'Second job: **drive** the plan',
               'Name the split: plan the route, then drive the plan, with the list of coordinates '
               'passed between them.'),

        # --- The two parts ---
        {'kind': 'bullets', 'title': 'Your program has the same two parts',
         'bullets': [
             '**The planner**, `compute_manhattan_path()`, works out the route. It never moves '
             'the robot.',
             '**The driver**, `drive_path()`, takes the finished route and drives it.',
         ],
         'size': 30},

        {'kind': 'figure', 'title': 'The problem, broken into parts',
         'figure': FIG + 'topdown-decomp-1.svg', 'crop': (0.2, 0, 0.8, 0.16),
         'caption': 'The main program: plan the route, then drive it.',
         'notes': 'Four slides, one level each, the same tree as the lesson page. There, students '
                  'click a box to see what is inside it. Each box names the lesson that builds it.'},
        {'kind': 'figure', 'title': 'The problem, broken into parts',
         'figure': FIG + 'topdown-decomp-2.svg', 'crop': (0, 0, 1, 0.54),
         'caption': 'The planner hands its list to the driver.',
         'notes': 'Ask what the driver has to do at each intersection before the next slide.'},
        {'kind': 'figure', 'title': 'The problem, broken into parts',
         'figure': FIG + 'topdown-decomp-3.svg', 'crop': (0, 0, 1, 0.71),
         'caption': 'At each intersection, the driver has two things to do.',
         'notes': 'Driving to the next intersection is the line tracking from Module 2. It goes on '
                  'the robot in Lesson 4-6.'},
        {'kind': 'figure', 'title': 'The problem, broken into parts',
         'figure': FIG + 'topdown-decomp-4.svg',
         'caption': 'Turning breaks into two smaller jobs.'},

        {'kind': 'check',
         'question': 'Your robot drives to the wrong intersection. The plan it printed ends at the '
                     'right one. Which part do you look at?',
         'options': ['The planner', 'The driver', 'Both, because they were written together',
                     'Neither. The grid must be wrong'],
         'answer': 1,
         'explanation': 'The printed plan was right, so the planner did its job. Something went '
                        'wrong while following it, and that\'s the driver\'s job.'},

        # --- Top down ---
        {'kind': 'bullets', 'title': 'Build it from the top down',
         'bullets': [
             'You\'ll write the top box first, and it runs the same day',
             'Each part below it starts as a **stub**: a stand-in that only prints what the real '
             'part will do',
             'Then you replace the stubs one at a time, and run the program after each one',
         ],
         'callout': 'The robot stays on the desk until Lesson 4-6',
         'tone': 'teal', 'size': 28,
         'notes': 'By Lesson 4-6 the whole program works on the screen, so a problem on the floor '
                  'can only be a driving problem.'},

        {'kind': 'table', 'title': 'Lessons in this module',
         'headers': ['Lesson', 'What you build'],
         'widths': [3.6, 6.4], 'row_h': 0.7, 'size': 22,
         'rows': [
             ['**4-1 · The Main Program**', 'Plan, drive, repeat, with stubs for the parts'],
             ['**4-2 · A Path That Grows**', 'The planner, going east and north'],
             ['**4-3 · Every Direction**', 'The planner, going anywhere, with tests'],
             ['**4-4 · The Driver**', 'Which way to face, and following the path'],
             ['**4-5 · Turning**', 'Turning to face that way'],
             ['**4-6 · On the Robot**', 'Five deliveries on the real grid'],
         ],
         'notes': 'Each piece of Python arrives when the program needs it: tuples, two return values, '
                  'lists and for loops in 4-1; empty lists, append() and len() in 4-2; == on lists in '
                  '4-3; indexing in 4-4; % in 4-5. Every street is clear in this module. Module 5 adds '
                  'obstacles, and Module 6 (optional) adds slow streets.'},

        {'kind': 'wrapup',
         'questions': [
             'What does your robot do in this module that you did for it in Module 3?',
             'Why plan the whole route before the robot moves?',
             'What is a stub?',
         ],
         'next': 'the main program, with stubs',
         'notes': 'Answers: 1. It works out the route. 2. The plan can be printed and checked with '
                  'the robot on the desk. After that, the driver only has to follow a plan you '
                  'trust. 3. A stand-in for a part that isn\'t written yet, so the program can run.'},
    ],
}
