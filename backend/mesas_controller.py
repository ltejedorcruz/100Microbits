from db import get_db

def insert_mesa(numero, microbit_mesa_id):
    db = get_db()
    cursor = db.cursor()
    statement = "INSERT INTO mesa(numero, microbit_mesa_id, estado, updated_ts) VALUES (?, ?, 'LIBRE', datetime('now'))"
    cursor.execute(statement, [numero, microbit_mesa_id])
    db.commit()
    return True

def get_mesas():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id, numero, microbit_mesa_id, estado, updated_ts FROM mesa")
    return cursor.fetchall()

def get_by_id(mesa_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id, numero, microbit_mesa_id, estado, updated_ts FROM mesa WHERE id = ?", [mesa_id])
    return cursor.fetchone()

