from microbit import *
import radio


def receive():
    received = radio.receive()
    if received:
        # Envía al puerto serie (PC):
        print(received)
        display.show("R")
        sleep(100)


def send():
    if uart.any():
        msg_pc = uart.readline().decode('utf-8').strip()
        if msg_pc:
            radio.send(msg_pc)
            display.show("S")
            sleep(100)


def main():
    # Configuración igual a las mesas
    radio.on()
    radio.config(channel=7, group=0, length=100)

    # Comunicación con el PC
    uart.init(baudrate=115200)

    display.show("G")

    while True:
        # Radio -> PC
        receive()

        # PC -> Radio
        send()

        display.show("G")


if __name__ == "__main__":
    main()
