import radio
import random
import math
from microbit import *

# Periodo de emisión del mensaje, en milisegundos
PERIOD = 100

# Lista para almacenar la ventana de tiempo
secuencia = []

# Ráfaga de mensajes a enviar:
burst = 3

# Magnitud actual:
def get_mag():
    x = accelerometer.get_x()
    y = accelerometer.get_y()
    z = accelerometer.get_z()

    return int(math.sqrt(x**2 + y**2 + z**2))


# Dos btoones A+B pulsados durante 'seconds' segundos:
def check_2_long_press(seconds):

    if not (button_a.is_pressed() and button_b.is_pressed()):
        return False

    start_time = running_time()
    target_ms = seconds * 1000

    # Mientras se mantengan pulsados ambos...
    while button_a.is_pressed() and button_b.is_pressed():
        elapsed = running_time() - start_time

        # TRUE: Si hemos superado el tiempo
        if elapsed >= target_ms:
            return True

        sleep(30)  # Pequeña pausa para estabilidad

    # Si salimos del bucle es que soltó los botones antes de tiempo
    return False


def set_on(id):
    # id del mensaje para el identificador y msg para pedir id si es necesario:
    temp_id_msg = str(random.randint(1000, 99999))
    msg_req = "NC:" + temp_id_msg

    # Pedir identificador único si no tiene (OFF->ON)
    # y se pulsan los dos botones a la vez durante 3s:
    while id == "":

        # Enviar solicitud solo si se pulsan los dos botones 3s a la vez:
        if button_a.is_pressed() and button_b.is_pressed() and check_2_long_press(3):
            display.show("+")

            for i in range(burst):
                radio.send(msg_req)
                sleep(50)
            display.show("C")

            # Ventana para escuchar respuesta:
            start_wait = running_time()
            while running_time() - start_wait < 2000:

                received = radio.receive()

                if received is not None:
                    parts = received.split(":")
                    # Verificamos formato y que el temp_uid sea el nuestro
                    if len(parts) >= 3 and parts[0] == "NC" and parts[1] == temp_id_msg:

                        # Asignamos el ID recibido de la API:
                        id = parts[2]

                        display.show(Image.YES)
                        sleep(1000)
                        break

                sleep(20)

        # Si hemos recibido ya el ID -> salimos del bucle:
        if id != "":
            break

        sleep(50)

    return id


def set_off(id):
    # Enviar mensaje de desconexión del microbit cliente -> OFF a la API/BS:
    temp_id_msg = str(random.randint(1000, 99999))
    msg_off = "DC:" + temp_id_msg + ":" + id

    received_ack = False

    while not received_ack:
        for i in range(burst):
            radio.send(msg_off)
            sleep(50)

        start_wait = running_time()
        while running_time() - start_wait < 2000:

            received = radio.receive()

            if received is not None:
                parts = received.split(":")

                # Verificamos formato y que el temp_uid sea el nuestro
                if len(parts) >= 3 and parts[0] == "DC" and parts[1] == temp_id_msg:

                    received_ack = True
                    break

            sleep(20)

    display.show(Image.NO)
    sleep(1000)


# Cliente TX de coordenadas a Mesa RX:
def main():
    # Identificador del microbit cliente entre los clientes:
    id = ""

    # Encender TX
    radio.on()
    radio.config(length=100, queue=32, channel=7, group=0)

    # Potencia máx de TX (0-7)
    radio.config(power=7)

    display.show("C")

    while True:
        # Pedir id si NO tiene (OFF->ON):
        if id == "":
            id = set_on(id)
            display.show(id)

        # Desvincular microbit si está activo (ON->OFF) solo si -> dos botones 3s:
        if button_a.is_pressed() and button_b.is_pressed() and check_2_long_press(3):
            set_off(id)
            id = ""
            display.show("C")
            continue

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
            msg = id + ":" + ",".join(map(str, secuencia))

            for i in range(burst):
                radio.send(msg)
                sleep(10)

            display.show("+")
            sleep(200)
            display.show(id)

        sleep(PERIOD)


if __name__ == "__main__":
    main()
