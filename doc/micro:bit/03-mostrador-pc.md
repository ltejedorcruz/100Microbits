# Mostrador en PC: dependencias, ejecución y funcionamiento

## Objetivo

Este documento explica cómo preparar el entorno en el PC para ejecutar el **mostrador** (`mostrador.py`):

- Cómo instalar/cargar los paquetes necesarios.
- Cómo lanzar el script.
- Qué hace el mostrador y cómo se integra con el **micro:bit gateway** (puente) y la **API del sistema**.
- Qué salidas se esperan por consola y cómo depurar problemas típicos.

---

## Requisitos

- **Python 3** instalado.
- 1 **micro:bit gateway** flasheado con `gateway.py` y conectado por USB.
- **API del sistema** ejecutándose en segundo plano (Flask en puerto 5001).
- Scripts necesarios:
  - `mostrador.py`
  - `microbit_api_manager.py`

---

## Paso 1 — Crear entorno virtual e instalar paquetes (multi-sistema)

> Recomendado: usar un `venv` para no ensuciar el Python del sistema.

### Linux / macOS

Desde la carpeta principal del proyecto:

```bash
python3 -m venv venv
. venv/bin/activate
pip install pyserial requests
```

### Windows (PowerShell)

Desde la carpeta principal del proyecto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install pyserial requests
```

> **Nota**: También se necesita Flask para la API, pero este se ejecuta por separado.

### Verificación rápida

Comprueba que los paquetes están instalados:

```bash
python -c "import serial; print(serial.__version__)"
python -c "import requests; print(requests.__version__)"
```

---

## Paso 2 — Iniciar la API del sistema

Antes de ejecutar el mostrador, debes tener la API funcionando:

```bash
cd backend
python main.py
```

La API debe mostrar:
```
 * Running on http://0.0.0.0:5001
```

> **Importante**: La API se ejecuta en segundo plano. Mantén esta terminal abierta.

---

## Paso 3 — Conectar el micro:bit gateway

1. Flashea el firmware del gateway en el micro:bit (`gateway.py`).
2. Conecta el micro:bit gateway al PC por USB.
3. Asegúrate de que el micro:bit muestra **`G`** en pantalla.

> El mostrador detecta automáticamente el micro:bit por VID/PID y abre el puerto serie a 115200 baudios.

---

## Paso 4 — Ejecutar el mostrador

### En una nueva terminal (con el entorno activado)

#### Linux / macOS
```bash
python mostrador.py
```

#### Windows
```powershell
python mostrador.py
```

### Salida esperada

- Si el micro:bit aún no está conectado o no se detecta:

```
⏳ Waiting for micro:bit gateway...
```

- Si está conectado correctamente y la API está disponible:

```
--- 🤑 LAUNCHING COUNTER (PC) 🤑 ---
✅ Micro:bit gateway connected: /dev/ttyACM0
✅ Connected to API
--- Loading data from API... ---
Clients loaded: {'CA': 1, 'CB': 2, ...}
Loaded tables: {'A': 1, 'B': 2, ...}
Table occupation loaded: {'A': [], 'B': [], ...}
```

---

## Cómo funciona el mostrador (lógica)

### 1) Qué recibe

El mostrador lee líneas por el puerto serie desde el **micro:bit gateway**. El gateway reenvía mensajes de la red mesh y de los clientes.

Los mensajes relevantes del sistema son:

- `NC:id_temp` → solicitud de activación de nuevo cliente
- `DC:id_temp:nombre_cliente` → solicitud de desactivación de cliente
- `MR:ID:MESA:CLIENTE` → solicitud de asociación (Mesh Request)
- `MA:ID:MESA:CLIENTE` → confirmación (Mesh ACK)
- `MD:ID:MESA:CLIENTE` → eliminación (Mesh Delete)

### 2) Qué hace cuando recibe un NC (Nuevo Cliente)

1. Extrae `id_temp` del mensaje.
2. Llama a la API para activar un cliente disponible.
3. Recibe el nombre asignado (CA, CB, etc.).
4. Envía respuesta `NC:id_temp:nombre_cliente` al cliente.

### 3) Qué hace cuando recibe un MR (Mesh Request)

Cuando llega un `MR`, el mostrador:

1. Extrae `ID`, `MESA` y `CLIENTE`.
2. Llama a la API para registrar la asociación.
3. Genera un `MA` con el mismo `ID` y la misma `MESA/CLIENTE`.
4. Envía una **ráfaga de ACKs** (por defecto 3) para aumentar probabilidad de recepción.

Ejemplo conceptual:

- Entrada:
  - `MR:12345A:A:CA`
- Acción en API: asociar cliente CA a mesa A
- Salida enviada al gateway:
  - `MA:12345A:A:CA` (repetido 3 veces)

### 4) Qué hace cuando recibe un DC (Desconectar Cliente)

1. Extrae `id_temp` y `nombre_cliente`.
2. Llama a la API para desactivar el cliente.
3. Si estaba asociado a una mesa, envía `MD` para desasociarlo.
4. Responde con `DC:id_temp:nombre_cliente` al cliente.

### 5) Qué pasa con MA y MD recibidos

- Si el mostrador recibe `MA`: lo muestra por consola (confirmación de asociación).
- Si recibe `MD`: lo muestra por consola (confirmación de desasociación).

---

## Qué se espera ver en consola

Ejemplo típico durante operación:

```
--- 🤑 LAUNCHING COUNTER (PC) 🤑 ---
✅ Micro:bit gateway connected: /dev/ttyACM0
✅ Connected to API
[NC<->ON]: NC:12345
✅ [API] New client ON: CA (ID: 1)
NC:12345:CA -> New NC ack sent

