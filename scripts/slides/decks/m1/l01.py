DECK = {
    'module': 1, 'lesson': 1,
    'doc': 'module-01-driving/lesson-01-meet-the-xrp',
    'title': 'Meet the XRP',
    'slides': [
        {'kind': 'title',
         'objectives': [
             'Name the main parts of the XRP and say what each one does',
             'Connect the robot to XRP Code',
             'Write and run a block program that drives the robot',
             'Start the robot so that its turns come out right',
         ],
         'notes': '50 to 60 minutes, Blockly, no experience needed. Students meet the robot and '
                  'run their first program on it.'},

        {'kind': 'bullets', 'title': 'Watch the robot',
         'bullets': [
             'What makes it move?',
             'How does it know what to do?',
         ],
         'callout': 'Today you\'ll meet your robot and write your first program to make it drive',
         'tone': 'teal',
         'notes': 'Opening hook, 5 minutes. Drive a live robot while you ask. (The lesson page has '
                  'a place for a clip, which isn\'t made yet.) Let students guess before you '
                  'explain anything.'},

        {'kind': 'figure', 'title': 'The parts of the robot',
         'figure': '/img/lesson-01/xrp-parts.png',
         'caption': 'Find each labeled part on your own robot. What do you think each one does?',
         'notes': 'Hardware tour, 10 to 15 minutes with the next slide. Hold up a robot and ask '
                  'what each part is for before you say it.'},

        {'kind': 'bullets', 'title': 'What each part does',
         'bullets': [
             '**Drive motors and wheels:** one motor for each wheel',
             '**Controller:** the robot\'s brain. It holds your program and runs it',
             '**Batteries:** they power everything. When they run low, the robot gets sluggish',
             '**Reflectance sensor:** tells light from dark, like a white floor from black tape',
             '**Rangefinder:** measures the distance to whatever is in front',
             '**Caster:** holds up the back of the robot and rolls any way',
         ],
         'size': 25,
         'notes': 'Only name the sensors for now. They come into play in Module 2.'},

        {'kind': 'check',
         'question': 'Each wheel has its own motor. What can the robot do because of that?',
         'options': ['Carry heavier loads',
                     'Turn, by driving the two wheels differently',
                     'Keep going if one motor breaks',
                     'Drive without batteries'],
         'answer': 1,
         'explanation': 'If one wheel turns faster than the other, the robot curves. Lesson 1-5 is '
                        'all about this.'},

        {'kind': 'bullets', 'title': 'Three blocks for your first program',
         'bullets': [
             '**Wait for button press** waits until you press the button on the robot',
             '**Straight** drives in a straight line',
             ['**cm** is how far', '**Effort** is how hard the motors push, from `0` to `1`'],
             '**Turn** turns on the spot',
             ['**Deg** is how far around: `90` is a quarter turn'],
         ],
         'split': 0.52,
         'figure': [{'name': 'wait_for_button_press'}, {'name': 'straight'}, {'name': 'turn'}],
         'callout': 'The robot runs the blocks from top to bottom, one at a time',
         'tone': 'teal',
         'notes': 'These three blocks are all students need today.'},

        {'kind': 'figure', 'title': 'Predict: where will the robot stop?',
         'figure': './decks/m1/fig/s1-1-two-programs.png',
         'caption': 'Only one number is different. Where does the robot stop after each program?',
         'notes': 'Take a few predictions, and have students show them with a hand or a marker on '
                  'the floor, before the next slide.'},

        {'kind': 'figure', 'title': 'Where the robot stops',
         'figure': './decks/m1/fig/s1-1-first-program.svg', 'still': True,
         'caption': '**A:** 40 cm from the start. **B:** back at the start. A negative number drives '
                    'backward.',
         'notes': 'On the lesson page this is an animation: choose 20 or -20 for the second '
                  'Straight, then press Run. The green dot is where the robot started. In B the '
                  'robot is back on top of it.'},

        {'kind': 'check',
         'question': 'The program is Straight 30, then Straight -10. Where does the robot stop?',
         'options': ['40 cm in front of where it started',
                     '20 cm in front of where it started',
                     '10 cm behind where it started',
                     'Back where it started'],
         'answer': 1,
         'explanation': 'It drives 30 cm forward, then 10 cm back. 30 - 10 = 20.'},

        {'kind': 'bullets', 'title': 'Open XRP Code',
         'bullets': [
             'XRP Code runs in your web browser. There\'s nothing to install',
             'Go to [xrpcode.wpi.edu](https://xrpcode.wpi.edu)',
             'Use **Google Chrome or Microsoft Edge**. Other browsers can\'t connect to the robot',
             'The green **RUN** button sends your program to the robot and starts it',
         ],
         'notes': 'Give a short live tour on the projector: the block palette, the work area and '
                  'the RUN button. (The screen recording on the lesson page isn\'t made yet.)'},

        {'kind': 'bullets', 'title': 'Two ways to connect',
         'bullets': [
             '**USB cable:** use this today',
             ['A new robot needs it the first time, so that XRP Code can set up the software on it'],
             '**Bluetooth:** after that, the robot can connect without a cable',
             ['Every XRP has its own **ID**, shown under the RUN button'],
         ],
         'callout': 'Write the ID on your robot so you can find it in the list',
         'tone': 'orange',
         'notes': 'Do the USB pass first. Connect every robot by cable once, let XRP Code finish '
                  'its update, and label each robot with its ID.\n'
                  'If a robot connects over USB but not wirelessly, charge it first. A running '
                  'program can block the connection: press reset, then connect. On Windows, wait '
                  'about 20 seconds after a dropped connection. Keep a few cables handy that you '
                  'know carry data.'},

        {'kind': 'check',
         'question': 'A classmate built a program in Safari. When they click CONNECT, their robot '
                     'never shows up in the list. What should they do first?',
         'options': ['Replace the robot',
                     'Open XRP Code in Chrome or Edge',
                     'Take some blocks out of the program',
                     'Make an account'],
         'answer': 1,
         'explanation': 'You can build a program in any browser, but only Chrome and Edge can '
                        'connect to the robot.'},

        {'kind': 'figure', 'title': 'How the robot knows which way it faces',
         'figure': './decks/m1/fig/s1-1-heading.svg', 'still': True,
         'caption': 'A sensor called an **IMU** measures how fast the robot is turning. The robot '
                    'adds that up. Right: the robot is sitting still, but the total is drifting.',
         'notes': 'On the lesson page this is an animation: hold Left or Right to turn the robot, '
                  'then switch on Show drift and leave it alone. Ask what would happen to a 90 '
                  'degree turn if the robot thought it was already turning.'},

        {'kind': 'steps', 'title': 'Put the robot down before you switch it on', 'tag': 'Every time',
         'lead': 'For the first few seconds, the robot measures what "not turning" feels like. If '
                 'you\'re holding it then, it learns that wrong, and its turns come out wrong.',
         'lead_h': 0.95,
         'steps': [
             '**Put the robot down** where it will drive',
             '**Switch it on**, or press **reset** if it\'s already on',
             '**Wait a few seconds**, hands off',
             '**Press the button** on the robot to start your program',
         ],
         'notes': 'Start the habit now. When a turn misbehaves in any later lesson, "put it down '
                  'and press reset" is the first thing to try.'},

        {'kind': 'check',
         'question': 'Your program turns 90 degrees. Yesterday it worked. Today every turn is off by '
                     'a different amount. What should you try first?',
         'options': ['Change 90 to a bigger number',
                     'Set the robot down, press reset, and wait a few seconds',
                     'Rebuild the program',
                     'Use two Turn blocks'],
         'answer': 1,
         'explanation': 'The robot was probably moving when it was switched on, so it measured the '
                        'wrong idea of standing still. The program is fine.'},

        {'kind': 'steps', 'title': 'Upload and run it',
         'steps': [
             'Make a new project called **Lesson_1_First_Drive**',
             'Build a program that drives 20 cm forward and comes back',
             'Plug in the USB cable, click **CONNECT**, choose **USB**, and pick your robot',
             'Put the robot on the floor, press **reset**, and wait a few seconds',
             'Click **RUN**. The robot waits',
             'Press the button on the robot',
         ],
         'callout': '**You\'ve succeeded when** the robot drives forward about 20 cm and stops '
                    'close to where it started',
         'tone': 'green',
         'notes': '10 to 15 minutes. Keep everyone on the cable today: it\'s also the USB pass that '
                  'makes Bluetooth possible later. If the robot isn\'t found, the cable is almost '
                  'always one that only charges.'},

        {'kind': 'bullets', 'title': 'If something goes wrong',
         'bullets': [
             '**It isn\'t in the list:** try another cable or USB port, then reload the page',
             '**It doesn\'t move:** charge the batteries, then click **RUN** again',
             '**It isn\'t quite 20 cm:** that\'s fine. The floor and the batteries change it a little',
             '**Bluetooth can\'t find it:** charge it, press **reset**, and check that you\'re in '
             'Chrome or Edge',
         ],
         'notes': 'Leave this up while students work.'},

        {'kind': 'steps', 'title': 'Make it your own',
         'steps': [
             '**Go farther:** drive 30 cm out and back',
             '**Change the effort:** try `0.3`, then `0.8`. Does it change how **far** the robot '
             'goes, how **fast**, or both? Measure before you decide',
             '**Add a turn:** put a **Turn** between the two Straight blocks. What path does the '
             'robot make now?',
             '**Challenge:** drive a square and end where you started. Try something, watch, and '
             'adjust',
         ],
         'notes': 'Lesson 1-2 picks up at the challenge, so don\'t give the square away.\n'
                  'More challenge: measure the distance at Effort 0.3, 0.5, 0.7 and 1.0, and report '
                  'what changes. More support: give them a project with the blocks in place and '
                  'have them change only the cm number.'},

        {'kind': 'cards', 'title': 'Real-world connections',
         'cards': [
             ('Warehouses', 'Delivery robots',
              'They carry shelves around on two driven wheels, just like your XRP.'),
             ('Homes', 'Robot vacuums', 'They drive, turn and sense what\'s in the way.'),
             ('Space', 'Mars rovers',
              'They\'re too far away to steer live, so they\'re sent a program and run it on their '
              'own.'),
         ]},

        {'kind': 'wrapup',
         'questions': [
             'Which part of the robot runs your program?',
             'In what order do blocks run?',
             'What do you do before you press the button on the robot, and why?',
         ],
         'next': 'the same three blocks, used to draw shapes',
         'notes': 'Answers:\n1. The controller.\n2. Top to bottom. Each one finishes before the '
                  'next starts.\n3. Put it down, switch it on or press reset, and wait a few '
                  'seconds. It\'s measuring what standing still feels like.'},
    ],
}
