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


## Conclusiones Paso 1:

* `python3 main.py` levanta servidor Flask correctamente.
* `GET /health` devuelve `{"ok":true}`.
* `POST /microbit` inserta registros y devuelve `true`.
* `GET /microbits` devuelve la lista con los registros insertados.


