import serial
import time
import serial.tools.list_ports as list_ports
from microbit_api_manager import ApiManager

# Configuración del micro:bit
PID_MICROBIT = 516
VID_MICROBIT = 3368
BAUD_RATE = 115200
TIMEOUT = 0.1

# IDs mensajes para NO repetir:
ids_msgs = []
# Ráfaga de paquetes a enviar:
burst = 10

# Enviar ráfaga de mensajes por microbit mostrador (burst):
def send_brust(api, msg, burst):
    for i in range(burst):
        api.micro.write(msg.encode('utf-8'))
        time.sleep(0.05)

def rec_new_client(api, parts):
    if len(parts) >= 2:
        id_msg = parts[1]

        if id_msg in ids_msgs:
            return
        
        ids_msgs.append(id_msg)

        # Darle un ID único al microbit cliente encendido de la API/BS:
        out = api.client_on(id_msg)
        
        if out == "ER":
            print(f"❌ [API] Error activating client")
            return  # No enviar ACK si hay error
        
        # out es el nombre del cliente (ej: "CA")
        name_cliente = out
        
        # Mandar respuesta al microbit que envió el mensaje NC:
        # Este mensaje no se propaga por la red mesh, asumir que se encuentra en mostrador
        # NC:ID:CLIENTE_NAME
        nc_msg = f"NC:{id_msg}:{name_cliente}\n"
        send_brust(api, nc_msg, burst)

        print(f"{nc_msg[:-1]} -> New NC ack sent")


def rec_del_client(api, parts):
    if len(parts) >= 3:
        id_msg = parts[1]
        name_cliente = parts[2]

        if id_msg in ids_msgs:
            return
        
        ids_msgs.append(id_msg)

        # Desactivar el microbit cliente en la API/BS:
        out = api.client_off(name_cliente)
        
        if out != "OK":
            print(f"❌ [API] Error deactivating client: {name_cliente}")
            return  # No enviar ACK si hay error
        
        # Mandar respuesta al microbit que envió el mensaje DC:
        # Este mensaje no se propaga por la red mesh, asumir que se encuentra en mostrador
        # DC:ID:CLIENTE_NAME
        dc_msg = f"DC:{id_msg}:{name_cliente}\n"

        # Enviar ráfaga de 10 DCs
        send_brust(api, dc_msg, burst)

        print(f"{dc_msg[:-1]} -> New DC ack sent")


def rec_mesh_req(api, parts):
    if len(parts) >= 4:
        m_id, m_origen, m_client = parts[1], parts[2], parts[3]

        # Solo atender un REQ una vez NO varias
        if m_id in ids_msgs:
            return

        ids_msgs.append(m_id)

        # Asociar en la API -> BD:
        out = api.asociar_mesa(m_origen, m_client)
        match out[:1]:
            case "IN":
                return
            case "D:":
                old_mesa = out[2:]
                send_mesh_del(api, old_mesa, m_client)
                rec_mesh_req(api, parts)
            case "ER":
                raise Exception("API Error")
            case "OK":
                pass
            case _:
                return

        # Generar respuesta ACK para confirmar asociación y guardar en BD !!
        # MA:ID:ORIGEN:CLIENTE
        # ID_ACK = ID_REQ -> para que la mesa lo reconozca
        ack_msg = f"MA:{m_id}:{m_origen}:{m_client}\n"

        # Enviar ráfaga de 10 ACKs
        send_brust(api, ack_msg, burst)

        print(f"{ack_msg[:-1]} -> New ACKs sent")


def send_mesh_del(api, mesa_name, cliente_name):
    # MD:ID:ORIGEN:CLIENTE
    id_msg = str(time.clock_gettime) + mesa_name
    del_msg = f"MD:{id_msg}:{mesa_name}:{cliente_name}\n"

    # Añadir a ids para no repetir
    ids_msgs.append(id_msg)

    # Enviar ráfaga de 10 DELs
    send_brust(api, del_msg)

    print(f"{del_msg[:-1]} -> New DELs sent")
    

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

        # Inicializar gestor de API
        api = ApiManager(ser_micro)

        print(f"{ser_micro.name} already connected")

        try:
            while True:
                # Evitar guardar más de 25 IDs de mensajes:
                if len(ids_msgs) > 25:
                    ids_msgs.pop(0)

                # Leer mensajes del micro:bit gateway:
                # M...:ID:ORIGEN:CLIENTE
                line = ser_micro.readline().decode('utf-8').strip()
                parts = line.split(':')
                type = parts[0]

                if line:
                    try:
                        # micro:bit gateway enviado lo recibido al pc con print
                        # Formato: "M(N)...:ID:ORIGEN:CLIENTE"
                        if "NC" == type:
                            print(f"[NEW_CLIENT -> ON -> MICROBIT]: {line}")
                            rec_new_client(api, parts)

                        elif "DC" == type:
                            print(f"[DEL_CLIENT -> OFF -> MICROBIT]: {line}")
                            rec_del_client(api, parts)

                        elif "MR" == type:
                            print(f"[MESH_REQ]: {line}")
                            rec_mesh_req(api, parts)

                        elif "MA" == type:
                            print(f"[MESH_ACK]: {line}")

                        elif "MD" == type:
                            print(f"[MESH_DEL]: {line}")

                    except Exception:
                        pass

                time.sleep(0.1)

        except (serial.SerialException, OSError) as e:
            print(f"\n[ERROR]: micro:bit has desconnected ({e})")
            api.micro.close()
            print("Reconnecting in 3 seconds...")
            time.sleep(3)

        except KeyboardInterrupt:
            print("\nClosing counter...")
            break

        finally:
            ser_micro.close()


if __name__ == "__main__":
    main()
