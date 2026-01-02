import serial
import time
import serial.tools.list_ports as list_ports
import requests
import sys

# --- CONFIGURACIÓN API ---
API_URL = "http://127.0.0.1:5001"

# Configuración del micro:bit
PID_MICROBIT = 516
VID_MICROBIT = 3368
BAUD_RATE = 115200
TIMEOUT = 0.1

# IDs mensajes para NO repetir:
ids_msgs = []
# Ráfaga de paquetes a enviar:
burst = 10


def rec_mesh_req(api, parts):
    if len(parts) >= 4:
        m_id, m_origen, m_client = parts[1], parts[2], parts[3]

        # Solo atender un REQ una vez NO varias
        if m_id not in ids_msgs:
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
            for i in range(burst):
                api.micro.write(ack_msg.encode('utf-8'))
                time.sleep(0.05)

            print(f"{ack_msg} -> New ACKs sent")


def send_mesh_del(api, mesa_name, cliente_name):
    # MD:ID:ORIGEN:CLIENTE
    id_msg = str(time.clock_gettime) + mesa_name
    del_msg = f"MD:{id_msg}:{mesa_name}:{cliente_name}\n"

    # Añadir a ids para no repetir
    ids_msgs.append(id_msg)

    # Enviar ráfaga de 10 DELs
    for i in range(burst):
        api.micro.write(del_msg.encode('utf-8'))
        time.sleep(0.05)

    print(f"{del_msg} -> New DELs sent")



# Clase para gestionar las llamadas al backend de la API
class ApiManager:

    # Constructor del manejador de la API:
    def __init__(self, ser_micro):
        self.micro = ser_micro         # Micro:bit gateway conectado al PC
        self.map_id_clientes = {}      # Ej: "CA" -> 1 (ID del microbit cliente en BD)
        self.map_id_mesas = {}         # Ej: "A" -> 1 (ID del microbit mesa en BD)
        self.map_id_mesas_clientes = {} # Ej: "A" -> ["CA", "CB", ...] (Clientes asociados a mesa)
        self.load_data()

    # Cargar datos de la BS en memoria de la API:
    def load_data(self):
        """Carga los microbits y mesas de la API para mapear HW_UID a DB_ID"""
        try:
            print("--- Loading data from  API... ---")
            
            # 1. Obtener Clientes:
            r_mb = requests.get(f"{API_URL}/microbits")
            if r_mb.status_code == 200:
                # La API devuelve lista de microbits con sus datos: [[id, nombre_mb_cliente], ...]
                for m in r_mb.json():
                    # ej -> m[0] = 1, m[1] = "CA"
                    self.map_id_clientes[m[1]] = m[0]
                print(f"Clients loaded: {self.map_id_clientes}")

            # 2. Obtener Mesas:
            r_mesas = requests.get(f"{API_URL}/mesas")
            if r_mesas.status_code == 200:
                # La API devuelve: [[id, nombre_mb_mesa], ...]
                for mesa in r_mesas.json():
                    id_mesa = mesa[0]
                    nombre_mesa = mesa[1]
                    
                    self.map_id_mesas[nombre_mesa] = id_mesa
                
                print(f"Loaded tables: {self.map_id_mesas}")

            # 3. Obtener Clientes en Mesas:
            r_mcs = requests.get(f"{API_URL}/mesas/clientes")
            if r_mcs.status_code == 200:
                # La API devuelve: [[id_mesa, [id_cliente1, id_cliente2, ...]], ...]
                for mesa in r_mcs.json():
                    # Mesa:
                    id_mesa = mesa[0]
                    nombre_mesa = [nombre for nombre, id in self.map_id_mesas.items() if id == id_mesa][0]

                    # Clientes asociados a la mesa:
                    ids_clientes = mesa[1]
                    nombres_clientes = []
                    for id_cliente in ids_clientes:
                        nombre_cliente = [nombre for nombre, id in self.map_id_clientes.items() if id == id_cliente][0]
                        nombres_clientes.append(nombre_cliente)
                    
                    self.map_id_mesas_clientes[nombre_mesa] = nombres_clientes
                
                print(f"Table ocupation loaded: {self.map_id_mesas}")
                
        except Exception as e:
            print(f"[ERROR API] Connection failed: {e}")
            sys.exit(1)


    # Asociar cliente a mesa en la BS:
    def asociar_mesa(self, name_mesa, name_cliente):
        """Llama al endpoint /assoc""" 
        mesa_id = self.map_id_mesas.get(name_mesa)
        cliente_id = self.map_id_clientes.get(name_cliente)
        
        # Ver si está asociado a alguna mesa ya:
        for mesa, clientes in self.map_id_mesas_clientes.items():
            if name_cliente in clientes:
                if mesa == name_mesa:
                    print(f"⚠️ [API] Client {name_cliente} already associated in this table -> {name_mesa}")
                    return "IN"
                else:
                    print(f"⚠️ [API] Client {name_cliente} already associated in table -> {mesa} -> Changing to table: {name_mesa}")
                    self.desasociar_mesa(mesa, name_cliente)
                    return "D:" + mesa

        # Llegado a este punto asumir que se asocia a la mesa nueva:
        payload = {
            "cliente_id": cliente_id,
            "mesa_id": mesa_id
        }

        try:

            r = requests.post(f"{API_URL}/assoc", json=payload)
            if r.status_code == 200:
                print(f"✅ [API] Association OK: Client {name_cliente} -> Table {name_mesa}")
                return "OK"
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"

        except Exception as e:
            print(f"❌ [API] Connection failed: {e}")
            sys.exit(1)
    

    # Desasociar cliente de mesa en la BS:
    def desasociar_mesa(self, name_mesa, name_cliente):
        """Llama al endpoint /deassoc""" 
        mesa_id = self.map_id_mesas.get(name_mesa)
        cliente_id = self.map_id_clientes.get(name_cliente)

        # Ver si está asociado a esta mesa:
        if name_cliente not in self.map_id_mesas_clientes.get(name_mesa, []):
            print(f"⚠️ [API] Client {name_cliente} not linked in table -> {name_mesa}")
            return "NO"
        
        payload = {
            "cliente_id": cliente_id,
            "mesa_id": mesa_id
        }

        # Crear llamada a la API/endpoint para desasociar cliente de mesa !!!
        try:
            r = requests.post(f"{API_URL}/deassoc", json=payload)

            if r.status_code == 200:
                print(f"✅ [API] Desaccionation OK: Client {name_cliente} -> Table {name_mesa}")
                return "OK"
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"
            
        except Exception as e:
            print(f"❌ [API] Connection failed: {e}")
            sys.exit(1)

    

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

        # Inicializar gestor de API
        api = ApiManager(ser_micro)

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
                id_msg = parts[1]

                if line:
                    try:
                        # micro:bit gateway enviado lo recibido al pc con print
                        # Formato: "MESH_...:ID:ORIGEN:CLIENTE"
                        if "MR" == type:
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
