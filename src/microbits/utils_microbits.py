from microbit import *
import math


# Magnitud actual:
def get_mag():
    x = accelerometer.get_x()
    y = accelerometer.get_y()
    z = accelerometer.get_z()

    return int(math.sqrt(x**2 + y**2 + z**2))
