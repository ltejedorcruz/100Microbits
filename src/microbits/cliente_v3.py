import radio
import random
from microbit import *
from utils_microbits import get_mag, check_2_long_press

# Periodo de emisión del mensaje, en milisegundos
PERIOD = 100

# Lista para almacenar la ventana de tiempo
secuencia = []


def set_on(id):
    # id del mensaje para el identificador y msg para pedir id si es necesario:
    temp_id_msg = str(random.randint(1000, 99999))
    msg_req = f"NC:{temp_id_msg}"

    # Pedir identificador único si no tiene (OFF->ON) y se pulsan los dos botones a la vez durante 5s:
    while id == "":
        display.show("?")

        # Enviar solicitud solo si se pulsan los dos botones 5s a la vez:
        if button_a.is_pressed() and button_b.is_pressed() and check_2_long_press(5):
            display.show("+")

            for i in range(10):
                radio.send(msg_req)
                sleep(50)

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

    return id


def set_off(id):
    # Enviar mensaje de desconexión del microbit cliente -> OFF a la API/BS:
    temp_id_msg = str(random.randint(1000, 99999))
    msg_off = f"DC:{temp_id_msg}:{id}"

    received_ack = False
    
    while not received_ack:
        for i in range(10):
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

    while True:
        # Pedir id si NO tiene (OFF->ON):
        if id == "":
            id = set_id(id)

        # Desvincular microbit si está activo (ON->OFF):
        if button_a.is_pressed() and button_b.is_pressed() and check_2_long_press(5):
            set_off(id)
            id = ""
            continue

        # Indica que está transmitiendo un cliente
        display.show("C")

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

            for i in range(3):
                radio.send(msg)
                sleep(10)

            display.show("+")
            sleep(200)
            display.show("C")

        sleep(PERIOD)


if __name__ == "__main__":
    main()
