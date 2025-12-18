import radio
from microbit import *
import math


# Mesa RX:
def main():
    # Configura un identificador único para este micro:bit
    # IDENTIFIER = "MESA_A"

    # Margen de diferencia permitido para considerar que el movimiento es "igual"
    UMBRAL_DTW = 150            # Similitud de la vibración
    UMBRAL_PROXIMIDAD = -65     # Asegura que están en la misma mesa (dBm)

    # Historial de movimientos de la mesa:
    secuencia_mesa = []

    # Encender el RX:
    radio.on()

    while True:
        # Escuchar cada 50ms
        sleep(50)

        # 1. Capturar magnitud local continuamente
        x = accelerometer.get_x()
        y = accelerometer.get_y()
        z = accelerometer.get_z()

        mag_local = int(math.sqrt(x**2 + y**2 + z**2))
        secuencia_mesa.append(mag_local)

        if len(secuencia_mesa) > 10:
            secuencia_mesa.pop(0)

        # Intenta recoger un mensaje que haya llegado al microbit
        # Si no ha llegado ningún mensaje receive_full() devuelve None
        # Si ha llegado un mensaje, receive_full() devuelve una tupla de 3 valores:
        # - una lista de bytes con el mensaje recibido
        # - la potencia de señal recibida, en dBm, entre 0 (potencia máxima)
        # y -255 (potencia mínima)→
        # - una marca de tiempo con el instante en que se recibió el mensaje
        received = radio.receive_full()

        # Si recibimos mensaje -> Extraer bien los datos
        if received is not None:

            # 2. Intentar recibir ráfaga del cliente y extraer datos
            dbm = received[1]  # Potencia de señal
            raw_data = str(received[0][3:], 'utf8')

            # FILTRO 1: ¿Están lo suficientemente cerca?
            if dbm > UMBRAL_PROXIMIDAD:
                try:

                    # ID del cliente y secuencias de magnitudes del cliente:
                    client_id, data = raw_data.split(':')
                    remote_seq = [int(v) for v in data.split(',')]

                    # FILTRO 2: ¿La vibración del golpe fue igual? (DTW)
                    diff_total = 0
                    for i in range(10):
                        diferencia = abs(secuencia_mesa[i] - remote_seq[i])
                        diff_total += diferencia

                    if diff_total < UMBRAL_DTW:
                        display.show(Image.HEART)
                        print("CONECTADO:", client_id, "Cercanía (dBm):", dbm)
                        sleep(2000)
                        display.clear()

                # Ignorar mensajes mal formateados y volver a escuchar
                except Exception:
                    pass


if __name__ == "__main__":
    main()
