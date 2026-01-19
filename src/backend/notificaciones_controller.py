
# from db import get_db

# def crear_notificacion(pedido_id, microbit_cliente_id, tipo):
#     db = get_db()
#     cursor = db.cursor()
#     statement = """INSERT INTO notificacion(pedido_id, microbit_cliente_id, tipo, ts_envio, ts_ack, ok)
#                    VALUES (?, ?, ?, datetime('now'), NULL, 0)"""
#     cursor.execute(statement, [pedido_id, microbit_cliente_id, tipo])
#     db.commit()
#     return True

# def ack_notificacion(notif_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE notificacion SET ok = 1, ts_ack = datetime('now') WHERE id = ?"
#     cursor.execute(statement, [notif_id])
#     db.commit()
#     return True

# def get_notificaciones():
#     db = get_db()
#     cursor = db.cursor()
#     cursor.execute("SELECT id, pedido_id, microbit_cliente_id, tipo, ts_envio, ts_ack, ok FROM notificacion")
#     return cursor.fetchall()

