import radio
from microbit import *


# Mesa RX:
def main():
    # Configura un identificador único para este micro:bit
    IDENTIFIER = "MESA_A"

    # Encender el RX:
    radio.on()

    while True:
        # Escuchar después de 1s después de haber recibido
        sleep(1000)

        # Intenta recoger un mensaje que haya llegado al microbit
        # Si no ha llegado ningún mensaje receive_full() devuelve None
        # Si ha llegado un mensaje, receive_full() devuelve una tupla de 3 valores:
        # - una lista de bytes con el mensaje recibido
        # - la potencia de señal recibida, en dBm, entre 0 (potencia máxima) y -255 (potencia mínima)→
        # - una marca de tiempo con el instante en que se recibió el mensaje
        received = radio.receive_full()

        # Si recibimos mensaje -> Muestra en el display el identificador recibido
        if received is not None:
            msg = received[0]

            # Extrae el tag/identificador descartando los 3 primeros bytes
            tag = str(msg[3:], 'utf8')

            # El segundo parámetro de scroll() permite variar la velocidad en que
            # se muestra el texto (por defecto 150, cuanto más bajo más rápido se
            # desplaza el texto)
            display.scroll("ID: " + tag, 80)


if __name__ == "__main__":
    main()
