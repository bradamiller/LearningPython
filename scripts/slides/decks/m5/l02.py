"""Module 5, Lesson 5-2 · Finding the Path.

Both discussions ("Where's the path?" and "How a computer numbers the grid") run one
slide per question, then one slide with the answer. Each question slide's notes
hold that step of the lesson's teacher note. Grids: fig/make_discuss_grids.py.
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
    'module': 5, 'lesson': 2,
    'doc': 'module-05-pathfinding/lesson-02-finding-the-path',
    'title': 'Finding the Path',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Write the walk downhill as a path, and explain why the path leaves the start '
             'out',
             'Explain why the wave starts at the destination',
             'Explain why the computer takes the next current intersection from the front of a '
             'to-visit list',
             'Number a grid by hand exactly as the computer does',
         ],
         'notes': '50 to 55 minutes, no coding. Two discussions, the step-through and the '
                  'worksheet: about 5, 15, 10 and 20 minutes. If time is short, keep "How a '
                  'computer numbers the grid" and the worksheet; the step-through can be shown '
                  'once on the projector.'},

        {'kind': 'bullets', 'title': 'From numbers to a path',
         'bullets': [
             'Lesson 5-1: with every intersection\'s steps to D, the path is easy',
             'Today: write the walk down as the robot\'s **path**',
             'And how would a computer number the grid?',
         ],
         'callout': 'You\'ll number a grid the computer\'s way on a worksheet: Lesson 5-5 turns '
                    'its steps into Python',
         'tone': 'teal'},

        # --- Discuss · Two questions about the walk ---
        {'kind': 'bullets', 'title': 'Two questions about the walk', 'tag': 'Discuss',
         'bullets': [
             'The grid you numbered in Lesson 5-1: the wall at (1,0) and (1,1)',
             'D at (3,0) is 0; S at (0,0) got a **7**',
             'The walk from S: up, away from D, along the top, down to D',
         ],
         'split': 0.55,
         'figure': FIG + 'd52-walk.svg',
         'notes': 'Leading the discussion, 5 minutes. Put the numbered wall grid from the end of '
                  'Lesson 5-1 back on the board, and draw the walk on it.'},

        ask(1, 2, ['At one intersection, two neighbors have the same smaller number',
                   'Which do you step to?'], 'd52-walk',
            notes='Look at (2,2), the 3: its neighbors (3,2) and (2,1) are both 2.'),
        answer(1, 2, ['**Either one**',
                      'Both lead down to 0 in the same number of steps',
                      'There can be several shortest paths; the number of steps is the same'],
               figure='d52-tie'),

        ask(2, 2, ['Why did we number the grid starting from **D**, and not from S?'],
            notes='Ask what would happen had we numbered from S: you would walk downhill from D '
                  'back to S, and then have to turn the list around.'),
        answer(2, 2, ['**So the walk starts where the robot is** and goes forward to D',
                      'The path comes out in driving order',
                      'Bonus: the numbers from D give the way from **any** start']),

        # --- Walking downhill ---
        {'kind': 'code', 'title': 'Walking downhill',
         'lead': 'Each step is an intersection the robot drives **to**. In order, they are the '
                 'path:',
         'code': '[(0, 1), (0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0)]',
         'code_size': 22,
         'callout': 'The start is left out: the robot is already there. So `len(path)` is the '
                    'number of steps, 7',
         'tone': 'teal',
         'notes': 'Same as Module 4\'s compute_manhattan_path. A classmate who picked differently '
                  'at a tie might have [..., (2, 2), (2, 1), (2, 0), (3, 0)]: also 7 steps, also '
                  'right. In Lesson 5-6 students test the planner by checking what must be true '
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
         'notes': 'Leading the bridge, 10 to 15 minutes: the most important ten minutes in the '
                  'module. This is where students usually get stuck: they can do it by hand, but '
                  'can\'t see what a program would do. Each answer is one piece of the program, so '
                  'write each on the board as it\'s found, in words, and leave it up for the rest '
                  'of the lesson. Use the open 4×4 grid from Lesson 5-1: S at (0,0), D at (3,3). '
                  'The picture: D is the current intersection, and its two open neighbors get a 1.'},

        ask(1, 4, ['Done: D, then the 1 at (2,3)',
                   'Waiting: (3,2), (1,3) and (2,2)',
                   'Which one should be the **next current intersection**? Why?'], 'dc-q1',
            notes='Gray is done (already the current intersection), blue is numbered and waiting. '
                  'Listen for "the other 1" or "the one numbered first". If someone picks a 2, '
                  'follow it: make (2,2) current, then its new 3s, and keep going deep; (3,1) can '
                  'end up with a 4 when it is only 2 steps from D.'),
        answer(1, 4, ['**(3,2), the other 1**',
                      'It got its number first',
                      'Both 1s take their turn before any 2, so the wave moves out one step at a '
                      'time'],
               rule='**Take turns in the order the numbers were written.**',
               figure='dc-a1'),

        ask(2, 4, ['The computer must remember which intersections are **waiting**, in order',
                   'How could it write them down?',
                   'Where does a newly numbered one go? Where does the next current one come '
                   'from?'], 'dc-q1'),
        answer(2, 4, ['**A list: the to-visit list**',
                      'A newly numbered intersection goes on the **end**',
                      'The next current intersection comes off the **front**'],
               rule='**Add to the end, take from the front: a queue.**',
               figure='dc-a2', split=0.38,
               notes='A list used this way is called a queue: first in, first out, like a line at a '
                     'store. Making (3,2) current takes it off the front and puts (3,1) on the end. '
                     'Act it out if the room is flat: students in a line, the one at the front sits '
                     'down and sends any unnumbered neighbors to the back.'),

        ask(3, 4, ['How does the computer know it has **finished** numbering the grid?']),
        answer(3, 4, ['**When the to-visit list is empty**',
                      'Every intersection it can reach has its number'],
               figure='dc-a3',
               notes='The wave could stop once S had a number (Lesson 5-1\'s last check); the '
                     'computer just lets the wave finish, which keeps the loop simple and on a '
                     '4×4 grid costs nothing.'),

        ask(4, 4, ['To walk downhill from S, what does the computer need to know about each '
                   'intersection?', 'Does it need anything else?'], 'dc-full'),
        answer(4, 4, ['**Just its number**',
                      'The walk only looks for a neighbor one less',
                      'Nothing else needs remembering'],
               figure='dc-walk',
               notes='Say this plainly; students expect something more complicated, and it\'s why '
                     'the code in Lesson 5-5 is short.'),

        # --- Watch the computer do it ---
        *step_through(
            '/img/lesson-m5-03/bfs-worksheet-steps-xy.svg', 'Watch the computer do it',
            '3×3 grid, center blocked, S at (0,0), D at (2,2). Click through: each slide is one '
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
         'callout': 'The worksheet and the program in Lesson 5-5 both follow these exact steps',
         'tone': 'teal',
         'notes': 'Lesson 5-5\'s skeleton labels its comments with these same steps, so a student '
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

        {'kind': 'check',
         'question': 'Which step makes sure no intersection is ever numbered twice?',
         'options': ['Step 2 skips neighbors that already have a number',
                     'Step 1 crosses out the first box',
                     'Stopping when every filled box is crossed out',
                     'Walking downhill from the start'],
         'answer': 0,
         'explanation': 'A neighbor that already has a number is skipped. That is the '
                        'numbered-once rule from Lesson 5-1.'},

        {'kind': 'check',
         'question': 'What makes sure everything 1 step from the destination is numbered before '
                     'anything 2 steps away?',
         'options': ['Step 2b writes new intersections at the end of the list, and step 1 takes '
                     'from the front',
                     'Stopping when every filled box is crossed out',
                     'Skipping blocked neighbors',
                     'Walking downhill from the start'],
         'answer': 0,
         'explanation': 'Writing at the end and taking from the front means the oldest always '
                        'goes next, so the wave front moves out one step at a time.'},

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
                  'front.'},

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

        # --- Check your paper against the computer ---
        {'kind': 'bullets', 'title': 'Check against the computer',
         'bullets': [
             'Your teacher\'s demonstration program runs the worksheet\'s steps',
             'It prints each current intersection and the to-visit list after it',
             'Then the grid of numbers you just checked',
         ],
         'callout': 'If your worksheet matches, you ran the algorithm the way the computer does',
         'tone': 'green',
         'notes': 'The program is in the Module 5 sample programs. It is plain Python, no robot '
                  'and no XRPLib, so it runs on any laptop or in XRP Code with the robot '
                  'connected. Project it rather than handing it out, since Lesson 5-5 has students '
                  'write bfs_distances() and the walk themselves. Don\'t walk through its code: '
                  'Lessons 5-3 to 5-5 get there one step at a time. Nothing goes into robot.py '
                  'yet.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Robotics', 'Wavefront planners', 'Many robots spread a wave of numbers out from '
                                                'the goal, then drive downhill from wherever '
                                                'they are.'),
             ('Graphics', 'Paint-bucket fill', 'The fill tool spreads out from where you click '
                                               'with a to-visit list, like the wave.'),
             ('Puzzles', 'Maze solvers', 'Flood the maze from the exit, then walk downhill from '
                                         'the entrance.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'How do you get the path from the numbers?',
             'Why does the wave start at the destination?',
             'Why does the next current intersection come from the front of the list?',
             'What happens when the start is walled off?',
         ],
         'next': 'what the program has to remember, and the grid as a graph',
         'notes': 'Answers: from the start, keep stepping to a neighbor one less until you reach '
                  '0. So the walk starts where the robot is and the path comes out in driving '
                  'order. The front is the oldest, so the wave front moves out one step at a time. '
                  'The list empties without reaching it; there is no path. Formative: the '
                  'worksheet, especially that the to-visit list is taken from the front and no '
                  'intersection is numbered twice. Exit ticket: "What would go wrong if the '
                  'computer took the next current intersection from the end of the list instead '
                  'of the front?" (The wave '
                  'front would no longer move out one step at a time, so the numbers might not be '
                  'shortest distances, and the walk could take a longer route.) Preview: next '
                  'lesson asks what the program has to remember for each part; that\'s where the '
                  'grid becomes a graph and Python\'s dictionary comes in.'},
    ],
}
