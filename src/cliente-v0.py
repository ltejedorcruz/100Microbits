import radio
from microbit import *


# Cliente TX:
def main():
    # Configura un identificador único para este micro:bit
    IDENTIFIER = "CLIENTE_A"

    # Periodo de emisión del mensaje, en milisegundos
    PERIOD = 7000

    # Encender TX
    radio.on()

    # Potencia máx de TX (0-7)
    radio.config(power=7)


    while True:
        # Envía su propio tag/identificador
        radio.send(IDENTIFIER)

        # Indica que está transmitiendo
        display.show("T")

        # Borrar display
        sleep(2000)
        display.clear()

        # Ya se han esperado 2000ms desde la TX:
        sleep(PERIOD-2000)


if __name__ == "__main__":
    main()
