import serial
import time
import serial.tools.list_ports as list_ports

# Configuración del micro:bit
PID_MICROBIT = 516
VID_MICROBIT = 3368
BAUD_RATE = 115200
TIMEOUT = 0.1

# IDs mensajes para NO repetir:
ids_msgs = []

def add_id_msg(id_msg)
    if id_msg not in ids_msgs:
        ids_msgs.appends(id_msg)

def val_id_msg(id_msg)
    if id_msg in ids_msgs:
        return True
    return False

def mesh_req(ser_micro, msg):
    parts = msg.split(':')
    if len(parts) >= 4:
        m_id, m_origen, m_client = parts[1], parts[2], parts[3]

        # Solo atender un REQ una vez NO varias
        if m_id not in ids_msgs:
            ids_msgs.appends(id_msg)

            # Generar respuesta ACK para confirmar asociación y guardar en BD !!
            # MESH_ACK:ID:ORIGEN:CLIENTE
            # ID = ORIGEN -> para que la mesa lo reconozca
            ack_msg = f"MESH_ACK:{m_id}:{m_origen}:{m_client}\n"
            ser_micro.write(ack_msg.encode('utf-8'))
            print(f"{ack_msg} -> Nuevo ACK enviado")


# Busca el puerto serie donde está conectado el micro:bit
def find_comport(pid, vid):
    ports = list(list_ports.comports())
    for p in ports:
        try:
            if p.pid == pid and p.vid == vid:
                return serial.Serial(p.device, BAUD_RATE, timeout=TIMEOUT)
        except AttributeError:
            continue
    return None


def main():
    print("--- MOSTRADOR LOGIC (PC) ---")
    ser_micro = find_comport(PID_MICROBIT, VID_MICROBIT)

    if not ser_micro:
        print("Error: No micro:bit connected")
        return

    print(f"{ser_micro.name} already connected")

    try:
        while True:

            # Leer mensajes del micro:bit gateway:
            line = ser_micro.readline().decode('utf-8').strip()
            if line:
                try:
                    # micro:bit gateway enviado lo recibido al pc con print
                    # Formato: "MESH_...:ID:ORIGEN:CLIENTE"
                    if "MESH_REQ" in line:
                        print(f"[MESH_REQ]: {line}")
                        mesh_req(ser_micro, line)

                    elif "MESH_ACK" in line:
                        print(f"[MESH_ACK]: {line}")

                    elif "MESH_DEL" in line:
                        print(f"[MESH_DEL]: {line}")
                        # Integrar lógica del MESH_DEL en la API!!!

                except Exception:
                    pass

            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\nCerrando mostrador...")

    finally:
        ser_micro.close()


if __name__ == "__main__":
    main()
