"""Module 4, Lesson 4-3 · The Planner: Every Direction. Grid: scripts/figures/stills/m4a.js."""

FIG = './decks/m4/fig/'

DECK = {
    'module': 4, 'lesson': 3,
    'doc': 'module-04-manhattan/lesson-03-the-planner-every-direction',
    'title': 'The Planner: Every Direction',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Work out the right answer by hand before you run the code',
             'Compare two lists in one line',
             'Write a test that says PASS or FAIL',
             'Plan a path between any two intersections',
         ],
         'notes': '45 to 55 minutes, robot on the desk. Students make an answer key, write a test '
                  'that checks it, then add the west and south loops until every test passes.'},

        {'kind': 'bullets', 'title': 'Today: the other two directions',
         'bullets': [
             'Your planner can only go east and north',
             'Today it learns **west and south**',
         ],
         'callout': 'First you\'ll write a **test** that tells you when every path is right',
         'tone': 'teal', 'size': 32},

        # --- Answer key ---
        {'kind': 'table', 'title': 'Make your answer key', 'tag': 'Activity',
         'lead': 'Work out these five paths by hand: across first, then up or down. The start isn\'t '
                 'part of the path.',
         'headers': ['Test', 'From, to', 'Expected path'],
         'widths': [2, 2.6, 5.4], 'row_h': 0.68, 'size': 22,
         'rows': [['Leg 1', '(0, 0) to (2, 3)', ''],
                  ['Leg 2', '(2, 3) to (1, 0)', ''],
                  ['Same column', '(2, 0) to (2, 3)', ''],
                  ['Same row', '(0, 2) to (3, 2)', ''],
                  ['Same spot', '(1, 1) to (1, 1)', '']],
         'notes': 'About 10 minutes. Students check themselves with the animation on the lesson '
                  'page: click any two intersections, and step through the path.'},

        {'kind': 'bullets', 'title': 'Four rules: question', 'tag': 'Discuss',
         'bullets': [
             'The planner on the lesson page has four rules: east, west, north, south',
             'For one trip, **how many of them ever do anything?**',
             'What do the others do?',
         ],
         'size': 30,
         'notes': 'Let students step through two or three trips on the page first. It counts how '
                  'many times each rule is used.'},

        {'kind': 'table', 'title': 'Check your answer key', 'tag': 'Activity',
         'headers': ['Test', 'Expected path'],
         'widths': [2.4, 7.6], 'row_h': 0.72, 'size': 24,
         'rows': [['Leg 1', '`[(1, 0), (2, 0), (2, 1), (2, 2), (2, 3)]`'],
                  ['Leg 2', '`[(1, 3), (1, 2), (1, 1), (1, 0)]`'],
                  ['Same column', '`[(2, 1), (2, 2), (2, 3)]`'],
                  ['Same row', '`[(1, 2), (2, 2), (3, 2)]`'],
                  ['Same spot', '`[]`']],
         'notes': 'Look at every sheet before the class goes on. A wrong key sends a student hunting '
                  'for a bug that isn\'t there.'},

        {'kind': 'bullets', 'title': 'Four rules: answer', 'tag': 'Discuss',
         'bullets': [
             '**At most two** do anything: one for x and one for y',
             'The others stop before they start',
             'So same column, same row and same spot need nothing special',
         ],
         'figure': FIG + 's4-3-leg2-done.svg', 'split': 0.5, 'size': 28,
         'notes': 'The picture is Leg 2: west once, then south three times. East and north do '
                  'nothing.'},

        # --- Step 1 ---
        {'kind': 'code', 'title': 'Step 1 · A test that checks itself', 'tag': 'Activity',
         'lead': '`==` asks whether two things are equal, and it works on whole lists.',
         'code': '''
expected = [(1, 0), (2, 0)]
path = [(1, 0), (2, 0)]
if path == expected:
    print("PASS")
else:
    print("FAIL")
''',
         'code_size': 24,
         'callout': '**Predict** PASS or FAIL. Then try `[(2, 0), (1, 0)]`, `[(1, 0)]` and `[]` for '
                    '`path`.',
         'tone': 'orange',
         'notes': 'On the lesson page this is an animation: choose one of the four lists for line 2 '
                  'and press Run.'},

        {'kind': 'table', 'title': 'Step 1 · When are two lists equal?', 'tag': 'Activity',
         'lead': '`expected` is `[(1, 0), (2, 0)]`',
         'headers': ['`path`', 'It prints'],
         'widths': [6, 4], 'row_h': 0.65, 'size': 24,
         'rows': [['`[(1, 0), (2, 0)]`', '`PASS`'],
                  ['`[(2, 0), (1, 0)]`', '`FAIL`'],
                  ['`[(1, 0)]`', '`FAIL`'],
                  ['`[]`', '`FAIL`']],
         'callout': 'When they hold the same things, in the same order, and the same number of them',
         'tone': 'green'},

        {'kind': 'code', 'title': 'Step 1 · Add run_test()', 'tag': 'Activity',
         'lead': 'Put it below `compute_manhattan_path()`:',
         'code': '''
def run_test(test_name, start, destination, expected):
    """Plan start -> destination and compare the result
    with expected; print test_name with PASS or FAIL."""
    actual = compute_manhattan_path(start, destination)
    if actual == expected:
        print(test_name, "- PASS")
    else:
        print(test_name, "- FAIL")
        print("  Expected:", expected)
        print("  Actual:  ", actual)
''',
         'code_size': 22,
         'notes': 'Keep run_test(). Module 5 uses it again.'},

        {'kind': 'code', 'title': 'Step 1 · A new test_planner()', 'tag': 'Activity',
         'lead': 'Put this in place of the old one, and type **your** paths into the empty lists:',
         'code': '''
def test_planner():
    # expected = your answer key, traced by hand
    run_test("Leg 1",       (0, 0), (2, 3), [(1, 0), (2, 0), (2, 1), (2, 2), (2, 3)])
    run_test("Leg 2",       (2, 3), (1, 0), [])   # your answer key
    run_test("Same column", (2, 0), (2, 3), [])   # your answer key
    run_test("Same row",    (0, 2), (3, 2), [])   # your answer key
    run_test("Same spot",   (1, 1), (1, 1), [])   # your answer key
''',
         'code_size': 17,
         'callout': 'Don\'t copy what the program prints. Then the test would only say that the '
                    'program agrees with itself.',
         'tone': 'orange',
         'notes': 'Watch for the student who runs the code first and pastes its output into '
                  'expected.'},

        # --- Step 2 ---
        {'kind': 'bullets', 'title': 'Step 2 · Run the test before the fix', 'tag': 'Activity',
         'bullets': [
             'Set the run line to `test_planner()`',
             'You\'ve only written east and north',
         ],
         'callout': '**Predict:** which tests will pass?',
         'tone': 'orange', 'size': 32,
         'notes': 'Running the test before the fix is on purpose. Students see a FAIL that says what '
                  'to write, and then watch it change.'},

        {'kind': 'code', 'title': 'Step 2 · Check your output', 'tag': 'Activity',
         'code': '''
computing path from: (0, 0) to: (2, 3)
Leg 1 - PASS
computing path from: (2, 3) to: (1, 0)
Leg 2 - FAIL
  Expected: [(1, 3), (1, 2), (1, 1), (1, 0)]
  Actual:   []
computing path from: (2, 0) to: (2, 3)
Same column - PASS
computing path from: (0, 2) to: (3, 2)
Same row - PASS
computing path from: (1, 1) to: (1, 1)
Same spot - PASS
''',
         'code_size': 18,
         'callout': 'The one FAIL tells you what\'s missing',
         'tone': 'green'},

        # --- Step 3 ---
        {'kind': 'code', 'title': 'Step 3 · Write west and south', 'tag': 'Activity',
         'lead': 'Add these two comments, and write a loop under each one. Your east and north loops '
                 'are the model.\n**West** goes between east and north. **South** goes after north, '
                 'before `return path`.',
         'lead_h': 1.5,
         'code': '''
    # West: copy east, flip < to > and + to -

    # South: copy north, flip < to > and + to -
''',
         'code_size': 24,
         'callout': 'Run the test after **each** loop. **Predict:** what will Leg 2 say when only '
                    'west is done?',
         'tone': 'orange',
         'notes': 'West goes between east and north so the path still goes across first. With only '
                  'west done, Leg 2 still says FAIL, and Actual is [(1, 3)]. If someone reaches for '
                  'if and else, ask what a while loop does when its condition is False at the '
                  'start.'},

        {'kind': 'bullets', 'title': 'Step 3 · With only west done', 'tag': 'Activity', 'size': 30,
         'bullets': [
             'Leg 2 still says FAIL, with `Actual: [(1, 3)]`',
             'The path goes west one block and stops, because nothing goes south yet',
         ],
         'notes': 'Show this after they\'ve run it with only west. Then they add south.'},

        {'kind': 'table', 'title': 'Step 3 · If Leg 2 still says FAIL', 'tag': 'Activity',
         'lead': 'You\'ve succeeded when you see **five PASS lines**. If not, compare `Actual:` with '
                 '`Expected:`',
         'headers': ['Actual', 'What to check'],
         'widths': [3.6, 6.4], 'row_h': 0.75, 'size': 23,
         'rows': [['It starts with (2, 3)', 'The start is in the path. Look at the order of the lines in your west loop'],
                  ['It stays on the start\'s row', 'The south loop never ran. Check its `>`'],
                  ['It never finishes', 'Press Stop. A loop is stepping the wrong way']],
         'notes': 'A student who is stuck can print (x, y) right after each append(), watch which '
                  'loop ran, and take the prints out again.'},

        {'kind': 'code', 'title': 'Step 3 · Check your loops', 'tag': 'Activity',
         'lead': 'West goes between east and north. South goes after north.',
         'code': '''
    # West: copy east, flip < to > and + to -
    while x > dest_x:
        x = x - 1
        path.append((x, y))

    # South: copy north, flip < to > and + to -
    while y > dest_y:
        y = y - 1
        path.append((x, y))
''',
         'code_size': 22,
         'notes': 'Show this after they pass all five tests. The whole planner is in the page\'s '
                  'teacher mode.'},

        {'kind': 'steps', 'title': 'Your planner makes three promises', 'tag': 'Remember',
         'steps': [
             'The start is never in the path',
             'The path ends at the destination',
             'If the robot is already there, the path is empty',
         ],
         'size': 28,
         'notes': 'Every planner in this course makes the same three.'},

        {'kind': 'check',
         'question': 'A classmate gets `[(3, 3), (2, 3), (1, 2), (1, 1), (1, 0)]` for the trip from '
                     '(3, 3) to (1, 0). What went wrong?',
         'options': ['Nothing. It ends at the destination',
                     'The west loop appends before it subtracts 1 from x',
                     'The south loop ran before the west loop',
                     'The destination is backwards'],
         'answer': 1,
         'explanation': 'The start is in the path, which breaks the first promise, and (1, 3) is '
                        'missing. Each spot going west was recorded one step too early.'},

        # --- Step 4 ---
        {'kind': 'bullets', 'title': 'Step 4 · Run the main program', 'tag': 'Activity',
         'bullets': [
             'Set the run line back to `test_delivery()`',
             'The last line should be `new position: (0, 0) heading: 0`',
             'The five paths should have 5, 4, 3, 2 and 4 intersections',
         ],
         'size': 30,
         'notes': 'The heading stays 0, because the driver is still a stub.'},

        {'kind': 'check',
         'question': 'For a trip that goes west and north, how many of the four loops run?',
         'options': ['All four', 'Two', 'One', 'None'],
         'answer': 1,
         'explanation': 'West and north. The conditions of the other two are False the first time '
                        'they\'re checked, so Python skips them.'},

        {'kind': 'bullets', 'title': 'Challenge', 'tag': 'Activity',
         'bullets': [
             'Change only the **order** of the loops, so the robot goes up or down first and then '
             'across',
             'How many tests fail? Which ones still pass, and why?',
             'Then put the loops back',
         ],
         'size': 30,
         'notes': 'Leg 1 and Leg 2 fail. The other three pass, because each of them moves in one '
                  'direction or none. The new paths are just as short, but they aren\'t the ones in '
                  'the answer key.'},

        {'kind': 'bullets', 'title': 'Optional: unit tests, and a planner class', 'tag': 'Optional',
         'bullets': [
             '`test_planner()` is a set of **unit tests**. Each one checks one small piece of a '
             'program on its own, against an answer worked out separately.',
             'If you did the class extensions in Module 2, you can write the planner as a class, '
             '`Manhattan`',
         ],
         'size': 28,
         'notes': 'Nothing later depends on either one. Both are at the end of the lesson page, with '
                  'the class outline to paste and a check for it. Students who write the class use '
                  'planner.compute_path( wherever a lesson says compute_manhattan_path(.'},

        {'kind': 'cards',
         'cards': [
             ('Software', 'Tests come first',
              'Many programmers write the test before the code. When it says PASS, they\'re done.'),
             ('Space', 'Check it on the ground',
              'Mars rover drives are planned and checked on Earth before they\'re sent to the '
              'rover.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Where does a test\'s expected path come from?',
             'Why doesn\'t the planner need an `if`?',
             'What are the planner\'s three promises?',
         ],
         'next': 'the driver',
         'notes': 'Answers: 1. From your own hand trace, before you run the code. 2. A loop whose '
                  'condition starts out False never runs, so only the right loops do anything. '
                  '3. The start isn\'t in the path. It ends at the destination. It\'s empty if the '
                  'robot is already there. Exit ticket: write the run_test() line for a trip from '
                  '(3, 0) to (1, 1). The expected path is [(2, 0), (1, 0), (1, 1)].'},
    ],
}
