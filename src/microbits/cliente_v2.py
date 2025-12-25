import radio
from microbit import *
from utils_microbits import get_mag


# Configura un identificador único para este micro:bit
IDENTIFIER = "CLIENTE_A"

# Periodo de emisión del mensaje, en milisegundos
PERIOD = 100

# Lista para almacenar la ventana de tiempo
secuencia = []


# Cliente TX de coordenadas a Mesa RX:
def main():
    # Encender TX
    radio.on()
    radio.config(length=100, queue=32, channel=7, group=0)

    # Potencia máx de TX (0-7)
    radio.config(power=7)

    # Indica que está transmitiendo un cliente
    display.show("C")

    while True:
        # Calcular magnitud total:
        magnitud = get_mag()
        secuencia.append(magnitud)

        # 10 secuencias:
        if len(secuencia) > 10:
            secuencia.pop(0)

        # Detectar golpe (media de umbrales de magnitud > 1100 para detectarlo)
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
