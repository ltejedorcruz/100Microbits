# from db import get_db

# def crear_pedido(estado, microbit_cliente_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = """INSERT INTO pedido(estado, microbit_cliente_id, mesa_actual_id, ts_creacion, ts_cierre)
#                    VALUES (?, ?, NULL, datetime('now'), NULL)"""
#     cursor.execute(statement, [estado, microbit_cliente_id])
#     db.commit()
#     return True

# def set_estado_pedido(pedido_id, estado):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE pedido SET estado = ? WHERE id = ?"
#     cursor.execute(statement, [estado, pedido_id])
#     db.commit()
#     return True

# def cerrar_pedido(pedido_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE pedido SET estado = 'DONE', ts_cierre = datetime('now') WHERE id = ?"
#     cursor.execute(statement, [pedido_id])
#     db.commit()
#     return True

# def asignar_mesa(pedido_id, mesa_id):
#     db = get_db()
#     cursor = db.cursor()
#     statement = "UPDATE pedido SET mesa_actual_id = ? WHERE id = ?"
#     cursor.execute(statement, [mesa_id, pedido_id])
#     db.commit()
#     return True

# def get_pedidos():
#     db = get_db()
#     cursor = db.cursor()
#     cursor.execute("SELECT id, estado, microbit_cliente_id, mesa_actual_id, ts_creacion, ts_cierre FROM pedido")
#     return cursor.fetchall()

# def get_by_id(pedido_id):
#     db = get_db()
#     cursor = db.cursor()
#     cursor.execute("SELECT id, estado, microbit_cliente_id, mesa_actual_id, ts_creacion, ts_cierre FROM pedido WHERE id = ?", [pedido_id])
#     return cursor.fetchone()

