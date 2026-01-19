import radio
import math
from microbit import *


# Configura un identificador único para este micro:bit
IDENTIFIER = "E"

# Margen de diferencia permitido para considerar que el movimiento es "igual"
UMBRAL_DTW = 800            # Similitud de la vibración
UMBRAL_PW = -50     # Asegura que están en la misma mesa (dBm)

# Historial de movimientos de la mesa:
secuencia_mesa = []

# MESH_REQs creados por esta mesa pendientes por asentir:
msgs_mesh = []

# Cliente en mesa:
clients = []

# Registro de mensajes MESH reenviados:
mesh_reqs = {}
mesh_acks = {}
mesh_dels = {}
MAX_RESENT = 10

# ids de los mensajes ya propagados para un tipo:
ids_sent_mr = []
ids_sent_ma = []
ids_sent_md = []
MAX_IDS = 20


# Magnitud actual:
def get_mag():
    x = accelerometer.get_x()
    y = accelerometer.get_y()
    z = accelerometer.get_z()

    return int(math.sqrt(x**2 + y**2 + z**2))


# Añadir id de mensaje enviado por un tipo:
# Como mucho guardar 20 ids
def add_id_type(id, ids):
    if len(ids) >= MAX_IDS:
        ids.pop(0)
    if id not in ids:
        ids.append(id)


# Eliminar mensaje por id de diccionario -> (MESH...:ID:...):
def del_msg(id, dicc):
    for msg_key in list(dicc.keys()):
        parts = msg_key.split(':')
        if len(parts) > 1:
            current_id = parts[1]
            if current_id == id:
                del dicc[msg_key]
    

# Enviar mensajes de inundación por red mesh:
def send_mesh_packages():

    # MESH REQs de esta mesa:
    for req in msgs_mesh:
        radio.send(req)
        print(req, "->OWN")

    # Inundación con límite de 5 reenvíos incrementando
    for dicc in [mesh_reqs, mesh_acks, mesh_dels]:
        for msg in list(dicc.keys()):

            radio.send(msg)
            dicc[msg] += 1
            print(msg, "->", dicc[msg])

            if dicc[msg] >= MAX_RESENT:
                del dicc[msg]


# Ver si el cliente esta en la mesa o esperando a confirmación:
def verify_same_cli(client_id) -> bool:

    # Ver si ya está asociado a la mesa:
    if client_id in clients:
        return True

    # Ver si se ha mandado algún MESH_REQ de él en esta mesa:
    for i in range(len(msgs_mesh)):
        if (client_id == msgs_mesh[i].split(':')[3]):
            return True

    # Ver si está en mensajes MESH_REQ reenviados:
    for msg in mesh_reqs:
        if (client_id == msg.split(':')[3]):
            return True

    # Ver si está en los MESH_ACK reenviados:
    for msg in mesh_acks:
        if (client_id == msg.split(':')[3]):
            return True

    return False


def manage_clients(raw_msg):
    # Ver el formato del mensaje:
    parts = raw_msg.split(':')
    if len(parts) < 2:
        raise ValueError

    # ID del cliente y secuencias de magnitudes del cliente:
    client_id = parts[0]
    remote_seq = [int(v) for v in parts[1].split(',')]

    # Ver si ya está en la mesa o ha está pendiente de asociarse:
    if not verify_same_cli(client_id):

        # FILTRO 2: ¿La vibración del golpe fue igual? (DTW)
        if len(remote_seq) == len(secuencia_mesa):
            diff_total = 0
            for i in range(len(remote_seq)):
                diff_total += abs(secuencia_mesa[i] - remote_seq[i])
            diff_promedio = diff_total / 10

            # Verificar lo cerca que está del microbit de la mesa
            if diff_promedio < UMBRAL_DTW:
                display.show(Image.HEART)

                # Creamos mensaje MESH: "MESH_REQ:ID_MSG:ORIGEN_mesa:CLIENTE"
                id_msg = str(running_time()) + IDENTIFIER
                msg_mesh = "MR:" + id_msg + ":" + IDENTIFIER
                msg_mesh += ":" + client_id
                msgs_mesh.append(msg_mesh)

                print(IDENTIFIER, ":", client_id)

                # Envío por inundación
                radio.send(msg_mesh)


