from db import get_db

def cerrar_asociaciones_activas(microbit_cliente_id):
    db = get_db()
    cursor = db.cursor()
    statement = "UPDATE asociacion SET activa = 0, ts_fin = datetime('now') WHERE microbit_cliente_id = ? AND activa = 1"
    cursor.execute(statement, [microbit_cliente_id])
    db.commit()
    return True

def crear_asociacion(microbit_cliente_id, mesa_id, rssi, origen):
    db = get_db()
    cursor = db.cursor()
    statement = """INSERT INTO asociacion(microbit_cliente_id, mesa_id, ts_inicio, ts_fin, activa, rssi, origen)
                   VALUES (?, ?, datetime('now'), NULL, 1, ?, ?)"""
    cursor.execute(statement, [microbit_cliente_id, mesa_id, rssi, origen])
    db.commit()
    return True

def get_asociacion_activa(microbit_cliente_id):
    db = get_db()
    cursor = db.cursor()
    statement = """SELECT id, microbit_cliente_id, mesa_id, ts_inicio, ts_fin, activa, rssi, origen
                   FROM asociacion
                   WHERE microbit_cliente_id = ? AND activa = 1"""
    cursor.execute(statement, [microbit_cliente_id])
    return cursor.fetchone()

