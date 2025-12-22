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

