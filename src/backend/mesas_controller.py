from db import get_db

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