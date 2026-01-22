# Micro:bits Mesa: asociación de clientes y red mesh

## Objetivo

Este documento describe el funcionamiento de los micro:bits **Mesa** (A, B, C, D, E, F, G):

- Qué firmware usa cada mesa.
- Cómo detecta y valida la presencia de un cliente (proximidad + vibración).
- Cómo se construyen y gestionan los mensajes de la **red mesh**.
- Cómo se completa la asociación mediante el ACK del mostrador.

---

## Firmware de mesas

### Archivos

- `mesa_A.py` → Mesa A (`IDENTIFIER = "A"`)
- `mesa_B.py` → Mesa B (`IDENTIFIER = "B"`)
- `mesa_C.py` → Mesa C (`IDENTIFIER = "C"`)
- `mesa_D.py` → Mesa D (`IDENTIFIER = "D"`)
- `mesa_E.py` → Mesa E (`IDENTIFIER = "E"`)
- `mesa_F.py` → Mesa F (`IDENTIFIER = "F"`)
- `mesa_G.py` → Mesa G (`IDENTIFIER = "G"`)

### Dependencias

Las mesas incluyen todas las funciones necesarias en el mismo archivo. **No se necesita copiar** `utils_microbits.py`.

---

## Configuración de radio

Las mesas se comunican por radio con clientes, con otras mesas (mesh) y con el gateway.

Parámetros principales:

- `radio.on()`
- `radio.config(length=100, queue=32, channel=7, group=0)`

> Importante: todos los dispositivos (clientes/mesas/gateway) deben compartir **channel** y **group** para verse.

---

## Entrada: dos tipos de mensajes

Una mesa puede recibir dos tipos de mensajes:

1. **Mensajes de cliente** (asociación inicial)
   - Contienen el identificador del cliente (CA, CB, CC, etc.) y su secuencia de vibración.
   - Formato:

   ```
   CLIENTE:v1,v2,v3,...,v10
   ```

   Ejemplo:
   ```
   CA:1020,1105,1340,1600,1500,1320,1180,1050,980,900
   ```

2. **Mensajes mesh** (entre mesas y mostrador)
   - Tipos: `MR`, `MA`, `MD`
   - Formato:

   ```
   M?:ID:MESA:CLIENTE
   ```

   Ejemplos:
   - `MR:1700000A:A:CA`
   - `MA:1700000A:A:CA`
   - `MD:1700000A:A:CA`

---

## Ventana de vibración local

La mesa calcula continuamente la magnitud del acelerómetro y mantiene una ventana deslizante de **10 muestras**:

- `secuencia_mesa` (lista de 10 valores)
- Si supera 10, elimina el más antiguo.

Esta secuencia se usa como "huella" del golpe en esa mesa para compararla con la del cliente.

---

## Validación de cliente (filtros)

Para evitar asociaciones falsas, la mesa aplica filtros antes de aceptar a un cliente.

### Filtro 1 — Proximidad por RSSI

Se usa la potencia de señal recibida (RSSI, en dBm). Solo se considera si:

- `dbm > UMBRAL_PW`

Por defecto:

- `UMBRAL_PW = -50`

Esto fuerza a que el cliente esté físicamente cerca (misma mesa).

### Filtro 2 — Similitud de vibración (DTW simplificado)

El cliente envía su secuencia de 10 magnitudes. La mesa la compara con su secuencia local:

- Se calcula la suma de diferencias absolutas.
- Se obtiene un promedio (dividiendo por 10).
- Si el promedio es menor que el umbral, se considera "el mismo golpe".

Por defecto:

- `UMBRAL_DTW = 800`

> Nota: se llama "DTW" en el código, pero aquí se usa una comparación simple por diferencia promedio sobre secuencias alineadas (misma longitud).

---

## Creación del mensaje de asociación (MR)

Si el cliente pasa los filtros, la mesa genera un **Mesh Request**:

- Tipo: `MR`
- ID de mensaje: `running_time()` + identificador de la mesa (para hacerlo único)

Formato:

```
MR:ID:MESA:CLIENTE
```

Ejemplo:

```
MR:1700000A:A:CA
```

El mensaje se:

- Añade a `msgs_mesh` (lista de REQs propios pendientes).
- Se envía por radio.

La mesa muestra un **corazón** al detectar asociación en progreso.

---

## Red mesh: inundación controlada

Las mesas forman una red mesh simple por **flooding**:

- Al recibir un mensaje mesh, lo almacenan y lo reenvían.
- Se limita el número de reenvíos para evitar tormentas.

Estructuras principales:

- `mesh_reqs` → REQs reenviados
- `mesh_acks` → ACKs reenviados
- `mesh_dels` → DELs reenviados

Límite:

- `MAX_RESENT = 3`

Cada vez que se reenvía, se incrementa el contador; al llegar al máximo, se elimina.

También se mantiene una lista de IDs recientes por tipo para evitar duplicados:

- `ids_sent_mr`, `ids_sent_ma`, `ids_sent_md`
- `MAX_IDS = 20`

---

## Recepción del ACK del mostrador (MA)

Cuando el mostrador acepta una asociación, envía un `MA` con el mismo `ID`.

### Caso 1 — ACK para esta mesa

Si `m_origen == IDENTIFIER`:

- Se busca el cliente en `msgs_mesh`.
- Se elimina el `MR` pendiente.
- Se añade el cliente a `clients` (lista de clientes asociados en esa mesa).
- La mesa muestra `Image.YES`.

### Caso 2 — ACK de otra mesa

Si no es su origen:

- Se guarda en `mesh_acks`.
- Se reenvía por inundación.

---

## Eliminación de asociación (MD)

`MD` se usa para indicar que un cliente debe desasociarse.

- Si coincide la mesa y el cliente está asociado, se elimina de `clients`.
- Si no coincide, se reenvía por flooding.

---

## Indicadores en pantalla

Durante ejecución, la mesa usa el display para depurar:

- `M` → mesa activa (escuchando)
- Corazon → cliente candidato detectado
- Tick → asociación completada (ACK recibido)

---

## Checklist de validación

- [ ] La mesa está flasheada con su fichero (ej: `mesa_A.py` para mesa A).
- [ ] `channel` y `group` coinciden con clientes y gateway.
- [ ] Al golpear, aparece un corazon y luego un tick si el mostrador responde.

---

## Conclusión

Las mesas implementan la lógica principal de asociación:

- Detectan golpes localmente.
- Validan proximidad y similitud de vibración.
- Crean solicitudes `MR` y participan en una red mesh por inundación.
- Completan la asociación al recibir `MA` del mostrador.