[MESH_REQ]: MR:1700000A:A:CA
✅ [API] Association OK: Client CA -> Table A
MA:1700000A:A:CA -> New MESH ACKs sent

[DC<->OFF]: DC:67890:CA
✅ [API] Client OFF: CA (ID: 1)
✅ [API] Disassociation OK: Client CA -> Table A
MD:67890:A:CA -> New MESH DELs sent
DC:67890:CA -> New DC ack sent
```

---

## Errores comunes y soluciones (troubleshooting)

### 1) "Waiting for micro:bit..." no desaparece

Causas típicas:
- No está conectado el gateway.
- El gateway no está flasheado con el firmware correcto.
- El cable USB no es de datos.

Acciones:
- Verifica que el micro:bit muestra **`G`**.
- Prueba otro puerto USB y/o cable.
- Asegúrate de usar `gateway.py` (no `gateway_v2.py`).

### 2) "Connected to API" no aparece

Causas:
- La API no está ejecutándose.
- El puerto 5001 está ocupado.

Acciones:
- Verifica que `python main.py` esté ejecutándose en la carpeta `backend/`.
- Comprueba con `curl http://localhost:5001/clientes`.

### 3) Problemas de permisos en Linux

Si no puedes abrir `/dev/ttyACM0`:

- Opción rápida (temporal):
  ```bash
  sudo chmod 666 /dev/ttyACM0
  ```

- Opción recomendada: añadir tu usuario a grupo `dialout` y reiniciar sesión:
  ```bash
  sudo usermod -a -G dialout $USER
  ```

### 4) En Windows el puerto COM cambia

Es normal. Si cambias el USB, el COM puede variar.

El mostrador intenta detectarlo por VID/PID, así que normalmente no hace falta configurar nada.

### 5) Se ven mensajes raros o vacíos

- Asegúrate de que el gateway usa `uart.init(baudrate=115200)`.
- Asegúrate de que el mostrador usa `BAUD_RATE = 115200`.
- Verifica que todos los micro:bits usen `channel=7` y `group=0`.

---

## Integración completa

El mostrador ahora forma parte de un sistema de tres capas:

1. **Capa física**: Micro:bits (clientes, mesas, gateway)
2. **Capa de comunicación**: Mostrador + Gateway (gestión de mensajes en tiempo real)
3. **Capa de persistencia**: API Flask + SQLite (estado del sistema)

---

## Conclusión

- Con `pyserial` y `requests` instalados, el gateway conectado y la API ejecutándose, `mostrador.py` permite:
  - Activar/desactivar clientes dinámicamente.
  - Gestionar asociaciones cliente-mesa a través de la API.
  - Reenviar confirmaciones y desasociaciones a la red mesh.
- El flujo PC ⇄ API ⇄ gateway ⇄ mesas/clientes queda operativo de forma reproducible.