def manage_mesh(raw_msg):
    parts = raw_msg.split(':')
    # MESH_REQ (hacia mostrador) o MESH_ACK (hacia mesa)
    m_type = parts[0]
    # ID de mensaje MESH
    m_id = parts[1]
    # mesa origen
    m_origen = parts[2]
    # cliente a asociarse
    m_client = parts[3]

    if m_origen != IDENTIFIER:

        # Añadir a diccionarios de red mesh:
        if m_type == "MR" and m_id not in ids_sent_mr:
            # Añadir si NO está en ACKs ni en REQs:
            if raw_msg not in mesh_acks.keys():
                mesh_reqs[raw_msg] = 0
                # Una vez añadido si el cliente estaba en esta mesa asociado
                # es que se ha cambiado de mesa:
                if m_client in clients:
                    clients.remove(m_client)
                # Añadir a mensajes ya propagados:
                add_id_type(m_id, ids_sent_mr)

        elif m_type == "MA" and m_id not in ids_sent_ma:
            # Añadir si está en REQs y eliminarlo de REQs:
            # Si NO estaba en ACKs -> se guarda
            if raw_msg in mesh_reqs.keys():
                del mesh_reqs[raw_msg]
            mesh_acks[raw_msg] = 0
            # Añadir a mensajes ya propagados:
            add_id_type(m_id, ids_sent_ma)

        # Si NO coincide la mesa -> añadir msg para reeenviar
        elif m_type == "MD" and raw_msg not in mesh_dels.keys():
            mesh_dels[raw_msg] = 0
            # Añadir a mensajes ya propagados:
            add_id_type(m_id, ids_sent_md)

    else:

        # Llega el ACK para asociar un cliente a esta mesa:
        if m_type == "MA" and len(msgs_mesh) != 0:

            # Eliminar mensaje MESH REQ y añadir a cliente asociado si es
            for i in range(len(msgs_mesh) - 1, -1, -1):
                if m_client == msgs_mesh[i].split(':')[3].strip():
                    
                    del msgs_mesh[i]

                    if m_client not in clients:
                        clients.append(m_client)

                    display.show(Image.YES)
                    sleep(1000)
                        
                    break
            
        # Si coincide la mesa y el cliente de la mesa -> quitar
        elif m_type == "MD" and m_client in clients:
            clients.remove(m_client)


# Mesa RED MESH y RX de clientes:
def main():
    # Encender el RX, aumentar cola de mensajes y su tamaño a 100bytes:
    radio.on()
    radio.config(length=100, queue=32, channel=7, group=0)

    while True:
        # Reenviar mensajes MESH por inundación:
        send_mesh_packages()

        display.clear()

        mag_local = get_mag()
        secuencia_mesa.append(mag_local)

        if len(secuencia_mesa) > 10:
            secuencia_mesa.pop(0)
        elif len(secuencia_mesa) < 10:
            sleep(50)
            continue

        media_mags = sum(secuencia_mesa) / len(secuencia_mesa)

        # Escuchar info recibida
        received = radio.receive_full()
        display.show("M")

        # Si recibimos mensaje -> Extraer bien los datos
        if received is not None:

            # Intentar recibir ráfaga del cliente y extraer datos
            dbm = received[1]  # Potencia de señal
            raw_msg = str(received[0][3:], 'utf8').strip()

            try:
                # --- CASO A -> CLIENTE intentando asociarse ---
                if "C" == raw_msg[0]:
                    if dbm > UMBRAL_PW and media_mags > 1100 and mag_local > 1100:
                        manage_clients(raw_msg)

                # --- CASO B -> mensaje de la RED MESH ---
                elif 'M' == raw_msg[0]:
                    manage_mesh(raw_msg)

            # Ignorar mensajes mal formateados y volver a escuchar
            except Exception:
                pass

        sleep(100)


if __name__ == "__main__":
    main()
