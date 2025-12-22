import radio
from microbit import *
import math


# Mesa RX:
def main():
    # Configura un identificador único para este micro:bit
    IDENTIFIER = "MESA_A"

    # Margen de diferencia permitido para considerar que el movimiento es "igual"
    UMBRAL_DTW = 800            # Similitud de la vibración
    UMBRAL_PW = -50     # Asegura que están en la misma mesa (dBm)

    # Historial de movimientos de la mesa:
    secuencia_mesa = []

    # Encender el RX, aumentar cola de mensajes y su tamaño a 100bytes:
    radio.on()
    radio.config(length=100, queue=32)

    while True:
        display.clear()

        # 1. Capturar magnitud local continuamente
        x = accelerometer.get_x()
        y = accelerometer.get_y()
        z = accelerometer.get_z()

        mag_local = int(math.sqrt(x**2 + y**2 + z**2))
        secuencia_mesa.append(mag_local)

        if len(secuencia_mesa) > 10:
            secuencia_mesa.pop(0)
        elif len(secuencia_mesa) < 10:
            sleep(50)
            continue

        media_mags = sum(secuencia_mesa) / len(secuencia_mesa)

        # Intenta recoger un mensaje que haya llegado al microbit
        # Si no ha llegado ningún mensaje receive_full() devuelve None
        # Si ha llegado un mensaje, receive_full() devuelve una tupla de 3 valores:
        # - una lista de bytes con el mensaje recibido
        # - la potencia de señal recibida, en dBm, entre 0 (potencia máxima)
        # y -255 (potencia mínima)→
        # - una marca de tiempo con el instante en que se recibió el mensaje
        received = radio.receive_full()
        display.show("M")

        # Si recibimos mensaje -> Extraer bien los datos
        if received is not None and media_mags > 1100 and mag_local > 1100:

            # 2. Intentar recibir ráfaga del cliente y extraer datos
            dbm = received[1]  # Potencia de señal
            raw_data = str(received[0][3:], 'utf8')

            # FILTRO 1: ¿Están lo suficientemente cerca?
            if dbm > UMBRAL_PW:
                try:
                    # Ver el formato del mensaje:
                    parts = raw_data.split(':')
                    if len(parts) < 2:
                        raise ValueError

                    # ID del cliente y secuencias de magnitudes del cliente:
                    client_id = parts[0]
                    remote_seq = [int(v) for v in parts[1].split(',')]

                    # FILTRO 2: ¿La vibración del golpe fue igual? (DTW)
                    if len(remote_seq) == len(secuencia_mesa):
                        diff_total = 0
                        for i in range(len(remote_seq)):
                            diff_total += abs(secuencia_mesa[i] - remote_seq[i])
                        diff_promedio = diff_total / 10

                        # Verificar lo cerca que está del microbit de la mesa
                        if diff_promedio < UMBRAL_DTW:
                            display.show(Image.HEART)
                            print(IDENTIFIER, ":", client_id, "->", "PW(dBm):", dbm)
                            sleep(2000)

                # Ignorar mensajes mal formateados y volver a escuchar
                except Exception:
                    pass

        sleep(100)


if __name__ == "__main__":
    main()
