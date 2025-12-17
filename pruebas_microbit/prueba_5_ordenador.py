import time
import serial
import serial.tools.list_ports as list_ports

PID_MICROBIT = 516
VID_MICROBIT = 3368
TIMEOUT = 0.1

# Look for serial port where micro:bit is connected
def find_comport(pid, vid, baud):
    ''' return a serial port '''

    ser_port = serial.Serial(timeout=TIMEOUT)
    ser_port.baudrate = baud
    ports = list(list_ports.comports())

    print('scanning ports')

    for p in ports:
        print('port: {}'.format(p))
        try:
            print('pid: {} vid: {}'.format(p.pid, p.vid))
        except AttributeError:
            continue

        if (p.pid == pid) and (p.vid == vid):
            print('found target device pid: {} vid: {} port: {}'.format(p.pid, p.vid, p.device))
            ser_port.port = str(p.device)
            return ser_port
    return None


def main():
    print('looking for microbit')
    ser_micro = find_comport(PID_MICROBIT, VID_MICROBIT, 115200)

    if not ser_micro:
        print('microbit not found')
        return
    
    print('opening and monitoring microbit port')
    ser_micro.open()
    count = 0

    while True:
        time.sleep (0.1)

        # Has the micro:bit sent any bytes?
        line = ser_micro.readline().decode('utf-8')
        if line:
            print(line)

        # From time to time send an 'X' to micro:bit
        if count % 10 == 9:
            ser_micro.write('X'.encode('utf-8'))
        count += 1

    ser_micro.close()

if __name__ == "__main__":
    main()