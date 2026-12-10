"""Module 5, Lesson 5-1 · Finding the Path by Hand (the discovery version).

Students find the method themselves: a route by eye on the trap map, what to write on each
intersection, free numbering, then two groups' grids compared to find the rule, and a line
of sticky notes taken from the front or the back. Each discussion runs one slide per
question, then one slide with the answer; each question slide's notes hold that step of the
lesson's teacher note. Figures: scripts/figures/g51discover.py (in /img/lesson-m5-01/).
"""

import os
import re

FIG = './decks/m5/fig/'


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


def fig(name):
    """A site figure ('/img/...') as is, or a slide-only figure in decks/m5/fig."""
    return name if name.startswith('/') else FIG + name + '.svg'


def ask(n, total, question, figure=None, notes=None, split=0.55):
    s = {'kind': 'bullets', 'title': f'Question {n} of {total}', 'tag': 'Discuss',
         'bullets': question, 'size': 28}
    if figure:
        s.update(figure=fig(figure), split=split)
    if notes:
        s['notes'] = notes
    return s


def answer(n, total, points, rule=None, figure=None, notes=None, split=0.55):
    s = {'kind': 'bullets', 'title': f'Answer {n} of {total}', 'tag': 'Discuss',
         'bullets': points, 'size': 28}
    if figure:
        s.update(figure=fig(figure), split=split)
    if rule:
        s.update(callout=rule, tone='green')
    if notes:
        s['notes'] = notes
    return s


