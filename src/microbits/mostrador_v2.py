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

# Ráfaga de ACKs para confirmar asociación
ack_burst = 10

def mesh_req(ser_micro, msg):
    parts = msg.split(':')
    if len(parts) >= 4:
        m_id, m_origen, m_client = parts[1], parts[2], parts[3]

        # Solo atender un REQ una vez NO varias
        if m_id not in ids_msgs:
            ids_msgs.append(m_id)

            # Generar respuesta ACK para confirmar asociación y guardar en BD !!
            # MESH_ACK:ID:ORIGEN:CLIENTE
            # ID = ORIGEN -> para que la mesa lo reconozca
            ack_msg = f"MA:{m_id}:{m_origen}:{m_client}\n"

            # Enviar ráfaga de 10 ACKs
            for i in range(ack_burst):
                ser_micro.write(ack_msg.encode('utf-8'))
                time.sleep(0.05)

            print(f"{ack_msg} -> Nuevos ACKs enviados")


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
    print("--- COUNTER LOGIC (PC) ---")

    while True:
        ser_micro = find_comport(PID_MICROBIT, VID_MICROBIT)

        if not ser_micro:
            print("Waiting for micro:bit...")
            time.sleep(2)
            continue

        print(f"{ser_micro.name} already connected")

        try:
            while True:

                # Leer mensajes del micro:bit gateway:
                # M...:ID:ORIGEN:CLIENTE
                line = ser_micro.readline().decode('utf-8').strip()
                parts = line.split(':')
                type = parts[0]

                if line:
                    try:
                        # micro:bit gateway enviado lo recibido al pc con print
                        # Formato: "MESH_...:ID:ORIGEN:CLIENTE"
                        if "MR" == type:
                            print(f"[MESH_REQ]: {line}")
                            mesh_req(ser_micro, line)

                        elif "MA" == type:
                            print(f"[MESH_ACK]: {line}")

                        elif "MD" == type:
                            print(f"[MESH_DEL]: {line}")
                            # Integrar lógica del MESH_DEL en la API!!!

                    except Exception:
                        pass

                time.sleep(0.1)

        except (serial.SerialException, OSError) as e:
            print(f"\n[ERROR]: micro:bit has desconnected ({e})")
            ser_micro.close()
            print("Reconnecting in 3 seconds...")
            time.sleep(3)

        except KeyboardInterrupt:
            print("\nClosing counter...")
            break

        finally:
            ser_micro.close()


if __name__ == "__main__":
    main()
