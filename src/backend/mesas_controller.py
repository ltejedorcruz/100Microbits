from db import get_db

# def insert_mesa(numero, microbit_mesa_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "INSERT INTO mesa(numero, microbit_mesa_id, estado, updated_ts) VALUES (?, ?, 'LIBRE', datetime('now'))"
#     cursor.execute(statement, [numero, microbit_mesa_id])
#     db.commit()
#     return True

# def get_mesas():
#     db = get_db()
#     cursor = db.cursor()
#     cursor.execute("SELECT id, numero, microbit_mesa_id, estado, updated_ts FROM mesa")
#     return cursor.fetchall()

# def get_by_id(mesa_id):
#     db = get_db()
#     cursor = db.cursor()
#     cursor.execute("SELECT id, numero, microbit_mesa_id, estado, updated_ts FROM mesa WHERE id = ?", [mesa_id])
#     return cursor.fetchone()

# def update_estado(mesa_id, estado):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE mesa SET estado = ?, updated_ts = datetime('now') WHERE id = ?"
#     cursor.execute(statement, [estado, mesa_id])
#     db.commit()
#     return True

# def marcar_last_seen_microbit(microbit_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = """
#         UPDATE microbit
#         SET last_seen_ts = datetime('now'),
#             last_seen_epoch = strftime('%s','now')
#         WHERE id = ?
#     """
#     cursor.execute(statement, [microbit_id])
#     db.commit()
#     return True

# def get_estado_mesas(timeout_seconds=10):
#     db = get_db()
#     cursor = db.cursor()

#     statement = f"""
#     SELECT
#       mesa.id,
#       mesa.numero,
#       mesa.microbit_mesa_id,
#       mesa.estado,
#       microbit.last_seen_ts,
#       microbit.last_seen_epoch,
#       CASE
#         WHEN microbit.last_seen_epoch IS NULL THEN 'DESCONECTADA'
#         WHEN (CAST(strftime('%s','now') AS INTEGER) - CAST(microbit.last_seen_epoch AS INTEGER)) > {int(timeout_seconds)} THEN 'DESCONECTADA'
#         ELSE mesa.estado
#       END AS estado_calculado
#     FROM mesa
#     JOIN microbit ON microbit.id = mesa.microbit_mesa_id
#     ORDER BY mesa.numero ASC;
#     """
#     cursor.execute(statement)
#     return cursor.fetchall()


# --- Functions for ApiManager usage ---
def get_mesas_names():
    """Devuelve [id, nombre_mesa] para microbits de mesas"""
    db = get_db()
    cursor = db.cursor()
    # ApiManager -> m[0]=id, m[1]=nombre
    cursor.execute("SELECT mesa.id, mesa.nombre FROM mesa")
    return cursor.fetchall()

def insert_mesa(nombre):
    db = get_db()
    cursor = db.cursor()
    statement = "INSERT INTO mesa(nombre) VALUES (?)"
    cursor.execute(statement, [nombre])
    db.commit()
    return True

def get_by_id(id):
    db = get_db()
    cursor = db.cursor()
    statement = "SELECT id, nombre FROM mesa WHERE id = ?"
    cursor.execute(statement, [id])
    return cursor.fetchone()

def delete_by_id(id):
    db = get_db()
    cursor = db.cursor()
    try:
        cursor.execute("DELETE FROM mesa WHERE id = ?", [id])
        db.commit()
        return True
    except Exception as e:
        print(f"Error al eliminar mesa: {e}")
        return False