import requests
import sys


# --- CONFIGURACIÓN API ---
API_URL = "http://0.0.0.0:5001"


# Clase para gestionar las llamadas al backend de la API según los mensajes recibidos de los microbits:
class ApiManager:

    # Constructor del manejador de la API:
    def __init__(self, ser_micro):
        self.micro = ser_micro         # Micro:bit gateway conectado al PC
        self.map_id_clientes = {}      # Ej: "CA" -> 1 (ID del microbit cliente en BD)
        self.map_active_clientes = {}  # Ej: "CA" -> True(ON)/False(OFF) (mostrar en servicio o no)
        self.map_actcli_idmsgs = {}    # Ej: "CA" -> id_msg_activacion (mensajes enviados por cliente activo para solicitar ON)
        self.map_id_mesas = {}         # Ej: "A" -> 1 (ID del microbit mesa en BD)
        self.map_id_mesas_clientes = {} # Ej: "A" -> ["CA", "CB", ...] (Clientes asociados a mesa)
        self.load_data()

    # Cargar datos de la BS en memoria de la API:
    def load_data(self):
        """Carga los microbits clientes y mesas de la API para mapear HW_UID a DB_ID"""
        try:
            print("--- Loading data from  API... ---")
            
            # 1. Obtener Clientes:
            r_mb = requests.get(f"{API_URL}/clientes")
            if r_mb.status_code == 200:
                # La API devuelve lista de clientes con sus datos: [[id, nombre_cliente, actividad], ...]
                for m in r_mb.json():
                    # ej -> m[0] = 1, m[1] = "CA", m[2] = True(ON)/False(OFF)
                    self.map_id_clientes[m[1]] = m[0]
                    self.map_active_clientes[m[1]] = m[2]

                print(f"Clients loaded: {self.map_id_clientes}")
                print(f"Active clients: {self.map_active_clientes}")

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
            # Primero inicializar todas las mesas con listas vacías
            for nombre_mesa in self.map_id_mesas.keys():
                self.map_id_mesas_clientes[nombre_mesa] = []
            
            r_mcs = requests.get(f"{API_URL}/assocs")
            if r_mcs.status_code == 200:
                # La API devuelve: [[id_mesa, [id_cliente1, id_cliente2, ...]], ...]
                for mesa in r_mcs.json():
                    # Mesa:
                    id_mesa = mesa[0]
                    nombre_mesa = [nombre for nombre, id in self.map_id_mesas.items() if id == id_mesa][0]

                    # Clientes asociados a la mesa -> lista:
                    ids_clientes = mesa[1]
                    for id_cliente in ids_clientes:
                        nombre_cliente = [nombre for nombre, id in self.map_id_clientes.items() if id == id_cliente][0]
                        self.map_id_mesas_clientes[nombre_mesa].append(nombre_cliente)
                
                print(f"Table ocupation loaded: {self.map_id_mesas_clientes}")
                
        except Exception as e:
            print(f"❌ [API manager] Connection failed")
            raise e


    # Activar microbit cliente, asociándole un nombre que no esté activo en la BD:
    def client_on(self, id_msg):
        """Llama al endpoint /cliente/on para activar el microbit cliente en la BS"""
        try:
            if id_msg in self.map_actcli_idmsgs.values():
                # Ya hay un cliente activo con este id_msg de activación -> reenviar nombre:
                for name, id in self.map_actcli_idmsgs.items():
                    if id == id_msg:
                        print(f"⚠️ [API] Client {name} already active with this id_msg -> {id_msg}")
                        return name

            r = requests.get(f"{API_URL}/cliente/on")

            if r.status_code == 200:
                reply = r.json()
                name_cliente = reply["name"]
                id_cliente = reply["id"]

                # Poner que está activa el cliente y guardar id_msg de activación:
                self.map_active_clientes[name_cliente] = True
                self.map_actcli_idmsgs[name_cliente] = id_msg

                print(f"✅ [API] New client ON: {name_cliente} (ID: {id_cliente})")
                return name_cliente
            
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"

        except Exception as e:
            print(f"❌ [API manager] Connection failed")
            raise e


    # Desactivar microbit cliente en la BS:
    def client_off(self, name_cliente):
        """Llama al endpoint /cliente/off/{id_cliente} para desactivar el microbit cliente en la BS"""
        id_cliente = self.map_id_clientes.get(name_cliente)

        try:
            r = requests.get(f"{API_URL}/cliente/off/{id_cliente}")
            if r.status_code == 200:
                # Poner que está inactiva el cliente:
                self.map_active_clientes[name_cliente] = False
                
                # Desasociarlo de la mesa en la que estuviera si estaba:
                for mesa, clientes in self.map_id_mesas_clientes.items():
                    if name_cliente in clientes:
                        print(f"✅ [API] Client OFF: {name_cliente} (ID: {id_cliente})")
                        result = self.desasociar_mesa(mesa, name_cliente)
                        return result  # Devuelve "OK" o "ER"
                
                # Si no está asociado a ninguna mesa, simplemente está OFF
                print(f"✅ [API] Client OFF: {name_cliente} (ID: {id_cliente}) - Not associated to any table")
                return "OK"
            
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"

        except Exception as e:
            print(f"❌ [API manager] Connection failed")
            raise e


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
                    status = self.desasociar_mesa(mesa, name_cliente)
                    if status == "OK":
                        return "D:" + mesa
                    return "ER"

        # Llegado a este punto asumir que se asocia a la mesa nueva:
        payload = {
            "cliente_id": cliente_id,
            "mesa_id": mesa_id
        }

        try:

            r = requests.post(f"{API_URL}/assoc", json=payload)
            if r.status_code == 200:
                print(f"✅ [API] Association OK: Client {name_cliente} -> Table {name_mesa}")
                self.map_id_mesas_clientes.setdefault(name_mesa, [])
                if name_cliente not in self.map_id_mesas_clientes[name_mesa]:
                    self.map_id_mesas_clientes[name_mesa].append(name_cliente)
                return "OK"
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"

        except Exception as e:
            print(f"❌ [API manager] Connection failed")
            raise e
    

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
                print(f"✅ [API] Disassociation OK: Client {name_cliente} -> Table {name_mesa}")
                # Quitar de la lista local:
                self.map_id_mesas_clientes[name_mesa].remove(name_cliente)
                return "OK"
            
            else:
                print(f"❌ [API] Error {r.status_code}: {r.text}")
                return "ER"
            
        except Exception as e:
            print(f"❌ [API manager] Connection failed")
            raise e
