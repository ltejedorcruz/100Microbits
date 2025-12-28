# Paso 01 — Esqueleto Flask + SQLite (restaurante.db) y prueba con curl

## Objetivo
Levantar una API REST mínima en Flask conectada a SQLite3, creando automáticamente la base de datos `restaurante.db`, y validar el funcionamiento con peticiones `curl`.

Este paso implementa el patrón indicado por el profesor (db.py + controller + main.py) y proporciona evidencia reproducible para el MR.


## Estructura del código (archivos)
- `backend/db.py`
  - Define `DATABASE_NAME = "restaurante.db"`
  - Implementa `get_db()` y `create_tables()`
  - Activa integridad referencial en SQLite con `PRAGMA foreign_keys = ON;`
- `backend/microbits_controller.py`
  - CRUD mínimo sobre tabla `microbit`
- `backend/main.py`
  - API Flask con endpoints:
    - `GET /health`
    - `GET /microbits`
    - `POST /microbit`



## Preparación del entorno (venv + Flask)
Desde la carpeta `backend/`:

```bash
python3 -m venv myvenv
. myvenv/bin/activate
pip install Flask
````


## Ejecución del servidor

Desde `backend/`:

```bash
python3 main.py
```

Salida esperada (ejemplo):

* Running on `http://127.0.0.1:5001`

> Nota: se utilizó el puerto **5001** porque el **5000** estaba ocupado en macOS.



## Pruebas con curl (evidencia)

### 1) Healthcheck

```bash
curl http://127.0.0.1:5001/health
```

**Salida obtenida:**

```json
{"ok":true}
```

### 2) Insertar micro:bit (cliente)

```bash
curl -X POST http://127.0.0.1:5001/microbit \
  -H 'Content-Type: application/json' \
  -d '{"hw_uid":"MB-CLIENTE-001","tipo":"CLIENTE"}'
```

**Salida obtenida:**

```json
true
```

### 3) Listar micro:bits

```bash
curl http://127.0.0.1:5001/microbits
```

**Salida obtenida:**

```json
[[1,"MB-CLIENTE-001","CLIENTE"]]
```

### 4) Insertar micro:bit (mesa)

```bash
curl -X POST http://127.0.0.1:5001/microbit \
  -H 'Content-Type: application/json' \
  -d '{"hw_uid":"MB-MESA-001","tipo":"MESA"}'
```

**Salida obtenida:**

```json
true
```

### 5) Listar micro:bits (comprobación final)

```bash
curl http://127.0.0.1:5001/microbits
```

**Salida obtenida:**

```json
[[1,"MB-CLIENTE-001","CLIENTE"],[2,"MB-MESA-001","MESA"]]
```


### Conclusiones Paso 1:

* `python3 main.py` levanta servidor Flask correctamente.
* `GET /health` devuelve `{"ok":true}`.
* `POST /microbit` inserta registros y devuelve `true`.
* `GET /microbits` devuelve la lista con los registros insertados.

## Paso 02 — Modelo relacional real + endpoints mínimos (mesas + asociación)

## Objetivo
Ampliar el esqueleto Flask+SQLite para soportar entidades del dominio restaurante y el CU-01 (asociación cliente <-> mesa), manteniendo integridad referencial (FKs) y evidencias reproducibles.

## Tablas implicadas
- microbit
- mesa
- asociacion

## Endpoints añadidos
- POST /mesa
- GET /mesas
- POST /assoc

## Evidencia (curl + salidas reales)

### 1) Crear mesa (tabla `mesa`)
```bash
curl -X POST http://127.0.0.1:5001/mesa \
  -H 'Content-Type: application/json' \
  -d '{"numero":10,"microbit_mesa_id":4}'
````

Salida:

```json
true
```

### 2) Consultar mesas (obtener mesa_id real)

```bash
curl http://127.0.0.1:5001/mesas
```

Salida:

```json
[[1,10,4,"LIBRE","2025-12-19 10:54:46"]]
```

### 3) Asociar microbit cliente a mesa (CU-01 /assoc)

```bash
curl -X POST http://127.0.0.1:5001/assoc \
  -H 'Content-Type: application/json' \
  -d '{"microbit_cliente_id":3,"mesa_id":1,"rssi":-62,"origen":"DTW"}'
```

Salida:

```json
true
```

### Notas de diseño

* `mesa_id` pertenece a la tabla `mesa`, no a `microbit`.
* La FK en `asociacion(mesa_id)` obliga a crear primero la mesa y evita incoherencias.

# Paso 3 — Pedidos + Notificaciones + Cierre

## Endpoints verificados
- POST /pedido
- GET /pedidos
- POST /notify
- GET /notificaciones
- POST /notify/<id>/ack
- POST /pedido/<id>/delivered

## Evidencia (curl + salidas reales)

### 1) Crear pedido
```bash
curl -X POST http://127.0.0.1:5001/pedido \
  -H 'Content-Type: application/json' \
  -d '{"microbit_cliente_id":3,"estado":"CREADO"}'
````

Salida:

```json
true
```

### 2) Listar pedidos (obtener pedido_id)

```bash
curl http://127.0.0.1:5001/pedidos
```

Salida:

```json
[[1,"CREADO",3,null,"2025-12-19 17:03:38",null]]
```

### 3) Notificar pedido listo (CU-02)

```bash
curl -X POST http://127.0.0.1:5001/notify \
  -H 'Content-Type: application/json' \
  -d '{"pedido_id":1,"microbit_cliente_id":3}'
```

Salida:

```json
true
```
# Paso 4 — Estado de mesas + desconectada por timeout

Queremos proveer un endpoint de “estado en tiempo real” que marque una mesa como DESCONECTADA si no se reciben señales (heartbeat) durante X segundos.

## Endpoints añadidos
- POST /microbit/<id>/heartbeat
- GET /mesas/estado?timeout=<seg>

## Migración (compatibilidad con BD existente)
Se añadió migración para soportar BDs ya creadas, incorporando:
- microbit.last_seen_ts (TEXT)
- microbit.activo (INTEGER)
- microbit.last_seen_epoch (INTEGER) para cálculo robusto del timeout

Verificación:
```bash
sqlite3 restaurante.db "PRAGMA table_info(microbit);"
```

## Evidencia (curl + salidas reales)

### 1) Heartbeat (marca last_seen)

```bash
curl -X POST http://127.0.0.1:5001/microbit/4/heartbeat
```

### 2) Estado con timeout=10 (debe ser LIBRE)

```bash
curl "http://127.0.0.1:5001/mesas/estado?timeout=10"
```
### 3) Listar notificaciones (obtener notif_id)

```bash
curl http://127.0.0.1:5001/notificaciones
```

Salida:

```json

[[1,10,4,"LIBRE","2025-12-21 19:45:19",1766346319,"LIBRE"]]
```

### 4) Simulación desconexión con timeout=0 (debe ser DESCONECTADA)

```bash
curl "http://127.0.0.1:5001/mesas/estado?timeout=0"
[[1,1,3,"ALERT_READY","2025-12-19 17:03:52",null,0]]
```

### 5) ACK de notificación

```bash
curl -X POST http://127.0.0.1:5001/notify/1/ack
```

Salida:

```json
[[1,10,4,"LIBRE","2025-12-21 19:45:19",1766346319,"DESCONECTADA"]]
```


## Nota técnica
Cálculo de timeout usando epoch (strftime('%s','now')) para evitar problemas de parsing de fechas.
```json
true
```

### 6) Cerrar pedido / delivered

```bash
curl -X POST http://127.0.0.1:5001/pedido/1/delivered
```

Salida:

```json
true
```
