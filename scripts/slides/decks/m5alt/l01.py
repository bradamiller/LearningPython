"""ALTERNATE Module 5 (experimental copy; build with: build.py alt5-1).
Module 5, Lesson 5-1 · Finding the Path by Hand.

The three discussions ("What does the planner need?", "How far away is everything?" and
"How a computer numbers the grid") run one slide per question, then one slide with the
answer. Each question slide's notes
hold that step of the lesson's teacher note. Grids: fig/make_discuss_grids.py.
"""

import os
import re

FIG = './decks/m5alt/fig/'


def step_through(src, title, first_notes):
    """One slide per Step of a <StepFigure>, each frozen on that step's frame, so
    clicking through the slides is pressing Step on the page."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..',
                        'static', src.lstrip('/'))
    raw = open(path).read()
    stops = [float(t) for t in re.search(r'data-steps="([^"]+)"', raw).group(1).split(',')]
    dur = float(re.search(r'data-dur="([^"]+)"', raw).group(1))
    return [{'kind': 'figure', 'title': f'{title} ({i + 1} of {len(stops)})', 'tag': title,
             'figure': src, 'still': True, 'frame': t / dur,
             **({'notes': first_notes} if i == 0 else {})}
            for i, t in enumerate(stops)]


def ask(n, total, question, figure=None, notes=None):
    s = {'kind': 'bullets', 'title': f'Question {n} of {total}', 'tag': 'Discuss',
         'bullets': question, 'size': 28}
    if figure:
        s.update(figure=FIG + figure + '.svg', split=0.55)
    if notes:
        s['notes'] = notes
    return s


def answer(n, total, points, rule=None, figure=None, notes=None, split=0.55):
    s = {'kind': 'bullets', 'title': f'Answer {n} of {total}', 'tag': 'Discuss',
         'bullets': points, 'size': 28}
    if figure:
        s.update(figure=FIG + figure + '.svg', split=split)
    if rule:
        s.update(callout=rule, tone='green')
    if notes:
        s['notes'] = notes
    return s

DECK = {
    'module': 5, 'lesson': 1,
    'key': 'alt5-1',
    'doc': 'experimental/module-05-alt/lesson-01-finding-the-path-by-hand',
    'title': 'Finding the Path by Hand',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain why the Manhattan algorithm can\'t handle a blocked intersection',
             'Number every intersection with its distance to the destination, around blocked '
             'intersections, and explain why the start\'s number is the shortest path length',
             'Walk downhill from the start and write the walk as a path that leaves the start '
             'out',
             'Number a grid exactly as the computer does, taking the next current intersection '
             'from the front of a to-visit list',
         ],
         'notes': '80 to 90 minutes, about two periods, no coding: paper and the board. A natural '
                  'break is after the wave (day one, about 45 minutes); day two is how a computer '
                  'numbers the grid, the steps, the step-through and the worksheet. This lesson is '
                  'the why for the whole module: spend real time on the hook, then let students '
                  'struggle to state a rule. "Intersection" and "neighbor" are enough today: '
                  'graph, node and dictionary wait for Lesson 5-2.'},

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
             'In the end the robot will spot obstacles **while it drives** (Lesson 5-5)',
             'First, a simpler problem: we know **every** blocked intersection before it moves',
             'Like a map that shows a closed road',
             'So plan the whole shortest path first, then drive it, as in Module 4',
         ],
         'notes': 'This is the assumption for Lessons 5-1 to 5-4. If a student asks what happens '
                  'when the robot finds a box on the way: "It adds the box to the map and works '
                  'out the numbers again. That\'s Lesson 5-5."'},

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
             'Answer each question before you go on to the next',
         ],
         'split': 0.55,
         'figure': FIG + 'd51-wall.svg',
         'notes': 'Leading the discussion, 10 minutes. Draw the grid big on the board, without '
                  'numbers. Write the numbers on it only after Answer 1. If anyone doubts a number, '
                  'have them count it: (3,2) is 2 steps from D, (0,2) is 5. Where the numbers come '
                  'from is the next discussion; for now they\'re given.'},

        ask(1, 5, ['At every intersection the robot picks a neighbor to drive to',
                   'Heading toward D doesn\'t always work: the wall is in the way',
                   'What would you want to know about each neighbor to pick the right one?'],
            'd51-wall',
            notes='Students will first say "go toward D". Point at the wall: from S, toward D '
                  'drives straight into it. Then ask what one number about a neighbor would tell '
                  'you for sure that it\'s the right way. Write the numbers on the board grid once '
                  'someone says "how far it is from D".'),
        {'kind': 'bullets', 'title': 'Try it from the robot\'s seat', 'tag': 'Try it',
         'bullets': [
             'Robot\'s-eye view: the same wall grid, seen from on top of the robot',
             'Only the four intersections next to it show',
             'Arrow keys turn and drive. Keep **Show distances** off for now',
             'learningpython.bradhouse.com/tools/robots-eye-view.html',
         ],
         'notes': 'Open it from the link on the Lesson 5-1 page and project it before anyone '
                  'answers, with distances hidden. Have a student drive from S and ask at each '
                  'intersection which neighbor to pick and why; nothing on the screen can tell '
                  'them. After Answer 1, press Show distances and drive again: the neighbor one '
                  'less is always the way, which is Question 2. Keep the mini-map closed, since '
                  'it shows the whole grid. Its Map menu also has a dead end and a long wall.'},
        answer(1, 5, ['**How many steps it is from D**',
                      'Pick the neighbor closest to D, then do it again from there',
                      'Here is the grid with those numbers'],
               rule='**If every intersection had its steps to D, you would always know which way to go.**',
               figure='d51-wall-full'),

        ask(2, 5, ['You\'re on S, numbered 7', 'Which neighbor do you step to first? Why?'],
            'd51-wall-full',
            notes='Let them notice that it goes away from D, and that the numbers say so with '
                  'complete confidence. A rule that heads toward D would walk into the wall here.'),
        answer(2, 5, ['**Up, to (0,1), the 6**',
                      'The only neighbor one step closer to D',
                      'It goes **away** from D, and that\'s right: the wall is in the way'],
               figure='d52-first-step'),

        ask(3, 5, ['Keep stepping', 'How do you choose each step, and when do you stop?'],
            'd52-first-step',
            notes='Ask why the walk can\'t get stuck: every number above 0 has a neighbor one '
                  'less, the first step of its own shortest way to D.'),
        answer(3, 5, ['A 5 always has a neighbor that is a 4: the first step of its shortest way',
                      'So there is always a way down'],
               rule='**Always step to a neighbor one less. Stop at 0, which is D.**',
               figure='d52-walk'),

        ask(4, 5, ['On the way, at (2,2), the 3: two neighbors are both 2',
                   'Which do you step to?'], 'd52-walk',
            notes='Students often think one of them must be "the" answer. Count both routes on '
                  'the board: 7 steps either way.'),
        answer(4, 5, ['**Either one**',
                      'Both lead down to 0 in the same number of steps',
                      'There can be several shortest paths; the number of steps is the same'],
               figure='d52-tie',
               notes='The program will pick whichever neighbor it checks first.'),

        ask(5, 5, ['To plan that path, what did you need to know?',
                   'Did you need to look at the wall, or at where D is?'], 'd52-walk'),
        answer(5, 5, ['**Only the numbers**',
                      'The walk never looked at the wall or at D',
                      'So the real job is **working out the numbers**'],
               rule='**If every intersection has its steps to D, planning the path is easy.**',
               notes='Write the bold sentence on the board. First, write the walk '
                     'down as the list the robot drives; then work out the numbers.'),

        # --- Writing the walk as a path ---
        {'kind': 'code', 'title': 'Writing the walk as a path',
         'lead': 'Each step is an intersection the robot drives **to**. In order, they are the '
                 'path:',
         'code': '[(0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0)]',
         'code_size': 22,
         'callout': 'The start is left out: the robot is already there. So `len(path)` is the '
                    'number of steps, 7',
         'tone': 'teal',
         'notes': 'Same as Module 4\'s compute_manhattan_path. A classmate who picked differently '
                  'at a tie might have [..., (2, 2), (2, 1), (2, 0), (3, 0)]: also 7 steps, also '
                  'right. In Lesson 5-4 students test the planner by checking what must be true '
                  'of any correct answer, not by comparing against one list.'},

        {'kind': 'check',
         'question': 'Walking downhill, you are on an intersection numbered 4. Its open neighbors '
                     'are numbered 3, 3 and 5. Where can you step?',
         'options': ['To either 3: both lead down to the destination in 3 more steps',
                     'Only to the first 3 you check',
                     'To the 5, because it is further from the destination',
                     'Nowhere: two 3s means there is no path'],
         'answer': 0,
         'explanation': 'Any neighbor with one less works. Two choices just means two different '
                        'shortest paths, both correct.'},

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

        ask(1, 5, ['Forget S for a moment',
                   'Which intersections are exactly **1** step from D? Write a 1 on each'],
            'd51-zero',
            notes='Easy on purpose. The real move is that the question is about distance from D, '
                  'not about getting from S. Don\'t mention S again until question 3.'),
        answer(1, 5, ['**(2,3) and (3,2)**', 'D itself is 0'], figure='d51-ones'),

        ask(2, 5, ['Which are exactly **2** steps from D? Write a 2 on each',
                   'How did you find them?'], 'd51-ones-q',
            notes='Someone will say D, by going out and back. Ask: "Do we learn anything by '
                  'writing a 2 on D? We already know it\'s 0." That is the first discovery: only '
                  'number an intersection that has no number yet. Then press on "How did you find '
                  'them?" until someone says you looked at the neighbors of the 1s. Generalize out '
                  'loud and write it on the board: "Every unnumbered neighbor of a 2 gets a 3." '
                  'That sentence is the whole method; underline it.'),
        answer(2, 5, ['**(1,3), (2,2) and (3,1)**',
                      'Look at the neighbors of the 1s',
                      'Only number an intersection with **no number yet**: D stays 0'],
               rule='**Every unnumbered neighbor of a 2 gets a 3.**', figure='d51-twos'),

        ask(3, 5, ['Keep going until S gets a number',
                   'Could there be a shorter way from S to D than S\'s number says?'], 'd51-twos-q',
            notes='Let them argue. The convincing reason: every intersection 2 steps from D was '
                  'numbered before any 3 was written, so if S were fewer steps away, it would '
                  'already have a smaller number.'),
        answer(3, 5, ['**S gets a 6. No shorter way.**',
                      'Everything closer to D was numbered first'],
               rule='**The number on an intersection is its shortest distance to D.**',
               figure='d51-full'),

        ask(4, 5, ['Back to the wall grid: (1,0) and (1,1) blocked, D at (3,0)',
                   'Number it from D yourself. Do you get the numbers you were given?',
                   'Do the blocked intersections need a rule of their own?'], 'd51-wall',
            notes='Cover the numbered grid from the start of the lesson, and give them a couple '
                  'of minutes to number this one on paper while you draw it on the board.'),
        answer(4, 5, ['**The same numbers, and no new rule**',
                      'A blocked intersection never gets a number',
                      'The numbers flow around it: S gets a **7**'],
               figure='d51-wall-full',
               notes='You can now make the numbers the walk needs. Point at the numbers next to S: '
                     'the smaller one is up, away from D. Ask: "This method never looked at where '
                     'S is. Is that a weakness or a strength?" A strength: a rule that heads toward '
                     'D gets stuck behind this wall.'),

        ask(5, 5, ['Why did we number the grid starting from **D**, and not from S?'],
            notes='Ask what would happen had we numbered from S: you would walk downhill from D '
                  'back to S, and then have to turn the list around.'),
        answer(5, 5, ['**So the walk starts where the robot is** and goes forward to D',
                      'The path comes out in driving order',
                      'Bonus: the numbers from D give the way from **any** start']),

        # --- The wave: numbering out from the destination ---
        {'kind': 'figure', 'title': 'Drop a stone in a pond',
         'figure': '/img/lesson-m5-01/pond-ripples.svg',
         'caption': 'The ripples spread out from where the stone lands, the same distance in '
                    'every direction',
         'notes': 'Drop the stone right on the destination: a wave spreads out from that one '
                  'point, the same distance in every direction, and flows around anything in its '
                  'way. On the lesson page, students press Drop the stone.'},

        {'kind': 'figure', 'title': 'Your numbers do the same',
         'figure': '/img/lesson-m5-03/fanout-bfs-from-d.svg',
         'caption': 'Your rule on an 8 by 6 grid with a wall. The wave spreads evenly, even away '
                    'from S.',
         'notes': 'Every intersection one step from D is numbered before any two steps away, and '
                  'the wave bends around both ends of the wall. It never looks at where the start '
                  'is, so here it fills the whole grid. The red line at the end is the walk from '
                  'S. On the lesson page students can step through it.'},

        {'kind': 'steps', 'title': 'What the wave does',
         'steps': [
             'Write **0** on the destination',
             'Every open intersection next to a 0 gets a **1**',
             'Every open intersection next to a 1 that **doesn\'t have a number yet** gets a **2**',
             'Keep going, one step further out each time, until no intersection can get a number',
         ],
         'tag': 'The method',
         'notes': 'The method the class just worked out, written as steps. Then walk from the '
                  'start, always to a neighbor one less. Because the wave moves out one step at a '
                  'time, it\'s called breadth-first search: it goes wide before it goes deep. '
                  'Don\'t bring in a distances table, "infinity" or the to-visit list today: BFS '
                  'doesn\'t need the first two, Module 6 adds them for a reason, and the computer\'s '
                  'way, later in this lesson, turns "look at the neighbors of the 1s" into steps a computer can follow, one '
                  'intersection at a time.'},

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
                  'shape. When the robot finds a new blocked intersection (Lesson 5-5), it plans '
                  'again from scratch, so numbers past S would be out of date anyway. The '
                  'program in Lesson 5-3 lets the wave finish because the loop is simpler, then '
                  'stops it at the start as a last activity.'},

        # --- Discuss · How a computer numbers the grid ---
        {'kind': 'bullets', 'title': 'How a computer numbers the grid', 'tag': 'Discuss',
         'bullets': [
             'You found all the 2s at once, from the **neighbors of the 1s**',
             'A computer does it **one intersection at a time**',
             'It picks one, the **current intersection**, and checks its open neighbors',
             'Each neighbor with **no number yet** gets one more than the current one',
         ],
         'split': 0.55, 'size': 24,
         'figure': FIG + 'dc-visit-d.svg',
         'notes': 'Leading the discussion, 5 minutes. This is where students usually get stuck: '
                  'they can do it by hand, but can\'t see what a program would do. Write the rule '
                  'on the board when it\'s found and leave it up; the steps, the animation and '
                  'the worksheet are all built on it. Use the open 4×4 grid from earlier: S at '
                  '(0,0), D at (3,3). The picture: D is the current intersection, and its two open '
                  'neighbors get a 1.'},

        {'kind': 'bullets', 'title': 'Question', 'tag': 'Discuss',
         'bullets': ['Done: D, then the 1 at (2,3)',
                     'Waiting: (3,2), (1,3) and (2,2)',
                     'Which one should be the **next current intersection**? Why?'],
         'size': 28, 'figure': FIG + 'dc-q1.svg', 'split': 0.55,
         'notes': 'Gray is done (already the current intersection), blue is numbered and waiting. '
                  'Listen for "the other 1" or "the one numbered first". If someone picks a 2, '
                  'follow it: make (2,2) current, then its new 3s, and keep going deep; (3,1) can '
                  'end up with a 4 when it is only 2 steps from D.'},
        {'kind': 'bullets', 'title': 'Answer', 'tag': 'Discuss',
         'bullets': ['**(3,2), the other 1**: it got its number first',
                     'Waiting ones go in the **to-visit list**',
                     'New ones on the **end**; the next current one off the **front**'],
         'size': 28, 'figure': FIG + 'dc-a2.svg', 'split': 0.38,
         'callout': '**Add to the end, take from the front: a queue.**', 'tone': 'green',
         'notes': 'Both 1s take their turn before any 2, so the wave moves out one step at a time. '
                  'A list used this way is called a queue: first in, first out, like a line at a '
                  'store. Making (3,2) current takes it off the front and puts (3,1) on the end. '
                  'Act it out if the room is flat: students in a line, the one at the front sits '
                  'down and sends any unnumbered neighbors to the back.'},

        # --- The steps ---
        {'kind': 'bullets', 'title': 'The steps: number from D',
         'tag': 'The steps',
         'bullets': [
             '**Get ready:** write 0 on the destination, and write it in the first box of the '
             'to-visit list',
             '**Repeat until every filled box is crossed out:**',
             '**1.** Cross out the first box that isn\'t crossed out. Its intersection is now '
             'the current intersection',
             '**2.** For each neighbor of the current intersection, skipping blocked or numbered '
             'ones: **a.** number it, one more than the current one; **b.** write its '
             'coordinates in the next empty box',
         ],
         'size': 22,
         'callout': 'The animation, the worksheet and Lesson 5-3\'s program all follow these steps',
         'tone': 'teal',
         'notes': 'Lesson 5-3\'s skeleton labels its comments with these same steps, so a student '
                  'who can do the worksheet without looking ahead can write the code.'},

        {'kind': 'bullets', 'title': 'The steps: walk downhill',
         'tag': 'The steps',
         'bullets': [
             'If the start has no number, there is **no path**',
             'Otherwise, from the start, keep stepping to a neighbor **one less** until you '
             'reach 0',
             'The intersections you step onto, in order, are the path',
         ],
         'callout': 'All it needs is one number per intersection',
         'tone': 'teal'},

        # --- Watch the computer do it ---
        *step_through(
            '/img/lesson-m5-03/bfs-worksheet-steps-xy.svg', 'Watch the computer do it',
            'Those steps on a 3×3 grid, center blocked, S at (0,0), D at (2,2). Click through: each slide is one '
            'Step on the lesson page. The highlighted step on the right is the one being done, '
            'worded exactly as on the worksheet, and the to-visit list is written in and crossed '
            'out the same way. Each intersection takes two clicks: step 1 (cross out, it becomes '
            'current), then step 2 (number its neighbors). The last slide says why it is the '
            'shortest: every 1 was written before any 2 and every 2 before any 3, so S\'s 4 is '
            'the fewest steps.'),

        {'kind': 'check',
         'question': 'Why does the computer take the next current intersection from the FRONT of '
                     'the to-visit list?',
         'options': ['The front holds the oldest, so everything 1 step away takes its turn before '
                     'anything 2 steps away',
                     'So the search heads toward the start',
                     'It doesn\'t matter: any order gives the right numbers',
                     'So blocked intersections are skipped'],
         'answer': 0,
         'explanation': 'New intersections go on the end, so the front is always the oldest. '
                        'Oldest first means the wave front moves out one step at a time, which is '
                        'what makes every number a shortest distance.'},

        # --- Activity · Number a grid the computer's way ---
        {'kind': 'steps', 'title': 'Number a grid the computer\'s way', 'tag': 'Activity',
         'lead': 'The wave worksheet: 4×4, (2,1) and (2,2) blocked, S at (0,1), D at (3,1).',
         'steps': [
             'Follow the steps exactly, one box at a time: no shortcuts by eye',
             'Check neighbors in the order left, right, down, up',
             'Then draw the path from S and answer the questions at the bottom',
         ],
         'notes': 'Pairs work well: one does the steps, the other reads them aloud and checks that '
                  'nothing is done by eye. The answer key lists the current intersection and what '
                  'it numbered for all 14 rows, and the finished to-visit list. The usual '
                  'mistakes: numbering a neighbor that already has a number (step 2 skips it), and '
                  'taking the next current intersection from the end of the list instead of the '
                  'front. Optional: the Module 5 sample programs have a plain Python program '
                  'that runs these steps and prints each current intersection, the to-visit list '
                  'and the finished grid. Project it, don\'t walk through its code; students '
                  'write it themselves in Lesson 5-3.'},

        {'kind': 'code', 'title': 'Check your worksheet', 'tag': 'Activity',
         'code': ' 3 |   5  4  3  2\n'
                 ' 2 |   6  5  X  1\n'
                 ' 1 |   5  4  X  0\n'
                 ' 0 |   4  3  2  1\n'
                 '    -------------\n'
                 '       0  1  2  3',
         'code_size': 26,
         'callout': 'S is a 5. One path: [(1, 1), (1, 0), (2, 0), (3, 0), (3, 1)]',
         'tone': 'green',
         'notes': 'Going down to (0,0) first is just as right. (0,2) got a 6, bigger than S: the '
                  'wave doesn\'t look for S, it numbers everything it can reach.'},

        {'kind': 'check',
         'question': 'On the worksheet grid, suppose (2,0) and (2,3) were blocked too, so the whole '
                     'column x = 2 is blocked. What happens?',
         'options': ['Every filled box gets crossed out before S gets a number, so there is no '
                     'path',
                     'The wave goes around the wall, so S still gets a number',
                     'The steps never stop',
                     'S gets a 0'],
         'answer': 0,
         'explanation': 'Only the column x = 3 gets numbers. The list runs out without reaching S, '
                        'so the start has no number and there is no path. The program will hand '
                        'back an empty list, [].'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Maps', 'GPS routing', 'Rerouting around a closed road is this problem. Route '
                                     'planners spread a wave of distances through the street '
                                     'map, just like your numbers.'),
             ('Robotics', 'Wavefront planners', 'Many robots spread a wave of numbers out from '
                                                'the goal, then drive downhill from wherever '
                                                'they are.'),
             ('Games', 'Enemy AI', 'Game characters find their way around walls with graph '
                                   'search, many times a second.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Why can\'t Manhattan handle a blocked intersection?',
             'What does a planner need to know to find the path?',
             'Why does the wave start at the destination?',
             'Why is the number on the start the shortest distance?',
             'Why does the next current intersection come from the front of the list?',
             'What happens when the start is walled off?',
         ],
         'next': 'a second worksheet, then the numbers and the neighbors in Python',
         'notes': 'Answers: one fixed route, no idea of obstacles. Every intersection\'s steps to '
                  'the destination; then, from the start, keep stepping to a neighbor one less. So '
                  'the walk starts where the robot is and the path comes out in driving order. '
                  'Everything closer to the destination was numbered first. The front is the '
                  'oldest, so the wave front moves out one step at a time. The list empties '
                  'without reaching it; there is no path. Formative: the worksheet, especially '
                  'that the to-visit list is taken from the front and no intersection is numbered '
                  'twice. Exit tickets: "An intersection already has a 2. You reach it again from '
                  'a 3. What do you write?" (Nothing.) "What would go wrong if the computer took '
                  'the next current intersection from the end of the list?" (The wave would no '
                  'longer move out one step at a time, so the numbers might not be shortest '
                  'distances.) Preview: next lesson starts with a second worksheet on the walk and '
                  'the neighbors, then asks where the program keeps the numbers you wrote.'},
    ],
}
