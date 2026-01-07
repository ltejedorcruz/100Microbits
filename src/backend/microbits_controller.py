from db import get_db

def insert_microbit(hw_uid, tipo):
    db = get_db()
    cursor = db.cursor()
    statement = "INSERT INTO microbit(hw_uid, tipo) VALUES (?, ?)"
    cursor.execute(statement, [hw_uid, tipo])
    db.commit()
    return True

def get_microbits():
    db = get_db()
    cursor = db.cursor()
    query = "SELECT id, hw_uid, tipo FROM microbit"
    cursor.execute(query)
    return cursor.fetchall()

def get_by_id(mb_id):
    db = get_db()
    cursor = db.cursor()
    statement = "SELECT id, hw_uid, tipo FROM microbit WHERE id = ?"
    cursor.execute(statement, [mb_id])
    return cursor.fetchone()

def delete_microbit(mb_id):
    db = get_db()
    cursor = db.cursor()
    statement = "DELETE FROM microbit WHERE id = ?"
    cursor.execute(statement, [mb_id])
    db.commit()
    return True


# --- Functions for ApiManager usage ---
def get_microbits_names():
    """Devuelve [id, hw_uid/nombre, activo] para microbits de clientes (NO mesas)"""
    db = get_db()
    cursor = db.cursor()
    # ApiManager -> m[0]=id, m[1]=nombre(hw_uid), m[2]=activo
    cursor.execute("SELECT id, hw_uid, activo FROM microbit WHERE tipo = 'CLIENTE'")
    return cursor.fetchall()

def set_activo_status(mb_id, status=False):
    """Cambiar activo=1(ON) si le pasamos status=True, activo=0(OFF) si le pasamos status=False o nada"""
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE microbit SET activo = ? WHERE id = ?", [1 if status else 0, mb_id])
    db.commit()
    return True

def get_available_client():
    """Busca un microbit cliente disponible para asignarlo, buscarlo poner en uso (activo=1)y devolver su id y hw_uid"""
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT id, hw_uid FROM microbit WHERE tipo = 'CLIENTE' AND activo = 0 LIMIT 1")
    return cursor.fetchone()

