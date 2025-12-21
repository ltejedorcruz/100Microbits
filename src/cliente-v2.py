import radio
from microbit import *
import math


# Cliente TX de coordenadas a Mesa RX:
def main():
    # Configura un identificador único para este micro:bit
    IDENTIFIER = "CLIENTE_A"

    # Periodo de emisión del mensaje, en milisegundos
    PERIOD = 100

    # Lista para almacenar la ventana de tiempo
    secuencia = []

    # Encender TX
    radio.on()
    radio.config(length=100, queue=32)

    # Potencia máx de TX (0-7)
    radio.config(power=7)

    # Indica que está transmitiendo un cliente
    display.show("C")

    while True:
        # 1. Leer acelerómetro local
        x = accelerometer.get_x()
        y = accelerometer.get_y()
        z = accelerometer.get_z()

        # 2. Calcular magnitud total:
        magnitud = int(math.sqrt(x**2 + y**2 + z**2))
        secuencia.append(magnitud)

        # 10 secuencias:
        if len(secuencia) > 10:
            secuencia.pop(0)

        # 3. Detectar golpe (media de umbrales de magnitud > 1100 para detectarlo)
        # y solo mandar si hay 10 secuencias
        media_mags = sum(secuencia) / len(secuencia)
        if media_mags > 1100 and magnitud > 1100 and len(secuencia) == 10:
            msg = IDENTIFIER + ":" + ",".join(map(str, secuencia))

            for i in range(3):
                radio.send(msg)
                sleep(10)

            display.show("+")
            sleep(200)
            display.show("C")

        sleep(PERIOD)


if __name__ == "__main__":
    main()
