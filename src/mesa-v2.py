import radio
from microbit import *
import math

# Enviar mensajes de inundación por red mesh:
def send_mesh_packages(mesh_acks, mesh_reqs, confirmacion, msg_mesh):



# Ver si el cliente esta en la mesa o esperando a confirmación:
def verify_same_cli(client_id, msgs_mesh):



# Mesa RX:
def main():
    # Configura un identificador único para este micro:bit
    IDENTIFIER = "MESA_A"
    # Índice de la mesa:
    ID = IDENTIFIER[-1]

    # Margen de diferencia permitido para considerar que el movimiento es "igual"
    UMBRAL_DTW = 800            # Similitud de la vibración
    UMBRAL_PW = -50     # Asegura que están en la misma mesa (dBm)

    # Historial de movimientos de la mesa:
    secuencia_mesa = []

    # Estado para saber si estamos esperando confirmación del mostrador
    # Siempre que falte uno o más por confirmar -> True
    confirmacion = False
    msgs_mesh = []

    # Registro de mensajes MESH reenviados:
    mesh_reqs = {}
    mesh_acks = {}

    # Encender el RX, aumentar cola de mensajes y su tamaño a 100bytes:
    radio.on()
    radio.config(length=100, queue=32, channel=7, group=0)

    while True:
        # Reenviar mensajes MESH por inundación:
        send_mesh_packages(mesh_acks, mesh_reqs, confirmacion, msg_mesh)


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

            # --- CASO A -> CLIENTE intentando asociarse ---
            if "CLIENTE_" in raw_data and dbm > UMBRAL_PW:
                try:
                    # Ver el formato del mensaje:
                    parts = raw_data.split(':')
                    if len(parts) < 2:
                        raise ValueError

                    # ID del cliente y secuencias de magnitudes del cliente:
                    client_id = parts[0]
                    remote_seq = [int(v) for v in parts[1].split(',')]

                    # Ver si ya está en la mesa o ha está pendiente de aociarse:
                    if !verify_same_cli(client_id, msgs_mesh):

                        # FILTRO 2: ¿La vibración del golpe fue igual? (DTW)
                        if len(remote_seq) == len(secuencia_mesa):
                            diff_total = 0
                            for i in range(len(remote_seq)):
                                diff_total += abs(secuencia_mesa[i] - remote_seq[i])
                            diff_promedio = diff_total / 10

                            # Verificar lo cerca que está del microbit de la mesa
                            if diff_promedio < UMBRAL_DTW:
                                display.show(Image.HEART)

                                # Creamos mensaje MESH: "MESH_REQ:ID_MSG:ORIGEN:CLIENTE"
                                id_msg = str(running_time()) + ID
                                msg_mesh = "MESH_REQ:" + id_msg + ":" + IDENTIFIER + ":" + client_id
                                msgs_mesh.append(msg_mesh)

                                print(IDENTIFIER, ":", client_id, "->", "PW(dBm):", dbm)

                                # Envío por inundación
                                radio.send(msg_mesh)
                                confirmacion = True

                # Ignorar mensajes mal formateados y volver a escuchar
                except Exception:
                    pass

            # --- CASO B -> mensaje de la RED MESH ---
            elif "MESH_" in raw_data:
                parts = raw_data.split(':')
                # MESH_REQ (hacia mostrador) o MESH_ACK (hacia mesa)
                m_type = parts[0]
                # ID de mensaje MESH
                m_id = parts[1]
                # mesa origen
                m_origen = parts[2]
                # cliente a asociarse
                m_client =parts[3]

                if m_origen != IDENTIFIER:

                    # Añadir a diccionarios de red mesh:
                    if m_type == "MESH_REQ" and m_id not in mesh_reqs:
                        if m_id not in mesh_acks:
                            mesh_reqs[m_id] = 0
                    elif m_type == "MESH_ACK" and m_id not in mesh_acks:
                        if m_id in mesh_reqs:
                            del mesh_reqs[m_id]
                        mesh_acks[m_id] = 0

                else:

                    if elif m_type == "MESH_ACK" and len(msgs_mesh) > 0:

                        for i in range(len(msgs_mesh)):
                            if (m_client == msgs_mesh[i].split(':')[3]):
                                del msgs_mesh[i]

                        if len(msgs_mesh) == 0:
                            confirmacion = False

        sleep(100)


if __name__ == "__main__":
    main()
