# robot.py after Lesson 2-7 (class track): every skeleton
# through Lesson 2-7 pasted in, nothing written yet.

from XRPLib.reflectance import Reflectance
from XRPLib.differential_drive import DifferentialDrive
from XRPLib.board import Board
import time
import random

reflectance = Reflectance.get_default_reflectance()
drivetrain = DifferentialDrive.get_default_differential_drive()
board = Board.get_default_board()


# ===== LINE SENSOR (Lesson 2-7, class version) =====
# One LineSensor object owns the reflectance sensor and its
# threshold, and answers questions about the line: how far off
# it we are (get_error) and whether we are on a cross or on a
# line at all. Nothing in here drives. Everything that drives,
# from here on, asks this object.

class LineSensor:
    def __init__(self):
        self.reflectance = Reflectance.get_default_reflectance()
        self.threshold = 0.5

    def get_left(self):
        pass

    def get_right(self):
        pass

    def get_error(self):
        pass

    def is_at_cross(self):
        pass

    def is_either_on_line(self):
        pass

sensor = LineSensor()

def test_sensors():
    # prints both readings 50 times, a tenth of a second apart
    for i in range(50):
        print("Left:", sensor.get_left(), "  Right:", sensor.get_right())
        time.sleep(0.1)

def test_drive_to_line():
    # start inside the circle
    # drive forward for as long as the left sensor sees floor
    # stop the motors
    # print the reading that ended the loop
    pass

def test_bounce():
    # loop until someone stops the robot:
    #     decide: is the left sensor on tape?
    #     do one thing if it is, and another if it isn't
    pass


# ===== LINE TRACKING =====
# Drives the robot along the line using the LINE SENSOR
# functions above. Starts with the proportional follower: read
# the error, scale it by KP, steer with arcade(). Grows over
# the module into following to a cross, parking on it, and
# turning to the next line.
BASE_EFFORT = 0.3        # forward speed while following
KP = 0.5                 # gain -- you will tune this

def test_follow():
    # loop until someone stops the robot:
    #     find the error
    #     work out the correction
    #     steer
    #     time.sleep(0.01)
    pass

def test_cross_moving():
    # robot 20-30 cm from a straight line, facing it
    # drive forward until the robot is on a cross
    # stop, and print a message
    pass

# --- Follow to a cross ---
# track_to_intersection() is the follower from test_follow()
# with a reason to stop. It ends with the robot's center on
# the cross, ready to turn.

def track_to_intersection():
    # follow the line until there is a cross
    # stop
    pass

def test_track():
    # start on the circle, facing along it
    track_to_intersection()
    print("Done!")

# ===== RUN =====
board.wait_for_button()
# call ONE test function here
