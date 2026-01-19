import sqlite3

DATABASE_NAME = "restaurante.db"

def get_db():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


# --- ¡¡¡¡¡ NECESIDAD PARA APIMANAGER (solo necesito esto de momento) !!!!!---
# TABLAS:
# MESA -> id, nombre('A', 'B', ...)
# CLIENTE -> id, nombre('CA', 'CB', ...), activo(1/0)
# ASOCIACION -> id, id_mesa(1:N), id_cliente(único)
# --- Tablas necesarias para ApiManager---
def create_tables():
    tables = [
        # Clientes (microbits clientes -> nombre = 'CA', 'CB', ...; activo = 1/0)
        """CREATE TABLE IF NOT EXISTS cliente(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            activo INTEGER NOT NULL DEFAULT 0
        );""",

        # Mesas (microbits de las mesas -> nombre = 'A', 'B', ...)
        """CREATE TABLE IF NOT EXISTS mesa(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE
        );""",

        # Asociación cliente↔mesa (id_cliente único -> 0:1, id_mesa -> 0:N)
        """CREATE TABLE IF NOT EXISTS asociacion(
            cliente_id INTEGER NOT NULL PRIMARY KEY UNIQUE,
            mesa_id INTEGER NOT NULL,
            FOREIGN KEY (cliente_id) REFERENCES cliente(id)
              ON DELETE CASCADE ON UPDATE NO ACTION,
            FOREIGN KEY (mesa_id) REFERENCES mesa(id)
              ON DELETE CASCADE ON UPDATE NO ACTION
        );""",

    ]

    db = get_db()
    cursor = db.cursor()
    for table in tables:
        cursor.execute(table)
    db.commit()


# def create_tables():
#     tables = [
#         # Microbits (mesa/cliente/central)
#         """CREATE TABLE IF NOT EXISTS microbit(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             hw_uid TEXT NOT NULL UNIQUE,
#             tipo TEXT NOT NULL CHECK (tipo IN ('MESA','CLIENTE','CENTRAL')),
#             activo INTEGER NOT NULL DEFAULT 1,
#             last_seen_ts TEXT
#         );""",

#         # Mesas (cada mesa puede tener un microbit de mesa asignado)
#         """CREATE TABLE IF NOT EXISTS mesa(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             numero INTEGER NOT NULL UNIQUE,
#             microbit_mesa_id INTEGER NOT NULL UNIQUE,
#             estado TEXT NOT NULL DEFAULT 'LIBRE',
#             updated_ts TEXT,
#             FOREIGN KEY (microbit_mesa_id) REFERENCES microbit(id)
#               ON DELETE NO ACTION ON UPDATE NO ACTION
#         );""",

#         # Pedidos (asignados a un microbit cliente)
#         """CREATE TABLE IF NOT EXISTS pedido(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             estado TEXT NOT NULL CHECK (estado IN ('CREADO','PREPARACION','EN_CAMINO','DONE')),
#             microbit_cliente_id INTEGER NOT NULL UNIQUE,
#             mesa_actual_id INTEGER,
#             ts_creacion TEXT NOT NULL,
#             ts_cierre TEXT,
#             FOREIGN KEY (microbit_cliente_id) REFERENCES microbit(id)
#               ON DELETE NO ACTION ON UPDATE NO ACTION,
#             FOREIGN KEY (mesa_actual_id) REFERENCES mesa(id)
#               ON DELETE SET NULL ON UPDATE NO ACTION
#         );""",

#         # Asociación cliente↔mesa (histórico)
#         """CREATE TABLE IF NOT EXISTS asociacion(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             microbit_cliente_id INTEGER NOT NULL,
#             mesa_id INTEGER NOT NULL,
#             ts_inicio TEXT NOT NULL,
#             ts_fin TEXT,
#             activa INTEGER NOT NULL DEFAULT 1,
#             rssi INTEGER,
#             origen TEXT,
#             FOREIGN KEY (microbit_cliente_id) REFERENCES microbit(id)
#               ON DELETE NO ACTION ON UPDATE NO ACTION,
#             FOREIGN KEY (mesa_id) REFERENCES mesa(id)
#               ON DELETE NO ACTION ON UPDATE NO ACTION
#         );""",

#         # Eventos (log)
#         """CREATE TABLE IF NOT EXISTS evento(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             tipo TEXT NOT NULL,
#             ts TEXT NOT NULL,
#             microbit_id INTEGER,
#             mesa_id INTEGER,
#             pedido_id INTEGER,
#             rssi INTEGER,
#             lat_ms INTEGER,
#             payload TEXT,
#             FOREIGN KEY (microbit_id) REFERENCES microbit(id)
#               ON DELETE SET NULL ON UPDATE NO ACTION,
#             FOREIGN KEY (mesa_id) REFERENCES mesa(id)
#               ON DELETE SET NULL ON UPDATE NO ACTION,
#             FOREIGN KEY (pedido_id) REFERENCES pedido(id)
#               ON DELETE CASCADE ON UPDATE NO ACTION
#         );""",

#         # Notificaciones (ALERT_READY + ACK)
#         """CREATE TABLE IF NOT EXISTS notificacion(
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             pedido_id INTEGER NOT NULL,
#             microbit_cliente_id INTEGER NOT NULL,
#             tipo TEXT NOT NULL,
#             ts_envio TEXT NOT NULL,
#             ts_ack TEXT,
#             ok INTEGER NOT NULL DEFAULT 0,
#             FOREIGN KEY (pedido_id) REFERENCES pedido(id)
#               ON DELETE CASCADE ON UPDATE NO ACTION,
#             FOREIGN KEY (microbit_cliente_id) REFERENCES microbit(id)
#               ON DELETE NO ACTION ON UPDATE NO ACTION
#         );"""
#     ]

#     db = get_db()
#     cursor = db.cursor()
#     for table in tables:
#         cursor.execute(table)
#     db.commit()


def migrate_schema():
    db = get_db()
    cursor = db.cursor()

    # Intentar añadir columnas si no existen (SQLite no tiene IF NOT EXISTS en ADD COLUMN antiguamente,
    # así que capturamos el error).
    try:
        cursor.execute("ALTER TABLE microbit ADD COLUMN last_seen_ts TEXT")
    except Exception:
        pass

    try:
        cursor.execute("ALTER TABLE microbit ADD COLUMN activo INTEGER NOT NULL DEFAULT 1")
    except Exception:
        pass

    try:
        cursor.execute("ALTER TABLE microbit ADD COLUMN last_seen_epoch INTEGER")
    except Exception:
        pass

    db.commit()


