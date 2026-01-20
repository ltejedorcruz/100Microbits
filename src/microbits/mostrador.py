import serial
import time
import random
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
burst = 3


# Enviar ráfaga de mensajes por microbit mostrador (burst):
def send_brust(api, msg, burst):
    for _ in range(burst):
        api.micro.write(msg.encode('utf-8'))
        time.sleep(0.05)


# Ver si un cliente activo esta en una mesa y devolver mesa (o None):
def client_in_table(api, cliente_name):
    for mesa_name, clientes in api.map_id_mesas_clientes.items():
        if cliente_name in clientes:
            return mesa_name
    return None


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

        # Ver si el cliente estaba asociado a alguna mesa:
        mesa_associated = client_in_table(api, name_cliente)

        # Desactivar el microbit cliente en la API/BS:
        out = api.client_off(name_cliente)
        
        if out != "OK":
            print(f"❌ [API] Error deactivating client: {name_cliente}")
            return  # No enviar ACK si hay error
        
        # Si estaba en una mesa, enviar mensaje MESH DEL para desasociarlo:
        if mesa_associated:
            send_mesh_del(api, mesa_associated, name_cliente)
        
        # Mandar respuesta al microbit que envió el mensaje DC:
        # Este mensaje no se propaga por la red mesh, asumir que se encuentra en mostrador
        # DC:ID:CLIENTE_NAME
        dc_msg = f"DC:{id_msg}:{name_cliente}\n"

        # Enviar ráfaga de burst DCs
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
        match out:
            case "IN":
                return
            
            case str() if out.startswith("D:"):
                old_mesa = out[2:]
                send_mesh_del(api, old_mesa, m_client)
                ids_msgs.remove(m_id)
                rec_mesh_req(api, parts)
                return
            
            case "ER":
                print(f"❌ [API] Error in table association: {m_client}->{m_origen}")
                return
            
            case "OK":
                pass

            case _:
                print(f"❌ [API] Unexpected response: {out}")
                return

        # Generar respuesta ACK para confirmar asociación y guardar en BD !!
        # MA:ID:ORIGEN:CLIENTE
        # ID_ACK = ID_REQ -> para que la mesa lo reconozca
        ack_msg = f"MA:{m_id}:{m_origen}:{m_client}\n"

        # Enviar ráfaga de burst ACKs
        send_brust(api, ack_msg, burst)

        print(f"{ack_msg[:-1]} -> New MESH ACKs sent")


def send_mesh_del(api, mesa_name, cliente_name):
    # MD:ID:ORIGEN:CLIENTE
    id_msg = f"{random.randint(1000000,9999999)}"
    del_msg = f"MD:{id_msg}:{mesa_name}:{cliente_name}\n"

    # Añadir a ids para no repetir
    ids_msgs.append(id_msg)

    # Enviar ráfaga de burst DELs
    send_brust(api, del_msg, burst)

    print(f"{del_msg[:-1]} -> New MESH DELs sent")
    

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
    print("--- 🤑 LAUNCHING COUNTER (PC) 🤑 ---")

    while True:
        try:
            # Esperar conexión con el gateway del microbit
            ser_micro = find_comport(PID_MICROBIT, VID_MICROBIT)

            if not ser_micro:
                print("⏳ Waiting for micro:bit gateway...")
                time.sleep(2)
                continue

            print(f"✅ Micro:bit gateway connected: {ser_micro.name}")

            # Conectar a la API
            api = ApiManager(ser_micro)
            print("✅ Connected to API")

            # Bucle principal de lectura de mensajes
            while True:
                # Evitar guardar más de 25 IDs de mensajes:
                if len(ids_msgs) > 25:
                    ids_msgs.pop(0)

                # Leer mensajes del micro:bit gateway:
                # M...:ID:ORIGEN:CLIENTE
                line = ser_micro.readline().decode('utf-8').strip()
                
                if line:
                    try:
                        parts = line.split(':')
                        type = parts[0]

                        # micro:bit gateway enviado lo recibido al pc con print
                        if "NC" == type:
                            print(f"[NC<->ON]: {line}")
                            rec_new_client(api, parts)

                        elif "DC" == type:
                            print(f"[DC<->OFF]: {line}")
                            rec_del_client(api, parts)

                        elif "MR" == type:
                            print(f"[MESH_REQ]: {line}")
                            rec_mesh_req(api, parts)

                        elif "MA" == type:
                            print(f"[MESH_ACK]: {line}")

                        elif "MD" == type:
                            print(f"[MESH_DEL]: {line}")

                    except (IndexError, ValueError) as e:
                        print(f"⚠️ Malformed message ignored: {line} ({e})")

                time.sleep(0.1)

        except KeyboardInterrupt:
            print("\n💸 Closing counter...")
            break

        except Exception as e:
            try:
                if 'ser_micro' in locals():
                    ser_micro.close()
                
                if isinstance(e, (serial.SerialException)):
                    print(f"\n❌ Gateway disconnected: {e}")
                else:
                    print(f"\n❌ [API ERROR]: {e}")
                
                print("\n⏳ Reconnecting in 3 seconds...\n")
                time.sleep(3)
            except KeyboardInterrupt:
                break
            except Exception as e2:
                print(f"\n❌ Unexpected error during reconnection: {e2}")
                break


if __name__ == "__main__":
    main()
