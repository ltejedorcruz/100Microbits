# Mostrador en PC: dependencias, ejecución y funcionamiento

## Objetivo

Este documento explica cómo preparar el entorno en el PC para ejecutar el **mostrador** (`mostrador_v2.py`):

- Cómo instalar/cargar los paquetes necesarios.
- Cómo lanzar el script.
- Qué hace el mostrador y cómo se integra con el **micro:bit gateway** (puente).
- Qué salidas se esperan por consola y cómo depurar problemas típicos.

---

## Requisitos

- **Python 3** instalado.
- 1 **micro:bit gateway** flasheado con `gateway_v2.py` y conectado por USB.
- Script del mostrador disponible en el PC:
  - `mostrador_v2.py`

---

## Paso 1 — Crear entorno virtual e instalar paquetes (multi-sistema)

> Recomendado: usar un `venv` para no ensuciar el Python del sistema.

### Linux / macOS

Desde la carpeta donde está `mostrador_v2.py`:

```bash
python3 -m venv venv
. venv/bin/activate
pip install pyserial
```

### Windows (PowerShell)

Desde la carpeta donde está `mostrador_v2.py`:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install pyserial
```

### Verificación rápida

Comprueba que `pyserial` está instalado:

```bash
python -c "import serial; print(serial.__version__)"
```

---

## Paso 2 — Conectar el micro:bit gateway

1. Flashea el firmware del gateway en el micro:bit (`gateway_v2.py`).
2. Conecta el micro:bit gateway al PC por USB.
3. Asegúrate de que el micro:bit muestra **`G`** en pantalla.

> El mostrador detecta automáticamente el micro:bit por VID/PID y abre el puerto serie a 115200 baudios.

---

## Paso 3 — Ejecutar el mostrador

### Linux / macOS

```bash
python3 mostrador_v2.py
```

### Windows

```powershell
python mostrador_v2.py
```

### Salida esperada

- Si el micro:bit aún no está conectado o no se detecta:

```
Waiting for micro:bit...
```

- Si está conectado correctamente:

```
--- COUNTER LOGIC (PC) ---
<PUERTO> already connected
```

Donde `<PUERTO>` puede ser:
- Linux: `/dev/ttyACM0` (o similar)
- macOS: `/dev/cu.usbmodemXXXX` (o similar)
- Windows: `COM3`, `COM4`, etc.

---

## Cómo funciona el mostrador (lógica)

### 1) Qué recibe

El mostrador lee líneas por el puerto serie. Esas líneas las imprime el **micro:bit gateway**, que a su vez las recibe por radio desde la red mesh.

Los mensajes relevantes del sistema son:

- `MR:ID:MESA:CLIENTE`  → solicitud de asociación (Mesh Request)
- `MA:ID:MESA:CLIENTE`  → confirmación (Mesh ACK)
- `MD:ID:MESA:CLIENTE`  → eliminación (Mesh Delete)

### 2) Qué hace cuando recibe un MR

Cuando llega un `MR`, el mostrador:

1. Extrae `ID`, `MESA` y `CLIENTE`.
2. Evita duplicados usando una lista de IDs ya atendidos.
3. Genera un `MA` con el mismo `ID` y la misma `MESA/CLIENTE`.
4. Envía una **ráfaga de ACKs** (por defecto 10) para aumentar probabilidad de recepción.

Ejemplo conceptual:

- Entrada:
  - `MR:12345A:A:CA`
- Salida enviada al gateway:
  - `MA:12345A:A:CA`  (repetido 10 veces)

Esto hace que la mesa que originó el `MR` pueda **asociar el cliente** cuando reciba el `MA`.

### 3) Qué pasa con MA y MD

- Si el mostrador recibe `MA`: lo muestra por consola.
- Si recibe `MD`: lo muestra por consola (y queda preparado para integrar lógica adicional, por ejemplo persistencia en API/BD).

---

## Qué se espera ver en consola

Ejemplo típico:

```
--- COUNTER LOGIC (PC) ---
/dev/ttyACM0 already connected
[MESH_REQ]: MR:1700000A:A:CA
MA:1700000A:A:CA -> Nuevos ACKs enviados
```

---

## Errores comunes y soluciones (troubleshooting)

### 1) “Waiting for micro:bit...” no desaparece

Causas típicas:
- No está conectado el gateway.
- El gateway no está flasheado con el firmware correcto.
- El cable USB no es de datos.

Acciones:
- Verifica que el micro:bit muestra **`G`**.
- Prueba otro puerto USB y/o cable.

### 2) Problemas de permisos en Linux

Si no puedes abrir `/dev/ttyACM0`:

- Opción rápida (temporal):

```bash
sudo chmod 666 /dev/ttyACM0
```

- Opción recomendada: añadir tu usuario a grupo `dialout` y reiniciar sesión:

```bash
sudo usermod -a -G dialout $USER
```

### 3) En Windows el puerto COM cambia

Es normal. Si cambias el USB, el COM puede variar.

El mostrador intenta detectarlo por VID/PID, así que normalmente no hace falta configurar nada.

### 4) Se ven mensajes raros o vacíos

- Asegúrate de que el gateway usa `uart.init(baudrate=115200)`.
- Asegúrate de que el PC usa `BAUD_RATE = 115200`.

---

## Conclusión

- Con `pyserial` instalado y el gateway conectado, `mostrador_v2.py` permite:
  - Recibir `MR/MA/MD` desde la red mesh.
  - Confirmar asociaciones enviando `MA` en ráfaga.
- El flujo PC ⇄ gateway ⇄ mesas queda operativo de forma reproducible.
