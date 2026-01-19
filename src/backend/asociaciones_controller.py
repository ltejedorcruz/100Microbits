from db import get_db

# def cerrar_asociaciones_activas(microbit_cliente_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE asociacion SET activa = 0, ts_fin = datetime('now') WHERE microbit_cliente_id = ? AND activa = 1"
#     cursor.execute(statement, [microbit_cliente_id])
#     db.commit()
#     return True

# def crear_asociacion(microbit_cliente_id, mesa_id, rssi, origen):
#     db = get_db()
#     cursor = db.cursor()
#     statement = """INSERT INTO asociacion(microbit_cliente_id, mesa_id, ts_inicio, ts_fin, activa, rssi, origen)
#                    VALUES (?, ?, datetime('now'), NULL, 1, ?, ?)"""
#     cursor.execute(statement, [microbit_cliente_id, mesa_id, rssi, origen])
#     db.commit()
#     return True

# def get_asociacion_activa(microbit_cliente_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = """SELECT id, microbit_cliente_id, mesa_id, ts_inicio, ts_fin, activa, rssi, origen
#                    FROM asociacion
#                    WHERE microbit_cliente_id = ? AND activa = 1"""
#     cursor.execute(statement, [microbit_cliente_id])
#     return cursor.fetchone()


# --- Functions for ApiManager usage ---
def get_asociaciones():
    """Devuelve una lista de [[id_mesa, [id_cliente1, id_cliente2...], ...] con las asociaciones activas"""
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT mesa_id, cliente_id FROM asociacion")
    rows = cursor.fetchall()
    
    mapping = {}
    for mesa_id, cliente_id in rows:
        if mesa_id not in mapping:
            mapping[mesa_id] = []
        mapping[mesa_id].append(cliente_id)
    
    return [[m_id, c_ids] for m_id, c_ids in mapping.items()]

def desasociar_cliente(cliente_id):
    """Eliminar relación de cliente(con su id) con mesa"""
    db = get_db()
    cursor = db.cursor()
    statement = "DELETE FROM asociacion WHERE cliente_id = ?"
    try:
        cursor.execute(statement, [cliente_id])
        db.commit()
        return True
    except Exception as e:
        print(f"Error al eliminar asociación ó NO EXISTE: {e}")
        return False
    
def crear_asociacion(cliente_id, mesa_id):
    """Crear una nueva asociación entre cliente y mesa"""
    db = get_db()
    cursor = db.cursor()
    statement = """INSERT INTO asociacion(cliente_id, mesa_id) VALUES (?, ?)"""
    cursor.execute(statement, [cliente_id, mesa_id])
    db.commit()
    return True

def val_asociacion_activa(cliente_id):
    """Verifica si un cliente tiene una asociación activa"""
    db = get_db()
    cursor = db.cursor()
    statement = "SELECT COUNT(*) FROM asociacion WHERE cliente_id = ?"
    cursor.execute(statement, [cliente_id])
    count = cursor.fetchone()[0]
    return count > 0