DECK = {
    'module': 5, 'lesson': 1,
    'doc': 'module-05-pathfinding/lesson-01-finding-the-path-by-hand',
    'title': 'Finding the Path by Hand',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain why the Manhattan algorithm can\'t handle a blocked intersection',
             'Number every intersection with its steps to the destination, and explain why all '
             'the 1s must come before any 2s',
             'Walk downhill from the start and write the walk as a path that leaves the start '
             'out',
             'Number a grid the computer\'s way, taking the next current intersection from the '
             'front of a to-visit list',
         ],
         'notes': '120 to 130 minutes, about three periods, no coding. The method comes from the '
                  'students: ask each question, wait for a group to find the answer, then show '
                  'the answer slide. Works whole class (pairs report back) or in groups of three '
                  '(stop the class at each Discuss slide). Hold back the rule (all the 1s before '
                  'any 2s), the sticky notes taken from the front, and the name breadth-first '
                  'search until a group finds each. Per group: the trap map (one per student), '
                  'Who\'s right? (two pages), sticky notes, the challenge cards, the wave '
                  'worksheet. "Intersection" and "neighbor" are enough today.'},

        # --- Why Manhattan isn't enough ---
        {'kind': 'bullets', 'title': 'Why Manhattan isn\'t enough',
         'bullets': [
             'Your usual route is closed? Your GPS finds a detour',
             'Manhattan knows one strategy: **across, then up or down**',
             'It has no idea of an obstacle, so it drives right into one',
         ],
         'callout': 'Today: you work out a method that finds the way around',
         'tone': 'teal',
         'notes': 'Show a blocked intersection sitting on Manhattan\'s route and let students '
                  'feel that the old algorithm is stuck before you offer anything new.'},

        {'kind': 'table', 'title': 'What each planner does',
         'headers': ['Module', 'Planner', 'What it does'],
         'widths': [2.2, 3.4, 5.8],
         'size': 20,
         'rows': [['4', 'Manhattan',
                   'One fixed route, across then up or down, with no idea of obstacles'],
                  ['5 (this one)', 'The planner you work out today',
                   'The **fewest steps** around blocked intersections'],
                  ['6 (optional)', 'Dijkstra\'s algorithm',
                   'The **fastest** route when some streets are slow']],
         'callout': 'Real maps apps use faster relatives of Dijkstra, A* being the best known',
         'tone': 'teal',
         'notes': 'Manhattan is here to show what the other two fix. Don\'t name today\'s planner '
                  'yet: the class names it once they have found it. If a student asks about '
                  'slow roads: "good question, Module 6."'},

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

        # --- Activity · Get past the wall ---
        {'kind': 'bullets', 'title': 'Get past the wall', 'tag': 'Activity',
         'bullets': [
             'Trap map, Part A. A blocked intersection is out of play',
             '**1.** Draw the shortest route from S to D',
             '**2.** Count its steps',
             '**3.** Write one sentence on how you found it',
         ],
         'figure': '/img/lesson-m5-01/trap-map-xy.svg', 'split': 0.5,
         'notes': '10 minutes. Most groups find the route by trying: head for D, hit the cup, back '
                  'up. That is fine. Write their one-sentence methods on the board and keep them '
                  'up. Ask: "Could the robot follow your sentence? It can only see one '
                  'intersection at a time, not the whole map." Most methods say "go toward D" '
                  'somewhere, and the cup is where that breaks.'},

        {'kind': 'bullets', 'title': 'Check your route', 'tag': 'Activity',
         'bullets': [
             '**9 steps**, over the top of the wall',
             'Heading straight for D walks into the cup: a **dead end**',
             'Without the wall: 5 steps, the **Manhattan distance**',
         ],
         'figure': '/img/lesson-m5-01/trap-map-route-xy.svg', 'split': 0.45,
         'callout': '**Obstacles make paths longer**, so the Manhattan distance is only a lower '
                    'bound',
         'tone': 'teal',
         'notes': 'The Manhattan distance is the steps across plus the steps up or down. Any other '
                  '9-step route is just as right.'},

        {'kind': 'check',
         'question': 'On the trap map the shortest path is 9 steps, but the Manhattan distance '
                     'from S to D is 5. What does that tell you?',
         'options': ['The Manhattan distance is wrong',
                     'With obstacles, the real shortest path can be longer than the Manhattan '
                     'distance',
                     'Obstacles always add exactly 4 steps',
                     'The destination is unreachable'],
         'answer': 1,
         'explanation': 'Manhattan distance is the shortest path with NO obstacles. Blocked '
                        'intersections can force a longer detour, so it becomes a lower bound.'},

        # --- Discuss · What would you write on each intersection? ---
        {'kind': 'bullets', 'title': 'What would you write on each intersection?',
         'tag': 'Discuss',
         'bullets': [
             'Your eyes see the whole map at once',
             'A planner looks at **one intersection at a time** and chooses a neighbor to step '
             'to',
             'Answer each question before you go on',
         ],
         'figure': '/img/lesson-m5-01/trap-map-xy.svg', 'split': 0.5,
         'notes': 'Leading the discussion, 10 minutes. Draw the trap map big on the board, with '
                  'no numbers.'},

        ask(1, 3, ['You\'re at (1,2). "Toward D" sends you into the dead end',
                   'Each neighbor has **one number** on it that tells you for sure which way to '
                   'go',
                   'What is that number?'],
            figure='/img/lesson-m5-01/trap-map-xy.svg',
            notes='Point at (1,2): "toward D" says right, into the cup. If they\'re stuck, ask what '
                  'you\'d want to know about (2,2) before stepping there. Listen for "how far it '
                  'is from D", "how many steps to get there", "if it\'s a dead end".'),
        {'kind': 'bullets', 'title': 'Try it from the robot\'s seat', 'tag': 'Try it',
         'bullets': [
             'Robot\'s-eye view: the trap map, seen from on top of the robot',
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
        answer(1, 3, ['**How many steps it is from there to D**',
                      'Step to the neighbor closest to D, then do it again from there']),

        ask(2, 3, ['Suppose every intersection has its steps to D written on it',
                   'You start on S. How do you choose each step?',
                   'When do you stop?'],
            notes='Someone may say "the smallest neighbor". That works too; one less is the same '
                  'thing, and it is easier to check.'),
        answer(2, 3, ['Always step to a neighbor **one less**',
                      'Stop at **0**, which is D',
                      'The steps you take are the path']),

        ask(3, 3, ['Can that walk lead you into the cup, or get stuck?'],
            figure='/img/lesson-m5-01/trap-map-xy.svg'),
        answer(3, 3, ['**No.** An intersection 8 steps from D always has a neighbor 7 steps from D',
                      'The walk never needs to look at a wall'],
               rule='**If every intersection has its steps to D, planning the path is easy.** '
                    'The real job is the numbers',
               notes='Write the bold sentence on the board. Then ask how to work out the numbers, '
                     'and hand them Part B instead of answering.'),

        # --- Activity · Number the map ---
        {'kind': 'steps', 'title': 'Number the map', 'tag': 'Activity',
         'lead': 'Trap map, Part B.',
         'steps': [
             'On every open intersection, write its number of steps to D',
             'Walk from S: always step to a neighbor one less',
             'Compare your map with another group\'s',
         ],
         'notes': '10 minutes. Let each group use any method, and don\'t correct anyone yet. Some '
                  'count along one route from D and get numbers that are too big; those wrong '
                  'numbers are what the next discussion needs. When groups compare, pair two '
                  'that disagree.'},

        # --- Discuss · Who's right? ---
        {'kind': 'figure', 'title': 'Who\'s right?', 'tag': 'Discuss',
         'figure': '/img/lesson-m5-01/compare-grids-xy.svg',
         'caption': 'Jamie and Riley numbered the same grid from D. Who\'s right?, page 1.',
         'notes': 'Leading the discussion, 15 minutes. Questions 1 to 3 go fast. Spend the time on '
                  'Question 4.'},

        ask(1, 5, ['Where do Jamie and Riley disagree?'],
            figure='/img/lesson-m5-01/compare-grids-xy.svg', split=0.35),
        answer(1, 5, ['On five intersections: **(2,0), (1,0), S, (0,1) and (0,2)**']),

        ask(2, 5, ['Count S\'s steps to D yourself', 'Who is right about S?'],
            figure='/img/lesson-m5-01/compare-grids-xy.svg', split=0.35),
        answer(2, 5, ['**Jamie: 3 steps**, straight along the bottom',
                      'Riley\'s 9 is **a** way to get there, not the fewest steps']),

        ask(3, 5, ['Riley put an **11** on (2,0), right next to D', 'How did Riley number the '
                   'grid?'],
            figure='/img/lesson-m5-01/compare-grids-xy.svg', split=0.35),
        answer(3, 5, ['By walking **one long route** from D and counting',
                      'Riley\'s numbers say how far along that route, not how close to D'],
               figure='/img/lesson-m5-01/compare-grids-diff-xy.svg', split=0.35),

        ask(4, 5, ['Write a rule for numbering', 'The first number you write on an intersection '
                   'is **always right**', 'You **never** change a number'],
            notes='Let groups write rules and test them on the ring. "Pick the smaller number" '
                  'fixes Riley but means changing numbers; push for a rule that never changes one. '
                  'If a group asks how to find "the 2s", ask where the 1s\' neighbors are.'),
        answer(4, 5, ['Each new number goes on an unnumbered neighbor of the last ones',
                      'An intersection keeps the first number it gets: anything found later is '
                      'further out'],
               rule='**Number all the 1s before any 2s, all the 2s before any 3s.**',
               notes='Underline the rule on the board and keep it up for the rest of the lesson.'),

        ask(5, 5, ['Number your trap map again with the rule',
                   'Did any of your numbers change?', 'What does S get?']),
        answer(5, 5, ['**S gets 9**: the same count as your route in Part A',
                      'Numbers changed? Your first method counted along a route, like Riley'],
               figure='/img/lesson-m5-01/trap-map-numbered-xy.svg', split=0.45,
               notes='Point at (2,2), the dead end, which also gets a 9. The walk from S, a 9, '
                     'never steps onto another 9, so the cup can\'t catch it. A blocked '
                     'intersection never gets a number, and the rule needs nothing extra for '
                     'walls.'),

        # --- Writing the walk as a path ---
        {'kind': 'figure', 'title': 'Writing the walk as a path',
         'figure': '/img/lesson-m5-01/trap-map-walk-xy.svg',
         'caption': 'From S, always to a neighbor one less. At S there are two 8s: either way is 9 '
                    'steps.',
         'notes': 'Each step of the walk is an intersection the robot drives to.'},

        {'kind': 'code', 'title': 'Writing the walk as a path',
         'lead': 'Each step is an intersection the robot drives **to**. In order, they are the '
                 'path:',
         'code': '[(1, 2), (1, 3), (1, 4), (2, 4), (3, 4),\n (4, 4), (5, 4), (5, 3), (5, 2)]',
         'code_size': 22,
         'callout': 'The start is left out: the robot is already there. So `len(path)` is the '
                    'number of steps, 9',
         'tone': 'teal',
         'notes': 'Same as Module 4\'s compute_manhattan_path. A classmate who went up from S '
                  'first might have [(0, 3), (0, 4), (1, 4), ...]: also 9 steps, also right. In '
                  'Lesson 5-4 students test the planner by checking what must be true of any '
                  'correct answer, not by comparing against one list.'},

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

        # --- Activity · Challenge cards ---
        {'kind': 'figure', 'title': 'Challenge cards', 'tag': 'Activity',
         'figure': '/img/lesson-m5-01/challenge-cards-xy.svg',
         'caption': 'On each card: number from D with your rule, walk from S, answer the card\'s '
                    'question.',
         'notes': '10 minutes. Each card is a case the program in Lesson 5-3 must handle: ties, no '
                  'path, a detour much longer than the Manhattan distance, and a trip of zero '
                  'steps. Groups that finish early can make a card for another group. The key '
                  'has every number.'},

        {'kind': 'bullets', 'title': 'Check your cards', 'tag': 'Activity',
         'bullets': [
             '**1 · Two ways:** S is 6, and several 6-step routes exist. All are right',
             '**2 · Walled in:** S never gets a number, so there is **no path**',
             '**3 · Right next door:** 8 steps, though S and D are only 2 apart',
             '**4 · Already there:** S is D, so its number is 0 and the path is **empty**',
         ],
         'size': 24},

        # --- The wave ---
        {'kind': 'figure', 'title': 'Drop a stone in a pond',
         'figure': '/img/lesson-m5-01/pond-ripples.svg',
         'caption': 'The ripples spread out from where the stone lands, the same distance in '
                    'every direction',
         'notes': 'Drop the stone right on the destination: a wave spreads out from that one '
                  'point, the same distance in every direction, and flows around anything in its '
                  'way. On the lesson page, students press Drop the stone.'},

        {'kind': 'figure', 'title': 'Your numbers did the same',
         'figure': '/img/lesson-m5-03/fanout-bfs-from-d.svg',
         'caption': 'Your rule on an 8 by 6 grid with a wall. The wave spreads evenly, even away '
                    'from S.',
         'notes': 'Every intersection one step from D is numbered before any two steps away, and '
                  'the wave bends around both ends of the wall. It never looks at where the start '
                  'is, so here it fills the whole grid. The red line at the end is the walk from '
                  'S. On the lesson page students can step through it.'},

        {'kind': 'bullets', 'title': 'A name for your method',
         'bullets': [
             'Your rule: all the 1s, then all the 2s, then all the 3s',
             'Nobody\'s number ever changes',
             'It spreads out one step at a time: wide before deep',
         ],
         'callout': 'It\'s called **breadth-first search**',
         'tone': 'green',
         'notes': 'Name it now, once the class has found it. Don\'t bring in a distances table or '
                  '"infinity": BFS doesn\'t need them, and Module 6 adds them for a reason.'},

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

        # --- Activity · Keep a line ---
        {'kind': 'figure', 'title': 'Keep a line', 'tag': 'Activity',
         'figure': '/img/lesson-m5-01/sticky-line.svg',
         'caption': 'A computer looks at one intersection at a time: the current intersection. '
                    'Which is next? Keep a line of sticky notes.',
         'notes': 'By hand you found all the 2s at once. A computer can\'t.'},

        {'kind': 'steps', 'title': 'Keep a line', 'tag': 'Activity',
         'lead': 'Who\'s right?, page 2: the ring grid again.',
         'steps': [
             'Write 0 on D. Write (3, 0) on a sticky note: that is the line',
             'Take one note from the line (**front** or **back**, as your teacher says). It is '
             'the current intersection',
             'Each open neighbor with no number: write one more, and add a note for it to the '
             '**back**',
             'Keep going until the line is empty',
         ],
         'size': 22,
         'notes': '15 minutes. Half the groups take from the front, half from the back, and don\'t '
                  'tell them which half you expect to be right. Notes go on a desk in a row so the '
                  'whole group can see the line. The back groups get S = 9, Riley\'s mistake, '
                  'without counting a route on purpose; that surprise is the point. In Lesson 5-3 '
                  'the same bug is pop() in place of pop(0).'},

        # --- Discuss · Front or back? ---
        ask(1, 2, ['Compare your group\'s grid with the others',
                   'Which end gives Jamie\'s numbers?', 'Which gives Riley\'s?'],
            notes='Leading the discussion, 5 minutes. Put one front grid and one back grid side by '
                  'side on the board.'),
        answer(1, 2, ['**Front:** Jamie\'s numbers, S is 3',
                      '**Back:** Riley\'s S of 9'],
               figure='/img/lesson-m5-01/front-vs-back-xy.svg', split=0.35),

        ask(2, 2, ['Why does the front follow your rule from "Who\'s right?"'],
            notes='Let the class find the reason before you name anything; then give the names '
                  'to-visit list and queue.'),
        answer(2, 2, ['New notes go on the back, so the **front is always the oldest**',
                      'Every 1 is taken before any 2: all the 1s before any 2s',
                      'The back is the newest: it follows one route outward, like Riley',
                      'This line is the **to-visit list**'],
               rule='**Add to the back, take from the front: a queue.**',
               notes='A queue is first in, first out, like a line at a store.'),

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
         'callout': 'Your rule plus your line of sticky notes. The worksheet and Lesson 5-3\'s '
                    'program follow these steps',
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
             'What number on each intersection lets a planner find the path?',
             'Why must all the 1s come before any 2s?',
             'Why does the next current intersection come from the front of the to-visit list?',
             'What happens when the start is walled off?',
         ],
         'next': 'a second worksheet, then the numbers and the neighbors in Python',
         'notes': 'Answers: one fixed route, no idea of obstacles. Its steps to the destination; '
                  'then, from the start, keep stepping to a neighbor one less. Then the first '
                  'number an intersection gets is already its fewest steps, and no number ever '
                  'has to change. New ones go on the back, so the front is the oldest; taking from '
                  'the back follows one long route, like Riley. The list empties without reaching '
                  'it, so there is no path. Exit tickets: "An intersection already has a 2. You '
                  'reach it again from a 3. What do you write?" (Nothing.) "What would go wrong if '
                  'the computer took the next current intersection from the back of the list?" '
                  '(It would follow one route outward, like Riley, and numbers could be too big.) '
                  'Preview: next lesson starts with a second worksheet on the walk and the '
                  'neighbors, then asks where the program keeps the numbers you wrote.'},
    ],
}
