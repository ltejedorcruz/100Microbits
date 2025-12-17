# This code runs on the micro:bit

from microbit import *

def main():
    uart.init(baudrate=115200)

    while True:
        sleep(500)
        x = accelerometer.get_x()
        y = accelerometer.get_y()
        z = accelerometer.get_z()

        # Sends through serial port
        print("x, y, z:", x, y, z)

        # Has the server sent any bytes?
        msg = uart.read()
        if (msg is not None):
            display.show(str(msg, 'UTF-8'))
            # Sends a msg replying to the one received
            print("ACK: ", str(msg, 'UTF-8'))
        else:
            display.clear()

if __name__ == "__main__":
    main()
