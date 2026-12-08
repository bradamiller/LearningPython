"""Module 5, Lesson 5-1 · Finding a Way Around.

The discussion "How far away is everything?" runs one slide per question, then
one slide with the answer. Each question slide's notes hold that step of the
lesson's "Leading the discussion" teacher note. Grids: fig/make_discuss_grids.py.
"""

FIG = './decks/m5/fig/'


def ask(n, total, question, figure=None, notes=None):
    s = {'kind': 'bullets', 'title': f'Question {n} of {total}', 'tag': 'Discuss',
         'bullets': question, 'size': 28}
    if figure:
        s.update(figure=FIG + figure + '.svg', split=0.55)
    if notes:
        s['notes'] = notes
    return s


def answer(n, total, points, rule=None, figure=None, notes=None):
    s = {'kind': 'bullets', 'title': f'Answer {n} of {total}', 'tag': 'Discuss',
         'bullets': points, 'size': 28}
    if figure:
        s.update(figure=FIG + figure + '.svg', split=0.55)
    if rule:
        s.update(callout=rule, tone='green')
    if notes:
        s['notes'] = notes
    return s


DECK = {
    'module': 5, 'lesson': 1,
    'doc': 'module-05-pathfinding/lesson-01-finding-a-way-around',
    'title': 'Finding a Way Around',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain why the Manhattan algorithm can\'t handle a blocked intersection',
             'Find a shortest path when every intersection is numbered with its distance to '
             'the destination',
             'Number every intersection with its distance to the destination, one step '
             'further out at a time, around blocked intersections',
             'Explain why the number on the start is the shortest path length',
         ],
         'notes': '50 to 55 minutes, no coding: paper and the board. This lesson is the why for '
                  'the whole module. Spend real time on the hook, then let students struggle to '
                  'state a rule; that struggle is what makes the wave worth having. "Intersection" '
                  'and "neighbor" are enough today: graph, node and dictionary wait for Lesson '
                  '5-3.'},

        # --- Why Manhattan isn't enough ---
        {'kind': 'bullets', 'title': 'Why Manhattan isn\'t enough',
         'bullets': [
             'Your usual route is closed? Your GPS finds a detour',
             'Manhattan knows one strategy: **across, then up or down**',
             'It has no idea of an obstacle, so it drives right into one',
         ],
         'callout': 'Today: a method that finds a way around, and never guesses',
         'tone': 'teal',
         'notes': 'Show a blocked intersection sitting on Manhattan\'s route and let students '
                  'feel that the old algorithm is stuck before you offer anything new.'},

        {'kind': 'table', 'title': 'What each planner does',
         'headers': ['Module', 'Planner', 'What it does'],
         'widths': [2.2, 3.4, 5.8],
         'size': 20,
         'rows': [['4', 'Manhattan',
                   'One fixed route, across then up or down, with no idea of obstacles'],
                  ['5 (this one)', 'Breadth-first search (BFS)',
                   'The **fewest steps** around blocked intersections'],
                  ['6 (optional)', 'Dijkstra\'s algorithm',
                   'The **fastest** route when some streets are slow']],
         'callout': 'Real maps apps use faster relatives of Dijkstra, A* being the best known',
         'tone': 'teal',
         'notes': 'Manhattan is here to show what the other two fix. Real apps use faster '
                  'relatives of Dijkstra (A* is the best known), but the core idea is the one '
                  'students write. If a student asks about slow roads: "good question, Module 6."'},

        {'kind': 'figure', 'title': 'Your phone solves this too',
         'figure': '/img/lesson-m5-01/phone-route.svg',
         'crop': (0.22, 0.0, 0.94, 1.0),
         'caption': 'A maps app goes around the closed road and avoids the slow street.',
         'notes': 'A maps app going around a closed road (this module\'s problem) and avoiding a '
                  'slow street (the next module\'s).'},

        {'kind': 'check',
         'question': 'Why can\'t the Manhattan algorithm route around a blocked intersection?',
         'options': ['It runs too slowly',
                     'It only knows one fixed strategy (across, then up or down) and has no '
                     'concept of obstacles',
                     'It can, if you turn it off and on again',
                     'The robot has no wheels'],
         'answer': 1,
         'explanation': 'Manhattan always follows the same L-shaped route. It never checks whether '
                        'an intersection is blocked, so it can\'t detour.'},

        {'kind': 'bullets', 'title': 'Plan first, then drive',
         'bullets': [
             'In the end the robot will spot obstacles **while it drives** (Lesson 5-7)',
             'First, a simpler problem: we know **every** blocked intersection before it moves',
             'Like a map that shows a closed road',
             'So plan the whole shortest path first, then drive it, as in Module 4',
         ],
         'notes': 'This is the assumption for Lessons 5-1 to 5-6. If a student asks what happens '
                  'when the robot finds a box on the way: "It adds the box to the map and works '
                  'out the numbers again. That\'s Lesson 5-7."'},

        # --- Activity · Finding a path around ---
        {'kind': 'figure', 'title': 'Activity · Finding a path around', 'tag': 'Activity',
         'figure': '/img/lesson-m5-01/detour-xy.svg',
         'caption': '(1,0) is blocked. Find the shortest path from (0,0) to (2,0): trace it with '
                    'your finger and count the steps.',
         'notes': 'A blocked intersection is out of play: the robot can\'t stop on it or drive '
                  'through it. Manhattan\'s straight line goes through (1,0), so it fails. Take '
                  'answers from the room before the next slide.'},

        {'kind': 'bullets', 'title': 'Check your route',
         'bullets': [
             '(0,0) → (0,1) → (1,1) → (2,1) → (2,0): **4 steps**',
             'Without the obstacle: 2 steps, the **Manhattan distance**',
             '**Obstacles make paths longer**, so the Manhattan distance is only a lower bound',
         ],
         'notes': 'Any other 4-step route around (1,0) is just as correct; there\'s usually more '
                  'than one shortest path. The Manhattan distance is the steps across plus the '
                  'steps up or down.'},

        {'kind': 'check',
         'question': 'With (1,0) blocked, the shortest path from (0,0) to (2,0) is 4 steps, but '
                     'the Manhattan distance is 2. What does that tell you?',
         'options': ['The Manhattan distance is wrong',
                     'With obstacles, the real shortest path can be longer than the Manhattan '
                     'distance',
                     'Obstacles always add exactly 2 steps',
                     'The destination is unreachable'],
         'answer': 1,
         'explanation': 'Manhattan distance is the shortest path with NO obstacles. Blocked '
                        'intersections can force a longer detour, so it becomes a lower bound.'},

        # --- Discuss · What does the planner need to know? ---
        {'kind': 'bullets', 'title': 'What does the planner need?', 'tag': 'Discuss',
         'bullets': [
             'A wall: (1,0) and (1,1) blocked. D at (3,0), S at (0,0)',
             'Every intersection shows its **steps to D**, going around the wall',
             'Answer each question before you go on to the next',
         ],
         'split': 0.55,
         'figure': FIG + 'd51-wall-full.svg',
         'notes': 'Leading the discussion, 10 minutes. Draw the numbered grid big on the board. If '
                  'anyone doubts a number, have them count it: (3,2) is 2 steps from D, (0,2) is '
                  '5. Where the numbers come from is the next discussion; for now they\'re given.'},

        ask(1, 3, ['You\'re on S, numbered 7', 'Which neighbor do you step to first? Why?'],
            'd51-wall-full',
            notes='Let them notice that it goes away from D, and that the numbers say so with '
                  'complete confidence. A rule that heads toward D would walk into the wall here.'),
        answer(1, 3, ['**Up, to (0,1), the 6**',
                      'The only neighbor one step closer to D',
                      'It goes **away** from D, and that\'s right: the wall is in the way'],
               figure='d52-first-step'),

        ask(2, 3, ['Keep stepping', 'How do you choose each step, and when do you stop?'],
            'd52-first-step',
            notes='Ask why the walk can\'t get stuck: every number above 0 has a neighbor one '
                  'less, the first step of its own shortest way to D.'),
        answer(2, 3, ['A 5 always has a neighbor that is a 4: the first step of its shortest way',
                      'So there is always a way down'],
               rule='**Always step to a neighbor one less. Stop at 0, which is D.**',
               figure='d52-walk'),

        ask(3, 3, ['To plan that path, what did you need to know?',
                   'Did you need to look at the wall, or at where D is?'], 'd52-walk'),
        answer(3, 3, ['**Only the numbers**',
                      'The walk never looked at the wall or at D',
                      'So the real job is **working out the numbers**'],
               rule='**If every intersection has its steps to D, planning the path is easy.**',
               notes='Write the bold sentence on the board. The rest of the lesson works out the '
                     'numbers; Lesson 5-2 writes the walk down as the list the robot drives.'),

        # --- Discuss · How far away is everything? ---
        {'kind': 'bullets', 'title': 'How far away is everything?', 'tag': 'Discuss',
         'bullets': [
             'So how do you work out the numbers? Start without a wall',
             'Draw a 4×4 grid: S at (0,0), D at (3,3), no obstacles',
             'Number it **from the destination**: each number is the steps to D',
         ],
         'split': 0.55,
         'figure': FIG + 'd51-grid.svg',
         'notes': 'Leading the discussion, 15 to 20 minutes. Draw the grid big on the board and '
                  'write the numbers there as the class gives them. The goal is that they say '
                  'the rule; your job is to ask the next question.'},

        ask(1, 5, ['On our grid, what makes one path **shorter** than another?'], 'd51-grid',
            notes='Listen for "fewest blocks". If anyone says "the straightest", ask: "Is a path '
                  'with 5 steps ever shorter than one with 4?"'),
        answer(1, 5, ['The **fewest blocks** driven', 'Every block is one step']),

        ask(2, 5, ['Forget S for a moment',
                   'Which intersections are exactly **1** step from D? Write a 1 on each'],
            'd51-zero',
            notes='Easy on purpose. The real move is that the question is about distance from D, '
                  'not about getting from S. Don\'t mention S again until question 4.'),
        answer(2, 5, ['**(2,3) and (3,2)**', 'D itself is 0'], figure='d51-ones'),

        ask(3, 5, ['Which are exactly **2** steps from D? Write a 2 on each',
                   'How did you find them?'], 'd51-ones-q',
            notes='Someone will say D, by going out and back. Ask: "Do we learn anything by '
                  'writing a 2 on D? We already know it\'s 0." That is the first discovery: only '
                  'number an intersection that has no number yet. Then press on "How did you find '
                  'them?" until someone says you looked at the neighbors of the 1s. Generalize out '
                  'loud and write it on the board: "Every unnumbered neighbor of a 2 gets a 3." '
                  'That sentence is the whole method; underline it.'),
        answer(3, 5, ['**(1,3), (2,2) and (3,1)**',
                      'Look at the neighbors of the 1s',
                      'Only number an intersection with **no number yet**: D stays 0'],
               rule='**Every unnumbered neighbor of a 2 gets a 3.**', figure='d51-twos'),

        ask(4, 5, ['Keep going until S gets a number',
                   'Could there be a shorter way from S to D than S\'s number says?'], 'd51-twos-q',
            notes='Let them argue. The convincing reason: every intersection 2 steps from D was '
                  'numbered before any 3 was written, so if S were fewer steps away, it would '
                  'already have a smaller number.'),
        answer(4, 5, ['**S gets a 6. No shorter way.**',
                      'Everything closer to D was numbered first'],
               rule='**The number on an intersection is its shortest distance to D.**',
               figure='d51-full'),

        ask(5, 5, ['Back to the wall grid: (1,0) and (1,1) blocked, D at (3,0)',
                   'Number it from D yourself. Do you get the numbers you were given?',
                   'Do the blocked intersections need a rule of their own?'], 'd51-wall',
            notes='Cover the numbered grid from the start of the lesson, and give them a couple '
                  'of minutes to number this one on paper while you draw it on the board.'),
        answer(5, 5, ['**The same numbers, and no new rule**',
                      'A blocked intersection never gets a number',
                      'The numbers flow around it: S gets a **7**'],
               figure='d51-wall-full',
               notes='You can now make the numbers the walk needs. Point at the numbers next to S: '
                     'the smaller one is up, away from D. Ask: "This method never looked at where '
                     'S is. Is that a weakness or a strength?" A strength: a rule that heads toward '
                     'D gets stuck behind this wall. Keep this numbered grid on the board; Lesson '
                     '5-2 starts from it.'),

        # --- The wave: numbering out from the destination ---
        {'kind': 'steps', 'title': 'The wave: numbering out from the destination',
         'steps': [
             'Write **0** on the destination',
             'Every intersection one step away gets a **1**',
             'Every intersection one step from a 1 that **doesn\'t have a number yet** gets a **2**',
             'Keep going, finishing one distance before you start the next, until the start has '
             'a number',
         ],
         'tag': 'The method',
         'notes': 'The method the class just worked out, written as steps. The one habit that '
                  'matters: number everything at one distance before anything further out. Don\'t '
                  'bring in a distances table, "infinity" or the to-visit list today: BFS doesn\'t '
                  'need the first two, Module 6 adds them for a reason, and Lesson 5-2 turns '
                  '"look at the neighbors of the 1s" into steps a program can follow, one '
                  'intersection at a time.'},

        {'kind': 'figure', 'title': 'Drop a stone in a pond',
         'figure': '/img/lesson-m5-01/pond-ripples.svg',
         'caption': 'The ripples spread out from where the stone lands, the same distance in '
                    'every direction',
         'notes': 'Drop the stone right on the destination: the numbers spread out from D the '
                  'same way, one step at a time, and flow around a blocked intersection.'},

        {'kind': 'bullets', 'title': 'Like a stone in a pond',
         'bullets': [
             'The wave spreads out from D, the same in every direction',
             'It flows **around** a blocked intersection',
             'Everything closer is reached first',
             'It goes wide before it goes deep: **breadth-first search**',
         ],
         'split': 0.5,
         'figure': '/img/lesson-m5-03/bfs-wave-from-d-xy.svg',
         'crop': (0.0, 0.0, 0.53, 1.0),
         'notes': 'The wave front is the intersections just numbered; it moves out one step at a '
                  'time, so each number is the shortest distance to D. On a grid this is also '
                  'called a wavefront algorithm. It never looks at where the start is, so a wall '
                  'that forces you away from D is no problem. The walk in red on the lesson\'s '
                  'figure is the walk from S, always to a neighbor one less.'},

        {'kind': 'check',
         'question': 'An intersection already has a 2 on it. Later, while looking around an '
                     'intersection with a 3, you find it\'s a neighbor. What do you write on it?',
         'options': ['Nothing — it keeps its 2', '4, because 3 + 1',
                     '3, the smaller of 3 and 4', 'Cross out the 2 and write 4'],
         'answer': 0,
         'explanation': 'An intersection is numbered once, the first time it\'s reached. The wave '
                        'reaches everything at one distance before anything further out, so that '
                        'first number is already the smallest possible.'},

        {'kind': 'check',
         'question': 'The start has just been given a 5. Could a shorter way from the start to the '
                     'destination still turn up?',
         'options': ['No: every intersection 4 or fewer steps away is already numbered, so 5 '
                     'is the shortest',
                     'Yes: finish the whole grid, then look for a smaller number on the start',
                     'Yes: a path that heads straight toward the destination might be shorter',
                     'It depends on how many intersections are blocked'],
         'answer': 0,
         'explanation': 'The wave reaches everything closer first, so the first number written on '
                        'the start can\'t be beaten.'},

        # --- The wave on a bigger grid ---
        {'kind': 'figure', 'title': 'The wave on a bigger grid',
         'figure': '/img/lesson-m5-03/fanout-bfs-from-d.svg',
         'caption': 'Same rule on an 8 by 6 grid with a wall. The wave spreads evenly, even away '
                    'from S.',
         'notes': 'Every intersection one step from D is numbered before any two steps away, and '
                  'the wave bends around both ends of the wall. It never looks at where the start '
                  'is, so here it fills the whole grid. The red line at the end is the walk from '
                  'S. On the lesson page students can step through it.'},

        {'kind': 'check',
         'question': 'In the animation, the wave keeps going after S gets its number. Could the '
                     'wave stop as soon as S has a number?',
         'options': ['Yes: the numbers written after S are never needed to get from S to D',
                     'No: the wave has to fill the whole grid, or the numbers are wrong',
                     'No: an intersection numbered later might give S a smaller number',
                     'Only if no intersections are blocked'],
         'answer': 0,
         'explanation': 'Every intersection closer to D than S is numbered before S, and the way '
                        'from S to D only goes through those. Numbers written after S never get '
                        'used.',
         'notes': 'Answer: A. Why the animation keeps going: only to show the wave\'s whole '
                  'shape. When the robot finds a new blocked intersection (Lesson 5-7), it plans '
                  'again from scratch, so numbers past S would be out of date anyway. Lesson '
                  '5-2\'s program lets the wave finish because the loop is simpler.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Maps', 'GPS routing', 'Rerouting around a closed road is this problem. Route '
                                     'planners spread a wave of distances through the street '
                                     'map.'),
             ('Social', 'Degrees of separation', '"Friends of friends" are the people two steps '
                                                 'out in a breadth-first search.'),
             ('Games', 'Enemy AI', 'Game characters find their way around walls with graph '
                                   'search, many times a second.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why can\'t Manhattan handle a blocked intersection?',
             'What does a planner need to know to find the path?',
             'What does the number on an intersection mean?',
             'Do blocked intersections need a special rule?',
             'Why is the number on the start the shortest distance?',
         ],
         'next': 'write the path down, and how a computer numbers the grid',
         'notes': 'Answers: one fixed route, no idea of obstacles. Every intersection\'s steps '
                  'to the destination; then keep stepping to a neighbor one less. Its distance to the '
                  'destination, in steps. No: they never get a number, and the wave flows around '
                  'them. Everything closer to the destination was numbered first. Formative: can '
                  'students say the rule in their own words, and explain why the start\'s number '
                  'is the shortest length? Exit ticket: "An intersection already has a 2. You '
                  'reach it again from a 3. What do you write?" (Nothing.) Preview: next lesson '
                  'writes the walk down as the list the robot drives, then works out how a '
                  'computer numbers the grid, one intersection at a time.'},
    ],
}
