def check_code(question, code, options, answer, explanation, code_size=20, split=0.5):
    """A knowledge check with a program beside it: the question, then the answer."""
    letters = 'ABCD'
    plain = [f'{letters[i]}.  {o}' for i, o in enumerate(options)]
    shown = [f'**{o}**' if i == answer else o for i, o in enumerate(plain)]
    base = {'kind': 'bullets', 'lead': question, 'lead_h': 1.35, 'code': code,
            'code_size': code_size, 'split': split, 'size': 24}
    return [
        dict(base, title='Check your understanding', bullets=plain,
             notes=f'Answer: {letters[answer]}. {explanation}'),
        dict(base, title='Answer', bullets=shown, callout=explanation, tone='green'),
    ]


DECK = {
    'module': 2, 'lesson': 1,
    'doc': 'module-02-line-tracking/lesson-01-reflectance-sensor',
    'title': 'The Reflectance Sensor',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Explain how a reflectance sensor tells black tape from a white floor',
             'Read both sensors in Python',
             'Start `robot.py` and write your first two functions in it',
             'Choose a number that separates tape from floor, using your own robot\'s readings',
         ],
         'notes': '50 to 60 minutes. Each group needs a strip of black tape on a white surface. '
                  'Press the tape down flat, and watch out for sunlight and bright lamps, because '
                  'they change the readings.'},

        {'kind': 'bullets', 'title': 'What does the robot see?',
         'bullets': [
             'Under the front are two small sensors that look at the floor',
             'Each one gives a number from 0 to 1',
         ],
         'split': 0.52,
         'figure': '/img/lesson-m2-01/line-reading-sim-still.svg',
         'crop': (0.0, 0.125, 0.324, 0.82),
         'callout': '**Predict:** which gives the bigger number, the white floor or the black tape?',
         'tone': 'teal',
         'notes': 'Take a vote before anyone drags the robot. On the lesson page this is an '
                  'animation: drag the robot across the tape and watch both numbers.'},

        {'kind': 'bullets', 'title': 'One high, one low',
         'bullets': [
             'Drag the robot across the tape on the lesson page',
             'Can you put it where **one** sensor reads high and the other reads low?',
             'What do you know about the robot when that happens?',
         ],
         'notes': 'Let students find both places: tape under the left sensor, and tape under the '
                  'right one. The next slide shows the readings.'},

        {'kind': 'figure', 'title': 'More black, bigger number',
         'figure': '/img/lesson-m2-01/line-reading-sim-still.svg',
         'caption': 'When only one sensor reads high, you know which side of the robot the tape is on.',
         'notes': 'That is why there are two sensors. These are three moments from the animation on '
                  'the lesson page.'},

        {'kind': 'figure', 'title': 'Why does it work that way?',
         'figure': '/img/lesson-m2-01/reflectance-sensor.svg',
         'caption': 'A small light with a light detector beside it. White bounces most of the light '
                    'back, and black soaks it up.',
         'notes': 'Turn a robot over and show the two sensors. A sensor doesn\'t see color. It only '
                  'measures how much light comes back.'},

        {'kind': 'check',
         'question': 'A sensor reads 0.75 over a dark blue sticker. What does that tell you?',
         'options': ['The sensor is broken, because the sticker is not black',
                     'Not much light came back, so the sensor treats it like tape',
                     'The sensor can see blue', 'The robot is moving'],
         'answer': 1,
         'explanation': 'The sensor only measures how much light comes back. Anything dark gives a '
                        'big number.'},

        {'kind': 'code', 'title': 'Reading the sensors in Python',
         'lead': 'Type this into a new file and run it with the robot on the floor.',
         'lead_h': 0.65,
         'code': '''from XRPLib.reflectance import Reflectance
from XRPLib.board import Board

reflectance = Reflectance.get_default_reflectance()
board = Board.get_default_board()

board.wait_for_button()
print("Left:", reflectance.get_left())
print("Right:", reflectance.get_right())''',
         'code_size': 20,
         'callout': 'Now slide the robot onto the tape. What happens to the numbers? Why?',
         'tone': 'teal',
         'notes': 'The same three steps as the drivetrain in Lesson 1-8: import, make the object, '
                  'use it. Let students slide the robot and see that nothing changes.'},

        {'kind': 'bullets', 'title': 'Why don\'t the numbers change?',
         'bullets': [
             'The program read each sensor **once**, printed two numbers, and ended',
             'It\'s a photo, not a video',
         ],
         'callout': 'To watch the numbers change, the program has to keep reading.',
         'tone': 'green',
         'notes': 'Ask how they would make the program read fifty times. They know the for loop '
                  'from Module 1.'},

        {'kind': 'code', 'title': 'A loop needs a short wait',
         'lead': 'A loop is so fast that fifty readings are over before you can move the robot. '
                 'Wait a little on every pass:',
         'lead_h': 1.1,
         'code': '''import time

time.sleep(0.1)     # wait a tenth of a second''',
         'code_size': 24,
         'callout': '`time` comes with Python. `sleep()` pauses the program for that many seconds.',
         'tone': 'teal',
         'notes': 'This is the last time a wait belongs in a program for its own sake. From here on '
                  'the robot moves until it senses something.'},

        {'kind': 'code', 'title': 'Start `robot.py`',
         'lead': 'This is the file you\'ll keep. Make a new file called `robot.py` and paste this in:',
         'lead_h': 0.65,
         'code': '''from XRPLib.reflectance import Reflectance
from XRPLib.differential_drive import DifferentialDrive
from XRPLib.board import Board
import time

reflectance = Reflectance.get_default_reflectance()
drivetrain = DifferentialDrive.get_default_differential_drive()
board = Board.get_default_board()


# ===== RUN =====
board.wait_for_button()
# call ONE test function here''',
         'code_size': 19,
         'notes': 'Everyone can copy this from the lesson page. If a student ever loses the file, '
                  'the robot.py templates page on the site has a copy for every lesson.'},

        {'kind': 'bullets', 'title': 'Two rules that keep the file working',
         'bullets': [
             '**New code goes above** `RUN`**.** Python reads from the top, so everything has to be '
             'defined before the last lines use it.',
             '`RUN` **calls one test at a time.** Change the call when you work on something else.',
         ],
         'notes': 'Make these two rules a habit today. They\'re what keeps the file readable in '
                  'Module 5.'},

        {'kind': 'code', 'title': 'Paste above `RUN`: the skeleton', 'tag': 'Activity',
         'code': '''# ===== LINE SENSOR =====
# Reads the two reflectance sensors and answers questions
# about them. Starts here with the two raw readings; over this
# module it grows to answer "how far off the line am I?" and
# "am I on a line? on a cross?" Nothing in here drives.
# Everything that drives asks these functions instead of the
# hardware.

def get_left():
    # return the left reflectance reading
    pass  # placeholder: delete when you write the body

def get_right():
    # return the right reflectance reading
    pass  # placeholder: delete when you write the body''',
         'code_size': 18,
         'notes': 'Each lesson gives a skeleton. The comments say what each part has to do, and '
                  'students write the Python. This slide and the next are one paste on the lesson '
                  'page.'},

        {'kind': 'code', 'title': 'The skeleton\'s test', 'tag': 'Activity',
         'lead': 'The test is already written. It calls your two functions.',
         'lead_h': 0.7,
         'code': '''def test_sensors():
    # prints both readings 50 times, a tenth of a second apart
    for i in range(50):
        print("Left:", get_left(), "  Right:", get_right())
        time.sleep(0.1)''',
         'code_size': 21,
         'callout': 'A function can\'t be empty, so `pass` holds the place. It does nothing.',
         'tone': 'teal'},

        {'kind': 'bullets', 'title': 'Step 1 · Run it before you write anything', 'tag': 'Activity',
         'bullets': [
             'Put `test_sensors()` under `RUN` and run it',
             'What does it print?',
         ],
         'notes': 'It prints Left: None   Right: None, fifty times. Let students ask what None is.'},

        {'kind': 'bullets', 'title': 'What is `None`?',
         'bullets': [
             '`None` is Python\'s word for "nothing"',
             'A function that ends without a `return` hands back `None`',
         ],
         'callout': '`None` where you expected a number? Look for a missing `return`.',
         'tone': 'green'},

        {'kind': 'steps', 'title': 'Step 2 · Write both functions',
         'steps': [
             'Write `get_left()` and `get_right()`. Each one is a single line.',
             'Run the test again and slide the robot slowly across the tape',
         ],
         'callout': '**You\'ve succeeded when** the numbers follow the robot: one side goes up '
                    'first, and then the other.',
         'tone': 'green',
         'notes': 'The sensors should sit a few millimeters above the floor. The test runs for '
                  'about five seconds, so have the robot ready beside the tape.'},

        {'kind': 'code', 'title': 'Check your two functions',
         'code': '''def get_left():
    return reflectance.get_left()

def get_right():
    return reflectance.get_right()''',
         'code_size': 24,
         'callout': '`get_left()` is **your** function. `reflectance.get_left()` belongs to the sensor.',
         'tone': 'green',
         'notes': 'Show this only after students have run the test. Why wrap one line in a function? '
                  'From here on, every program asks for a reading by this name, and only this one '
                  'place knows how the sensor works. These two never change again, through Module 6.'},

        *check_code('A student\'s test prints `Left: None` every time, even on the tape. What is '
                    'missing?',
                    '''def get_left():
    reflectance.get_left()''',
                    ['The robot has to be moving', 'The word return', 'A time.sleep()',
                     'A second sensor'], 1,
                    'The function reads the sensor and then throws the number away. `return` hands '
                    'it back.', code_size=22),

        {'kind': 'table', 'title': 'Where does tape begin?  Step 1 · Collect readings',
         'tag': 'Activity',
         'lead': 'Is a number floor, or tape? Run `test_sensors()` and write down three readings '
                 'from each place.',
         'headers': ['Place', '1st', '2nd', '3rd'],
         'widths': [4, 1.6, 1.6, 1.6],
         'row_h': 0.9,
         'size': 24,
         'rows': [['Both sensors on the floor', '____', '____', '____'],
                  ['Both sensors on the tape', '____', '____', '____']],
         'notes': 'Students write in the table on paper or in a notebook. Move the robot between '
                  'readings, so the numbers differ a little.'},

        {'kind': 'bullets', 'title': 'Step 2 · Choose your number', 'tag': 'Activity',
         'bullets': [
             'Pick one number so that every floor reading is **below** it and every tape reading is '
             '**above** it',
             'Leave as much room as you can on both sides',
             'How did you choose it?',
         ],
         'notes': 'Have two or three groups explain how they chose before you show the next slide.'},

        {'kind': 'bullets', 'title': 'One good way to choose',
         'bullets': [
             'Take your **highest** floor reading and your **lowest** tape reading, and go halfway '
             'between',
             'The number that separates two things is called a **threshold**',
             'Measuring your own values instead of guessing is called **calibrating**',
             'Write your threshold down. You\'ll need it in every lesson of this module.',
         ],
         'size': 26,
         'callout': 'threshold = (highest floor reading + lowest tape reading) ÷ 2',
         'tone': 'green',
         'notes': 'Why not just use 0.5? It\'s a fair first guess, but a shiny floor, faded tape or '
                  'a bright lamp can move it. Students who measure get a line follower that works in '
                  'Lesson 2-5.\n\nCommon slip: averaging all six numbers. It works here, but not if '
                  'one side has more readings than the other.'},

        {'kind': 'check',
         'question': 'Floor readings go up to 0.30, and tape readings go down to 0.70. Which '
                     'threshold leaves the most room for mistakes?',
         'options': ['0.30', '0.35', '0.50', '0.70'],
         'answer': 2,
         'explanation': '0.50 is halfway, 0.20 away from both. A threshold of 0.35 would call a '
                        'slightly dark patch of floor tape.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Stores', 'Barcode scanners',
              'They read light and dark bars the way your sensor reads tape.'),
             ('Warehouses', 'Robots on lines', 'Some warehouse robots follow tape on the floor.'),
             ('Hospitals', 'Pulse sensors',
              'A clip shines light through your finger and measures how much gets through.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Does a big reading mean light or dark?',
             'Your function prints `None`. What do you look for?',
             'How do you choose a threshold?',
         ],
         'next': 'Lesson 2-2 drives the robot until it finds the tape',
         'notes': 'Answers: 1. Dark. Less light came back. 2. A missing return. 3. Halfway between '
                  'the highest floor reading and the lowest tape reading.\n\n'
                  'Exit ticket: floor readings are 0.18 to 0.24, and tape readings are 0.76 to 0.85. '
                  'Choose a threshold. (0.50)'},
    ],
}
