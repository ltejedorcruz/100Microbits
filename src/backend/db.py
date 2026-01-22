import sqlite3
import os

DATABASE_NAME = "../resources/db/restaurante.db"

# --- Tablas necesarias para ApiManager ---
# MESA -> id, nombre('A', 'B', ...)
# CLIENTE -> id, nombre('CA', 'CB', ...), activo(1/0)
# ASOCIACION -> id_mesa(1:N), id_cliente(único)

def get_db():
    """Conecta a la base de datos y activa foreign keys"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def database_exists():
    """Verifica si la base de datos existe"""
    return os.path.exists(DATABASE_NAME)


def check_database_integrity():
    """Verifica que todas las tablas necesarias existan con sus columnas y propiedades correctas.
    Verifica: nombre, tipo, NOT NULL, PRIMARY KEY, UNIQUE.
    Retorna True si todo está correcto <-> False si hay errores."""
    
    try:
        db = get_db()
        cursor = db.cursor()
        
        # Definir schema esperado: tabla -> lista de columnas
        # Cada columna: (nombre, tipo, not_null, unique, primary_key)
        expected_schema = {
            'cliente': [
                ('id', 'INTEGER', False, False, True),       # PRIMARY KEY AUTOINCREMENT
                ('nombre', 'TEXT', True, True, False),        # NOT NULL UNIQUE
                ('activo', 'INTEGER', True, False, False),    # NOT NULL DEFAULT 0
            ],
            'mesa': [
                ('id', 'INTEGER', False, False, True),        # PRIMARY KEY AUTOINCREMENT
                ('nombre', 'TEXT', True, True, False),        # NOT NULL UNIQUE
            ],
            'asociacion': [
                ('cliente_id', 'INTEGER', True, True, True),  # PRIMARY KEY UNIQUE
                ('mesa_id', 'INTEGER', True, False, False),   # NOT NULL
            ]
        }
        
        # Verificar cada tabla
        for table_name, expected_columns in expected_schema.items():
            # Obtener información de las columnas reales
            cursor.execute(f"PRAGMA table_info({table_name});")
            actual_info = cursor.fetchall()
            
            if not actual_info:
                print(f"❌ Table '{table_name}' does not exist")
                db.close()
                return False
            
            # Crear mapeo de columnas reales: nombre -> (tipo, not_null, pk)
            actual_columns = {}
            for row in actual_info:
                # row = (cid, name, type, notnull, dflt_value, pk)
                col_name = row[1]
                col_type = row[2]
                col_notnull = bool(row[3])
                col_pk = bool(row[5])
                actual_columns[col_name] = (col_type, col_notnull, col_pk)
            
            # Verificar que existan todas las columnas esperadas
            for exp_name, exp_type, exp_notnull, exp_unique, exp_pk in expected_columns:
                if exp_name not in actual_columns:
                    print(f"❌ Table '{table_name}' missing column: '{exp_name}'")
                    db.close()
                    return False
                
                act_type, act_notnull, act_pk = actual_columns[exp_name]
                
                # Verificar tipo de dato
                if act_type != exp_type:
                    print(f"❌ Table '{table_name}' column '{exp_name}': expected {exp_type}, got {act_type}")
                    db.close()
                    return False
                
                # Verificar NOT NULL
                if exp_notnull and not act_notnull:
                    print(f"❌ Table '{table_name}' column '{exp_name}': should be NOT NULL")
                    db.close()
                    return False
                
                # Verificar PRIMARY KEY
                if exp_pk and not act_pk:
                    print(f"❌ Table '{table_name}' column '{exp_name}': should be PRIMARY KEY")
                    db.close()
                    return False
            
            # Verificar UNIQUE constraints con el CREATE TABLE statement
            cursor.execute(f"""SELECT sql FROM sqlite_master 
                             WHERE type='table' AND name='{table_name}';""")
            result = cursor.fetchone()
            if result:
                create_sql = result[0].upper()
                
                for exp_name, exp_type, exp_notnull, exp_unique, exp_pk in expected_columns:
                    if exp_unique and exp_name not in ['cliente_id']:  # cliente_id es PK
                        if 'UNIQUE' not in create_sql or f'{exp_name.upper()}' not in create_sql:
                            print(f"⚠️ Table '{table_name}' column '{exp_name}': UNIQUE constraint might be missing")
        
        db.close()
        return True
    
    except Exception as e:
        print(f"❌ Database integrity check error: {e}")
        return False


def load_db():
    """Crea las tablas necesarias.
    Si la BD existe pero está corrupta, la borra y recrea.
    """
    db_existed = database_exists()
    
    # Si BD existe, verificar integridad primero
    if db_existed:
        if check_database_integrity():
            print(f"✓ Database loaded: {DATABASE_NAME}")
            return
        else:
            print(f"⚠️ Database integrity check failed - Recreating...")
            try:
                os.remove(DATABASE_NAME)
                print(f"✓ Old database removed: {DATABASE_NAME}")
                db_existed = False
            except Exception as e:
                print(f"❌ Error removing corrupted database: {e}")
                raise
    
    # Crear tablas nuevas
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
    db.close()
    
    # Validar integridad después de crear
    if check_database_integrity():
        print(f"✓ Database created: {DATABASE_NAME}")
    else:
        raise Exception("❌ Failed to create valid database!")

