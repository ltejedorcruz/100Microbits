# **System (v1.0, 11/11/2025) — Libro PEGS**

> Este libro es 1/4 de PEGS (P,E,G,S) y especifica **cómo** se comporta el sistema.  
> Referencias: 
* **Goals (G)** → G.4 Funcionalidades y G.5 Escenarios; 
* **Environment (E)** → E.2 Componentes, E.3 Restricciones, E.4 Suposiciones.  
> Regla del Standard Plan: el **System no referencia Project**. :contentReference[oaicite:13]{index=13}


**Historial**  
- v1.0 — 11/11/2025 — Primera versión completa del System.
- v1.1 — 17/11/2025 — Primera versión completa mejorada del System.
- v1.2 - 18/11/2025 — Versión completa final del System.
## S.1 Components

El sistema está formado por una arquitectura distribuida compuesta por dispositivos físicos, software de control y una base de datos central.  
Cada componente cumple una función específica dentro del flujo de localización, gestión de pedidos y comunicación con el cliente.

---

### 1. Mostrador
- **Tipo:** Software + Hardware (PC o Raspberry Pi).  
- **Funciones principales:**
  - Ejecutar la **interfaz gráfica (API)** que permite al camarero gestionar pedidos y asociaciones entre mesas y micro:bits.
  - Conectarse al **micro:bit central** mediante USB o Bluetooth.
  - Servir como **nodo coordinador** de la red mesh BLE, recibiendo y enviando información al resto de micro:bits.
  - Comunicar los eventos (asignaciones, localizaciones, pings, desasociaciones) con la **base de datos**.
- **Elementos de software asociados:**
  - Python 3.x.
  - Módulos de comunicación BLE (`bluepy`, `pyserial`, `bleak` o equivalentes).
  - Controladores de base de datos (`sqlite3`, `mysql.connector`, etc.).
  - Biblioteca DTW (Dynamic Time Warping) para calcular la localización relativa de los micro:bits de cliente respecto a los de mesa.

---

### 2. Micro:bits de mesa (6 unidades)
- **Tipo:** Hardware embebido (microcontrolador ARM Cortex-M4 nRF52833).  
- **Funciones principales:**
  - Detectar la **presencia y posición** de los clientes mediante sensores (acelerómetro, magnetómetro, sensor táctil y luz).
  - Mantener la **comunicación mesh BLE** con el micro:bit central del mostrador.
  - Enviar periódicamente información de su estado y lecturas de sensores.
  - Recibir mensajes de sincronización y alertas (por ejemplo, vibrar o mostrar un icono al cliente).
  - Identificarse mediante un **ID único de mesa** dentro de la red.
- **Programación:** MicroPython con API de radio (`radio`, `microbit`, `uart`).
- **Entradas/salidas relevantes:**
  - **Sensores:** acelerómetro, magnetómetro, temperatura, luz, táctil.
  - **Actuadores:** LED matrix, vibrador o alerta visual integrada.
- **Relación con el entorno:**
  - Cada micro:bit de mesa actúa como un nodo fijo y de referencia para localizar a los micro:bits de cliente cercanos.

---

### 3. Micro:bits de cliente (6 unidades)
- **Tipo:** Hardware embebido (microcontrolador ARM Cortex-M4 nRF52833).  
- **Funciones principales:**
  - Asociarse a un cliente cuando realiza un pedido en el mostrador.
  - Conectarse automáticamente a la red mesh BLE y sincronizar su estado.
  - Intercambiar información con los micro:bits de mesa para determinar la localización mediante **DTW (Dynamic Time Warping)**.
  - Recibir notificaciones desde el mostrador cuando el pedido esté listo (vibración o patrón LED).
  - Desasociarse automáticamente o manualmente cuando el pedido se entrega o el cliente cambia de mesa.
- **Programación:** MicroPython con API `radio` y `uart`.
- **Entradas/salidas relevantes:**
  - **Sensores:** acelerómetro y magnetómetro para determinar movimiento y posición.
  - **Actuadores:** LEDs y vibración para notificaciones.
- **Relación con el entorno:**
  - Los micro:bits de cliente son dispositivos portátiles, llevados por los usuarios para su identificación y localización en el local.

---

### 4. Micro:bit central (coordinador del mostrador)
- **Tipo:** Hardware embebido conectado al PC principal por USB.
- **Funciones principales:**
  - Servir de enlace entre la red mesh (micro:bits de cliente y mesa) y el sistema Python.
  - Gestionar los grupos y canales BLE para comunicación simultánea.
  - Transmitir y recibir datos de localización, estado y asignación.
  - Confirmar las comunicaciones con mensajes ACK al mostrador.
  - Mantener la sincronización entre la red mesh y la base de datos.
- **Entradas/salidas relevantes:**
  - Comunicación UART con el PC del mostrador.
  - Comunicación BLE 5.0 con los micro:bits periféricos.

---

### 5. Base de datos
- **Tipo:** Software persistente (SQLite o MySQL).  
- **Funciones principales:**
  - Almacenar las asociaciones entre pedidos, micro:bits y mesas.
  - Registrar eventos de conexión, desasociación, localización y entrega.
  - Permitir consultas en tiempo real desde la API Python.
  - Guardar el historial de clientes y pedidos.
- **Estructura mínima:**
  - Tabla `pedidos(id_pedido, id_cliente, id_microbit_cliente, mesa_asignada, estado, timestamp)`
  - Tabla `mesas(id_mesa, id_microbit_mesa, estado, timestamp)`
  - Tabla `eventos(tipo, descripcion, fecha)`
  - Tabla `asociaciones(id_cliente, id_microbit_cliente, id_mesa, id_microbit_mesa, activa)`
- **Características adicionales:**
  - Soporta logs automáticos de conexión y errores.
  - Actualización en tiempo real a través de la API del mostrador.

---

## S.2 Functionality

Cada componente descrito en **S.1** aporta un conjunto de comportamientos funcionales y no funcionales que definen la operación del sistema completo.

### S.2.1 Funcionalidad del Mostrador (API Python)
- **Gestión de pedidos**
  - Crear, editar y cerrar pedidos.
  - Asociar un micro:bit a un pedido y a una mesa específica.
- **Gestión de red**
  - Conectarse al micro:bit central por USB o BLE.
  - Enviar mensajes de “ping” o notificación al micro:bit correspondiente.
  - Recibir información de localización desde los micro:bits de mesa.
- **Gestión de base de datos**
  - Registrar automáticamente cada evento (pedido creado, asociado, cerrado).
  - Consultar el estado actual de cada mesa y micro:bit.
- **Interfaz de usuario**
  - Mostrar gráficamente las mesas, su estado y los micro:bits asociados.
  - Permitir al camarero reasignar o desasociar micro:bits manualmente.

### S.2.2 Funcionalidad de los Micro:bits de Mesa
- **Localización**
  - Detectar en qué mesa se encuentra el micro:bit del cliente mediante DTW (Dynamic Time Warping) sobre patrones de vibración.
- **Comunicación**
  - Transmitir su estado al micro:bit central mediante la red mesh BLE.
  - Recibir pings de aviso cuando un pedido está listo.
- **Interacción con el usuario**
  - Activar vibración o LEDs cuando el pedido está en camino.
  - Mostrar iconos o mensajes simples (por ejemplo, `Image.HAPPY` o `Image.SAD`).
- **Sincronización**
  - Sincronizar su estado interno (activo, inactivo, en espera) con la API central.
  - Gestionar reconexiones automáticas en caso de pérdida de señal BLE.

### S.2.3 Funcionalidad del Micro:bit Central
- **Receptor-transmisor principal**
  - Encaminamiento de todos los mensajes mesh.
  - Control de grupos BLE para segmentar la comunicación por mesa o pedido.
- **Validación y reenvío**
  - Confirmar recepción de mensajes (“ACK”) hacia la API Python.
  - Gestionar reintentos si un micro:bit no responde.
- **Seguridad de datos**
  - Encriptar mensajes o asignar canales/grupos de comunicación únicos.
  - Supervisar los niveles de potencia y RSSI de la señal.

### S.2.4 Funcionalidad de la Base de Datos
- **Persistencia**
  - Registrar cada acción realizada en la API o en los micro:bits.
- **Consistencia**
  - Garantizar integridad entre pedidos, micro:bits y mesas.
- **Disponibilidad**
  - Permitir consultas concurrentes sin bloqueo.
- **Rendimiento**
  - Responder a consultas en menos de 500 ms (requisito no funcional).

### S.2.5 Funcionalidades no funcionales del sistema completo
- **Escalabilidad:** Posibilidad de ampliar a más micro:bits o mesas sin rediseñar la arquitectura.  
- **Fiabilidad:** Capacidad de reconectar automáticamente micro:bits desconectados.  
- **Usabilidad:** Interfaz simple para el camarero, sin necesidad de conocimientos técnicos.  
- **Seguridad:** Comunicación BLE cifrada y acceso controlado al sistema del mostrador.  
- **Portabilidad:** Ejecución del software Python en Linux o Windows.  
- **Tolerancia a fallos:** Registro automático de eventos y recuperación del estado tras reinicio.

---

## **S.3 Interfaces**

El sistema de gestión de pedidos interactúa con varios componentes externos a través de interfaces bien definidas, permitiendo una comunicación eficiente entre los diferentes actores del proceso.

### **Interfaz de Usuario/Cliente (UI)**
- **Descripción**: La interfaz de usuario será el Micro:bit asociado a su pedido a través del cual los clientes podrán ser avisados del estado de su pedido y recibir la comanda de forma precisa a su mesa por el camarero.
- **Funcionalidades**:
  - Registro de pedidos: El cliente realiza el pedido en el mostrador y al realizar el pago se la asigna un Micro:bit.
  - Notificaciones: El Micro:bit del cliente recibe notificaciones en tiempo real sobre el estado de su pedido mediante luces y vibraciones, cuando desde el mostrador se avise que ya está en camino el pedido.
  
### **Interfaz del Camarero/Personal**
- **Descripción**: Los camareros utilizarán una interfaz en el mostrador, (a través de una API) para gestionar los pedidos. Esta interfaz mostrará la localización de cada mesa asociada a un pedido y permitirá asociar y desasociar un pedido de un cliente.
- **Funcionalidades**:
  - Asignación de pedidos: El camarero puede asociar un pedido a un Micro:bit antes de darselo al cliente.
  - Notificación al cliente: El camarero envía una notificación al cliente indicando, (su Micro:bit asociado a una mesa),  que su pedido está en camino, utilizando la API.
  - Actualización de estado: Los camareros podrán actualizar el estado de los pedidos (en preparación, en camino, entregado/terminado).

### **Interfaz del Personal (API)**
- **Descripción**: La interfaz de administración permite a al personal gestionar el sistema en su totalidad, desde la asignación de pedidos a Micro:bits, hasta su deasociación de su pedido.
- **Funcionalidades**:
  - Gestión de pedidos: Los camareros o personal trabajador puede visualizar el estado de todos los pedidos en tiempo real y la localización de la mesa a servir la comanda
  - Consulta de mesas: Acceso a localización de cada mesa asociada a un cliente, con posibilidad de avisar de que la comanda está en camino o desasociarla cuando ya se ha servidor.

---

## **S.4 Escenarios de Uso Detallados**

### **Escenario 1: Registro de Pedido**

- **Descripción**: El cliente entra en el restaurante, se dirige al mostrador y realiza un pedido.
- **Flujo**:
  1. El cliente ingresa al restaurante y le indica su pedido al camarero que esté en el mostrador.
  2. El cliente paga el pedido.
  3. El camarero tras anotar la comanda y cobrar al cliente, asignia dicho pedido a un Micro:bit y se lo entrega al cliente.
  4. El cliente con su Micro:bit asignado para identificar su comanda, elige mesa donde sentarse.
  5. Una vez ha elegido la mesa el cliente, enlaza su Micro:bit con el Micro:bit de la mesa con un pequeño golpe o vibración (DTW), y mediante la red mesh, llega la mesa asignada al Micro:bit central del mostrador y se guarda en la base de datos.
  6. Puede que se cambie de mesa en el proceso, por lo que si ya tenía asignada otra mesa, cuando se asocie a otra, le llega la notificación al mostrador y se guarda el cambio en la base de datos.


### **Escenario 2: Asociación del Pedido a la Mesa**

- **Descripción**: El cliente se sienta en una mesa y asocia su Micro:bit con la mesa correspondiente para que el sistema pueda gestionar su localización.
- **Flujo**:
  1. Una vez ha elegido la mesa el cliente, enlaza su Micro:bit con el Micro:bit de la mesa con un pequeño golpe o vibración (DTW).
  2. El sistema detecta la ubicación del Micro:bit del cliente mediante una red mesh, llegando la mesa asignada al pedido al mostrador y actualiza la base de datos con la información.
  3. Puede que se cambie de mesa en el proceso, por lo que si ya tenía asignada otra mesa, cuando se asocie a otra, le llega la notificación al mostrador y se guarda el cambio en la base de datos.
  4. El pedido se encuentra ahora vinculado a la mesa del cliente y cualquier cambio en el estado del pedido será actualizado en tiempo real desde la API del mostrador.


### **Escenario 3: Notificación de Pedido Listo**

- **Descripción**: La cocina termina el pedido y el camarero notifica al cliente que su pedido está en camino.
- **Flujo**:
  1. La cocina termina de preparar el pedido y un camaero lo marca como 'en camino' en el sistema.
  2. Al cambiar a ese estado el pedido, se envía una notificación al Micro:bit del cliente, avisándole mediante luces y vibraciones del Micro:bit. Por lo que, se da cuenta, que esta en camino su pedido.


### **Escenario 4: Entrega del Pedido al Cliente**

- **Descripción**: El camarero entrega el pedido al cliente y recoge el Micro:bit.
- **Flujo**:
  1. El camarero lleva el pedido a la mesa del cliente, trasnotificar que está en camino.
  2. El cliente recibe el pedido y el camarero recoge el Micro:bit.
  3. En caso de olvido por parte del camarero de recoger el Micro:bit tras entregar el pedido, en el mostrador sigue registrada la mesa como comanda 'en camino', por lo que se puede dar cuenta nada más pasar por el mostrador.
  3. El camarero desasocia el Micro:bit del pedido a través de la interfaz de administración del mostrador, API.
  4. El sistema marca el pedido como entregado y el Micro:bit queda disponible para nuevos pedidos.

---

### **Escenario 5: Desasociación del Micro:bit**

- **Descripción**: Cuando el pedido ha sido entregado, el camarero debe recoger el Micro:bit del cliente y desasociarlo del pedido.
- **Flujo**:
  1. El camarero recoge el Micro:bit del cliente y lo desasocia del pedido en la interfaz del mostrador, API.
  2. El sistema actualiza la base de datos, liberando el Micro:bit para ser utilizado en futuros pedidos.

---


## S.5 Prioritization

### S.5.1 Estrategia (MoSCoW + Releases)
- **MUST — r1 (MVP):** CU-01 Asociar cliente↔mesa; CU-02 Notificar; logging USB→CSV; métricas p95 operativas.
- **SHOULD — r1.1:** Reasociación mesa↔mesa sin reiniciar; reintentos exponenciales; dashboard mínimo en Mostrador.
- **COULD — r1.2:** Heurística híbrida gesto+RSSI/DTW; duty cycle de beacons (ahorro); eco mesa en notificación.
- **WON’T ahora (ver G.6):** pagos, fidelización, inventario. ↗︎ G.6.  <!-- Goals cross-ref -->
  
### S.5.2 Mapa CU ↔ Componentes ↔ Datos
| CU | S-RADIO/BLE | S-CLIENTE | S-MESA | S-MOSTRADOR/API/BD | S-LOG | Datos |
|----|-------------|-----------|--------|---------------------|-------|------|
| CU-01 Asociar | `ASSOC_REQ/ACK`, `BEACON`, `LOC_UPDATE` | LED/btn/gesto | gesto+RSSI, arbitraje | `POST /assoc` → BD `ASSIGNED` | USB CSV | `idCli,idMesa,RSSI,ts` |
| CU-02 Notificar | `ALERT_READY` (+ACK opc.) | patrón LED/vibra | eco opc. | `POST /notify`, `DELIVERED` | USB CSV | `idCli,lat_ms,ok` |
| CU-03 Cerrar | `DELIVERED` | reset estado | — | `POST /delivered` → `DONE` | USB CSV | `idCli,ts_close` |

> **Parámetros radio base (MicroPython):** `channel∈[0..83]`, `group∈[0..255]`, `power∈[0..7]`, `queue=3` (defecto), `length≤251`; usar `receive_full()` para payload+**RSSI (dBm)**. Ajustes documentados por release. 

### S.5.3 Dependencias técnicas y de entorno
- **r1 exige** E.2 disponible (≥5–6 µbits y PC), BLE **≤10 m**, **1 pedido/µbit**, **batería ≥8 h** (E.3/E.4). Si cae un supuesto E.4 ⇒ replanificar. 
- **CU-02 depende** de estado `ASSIGNED` (CU-01).
- **Reintentos/colas:** dimensionar con `queue≥3`; si hay pérdidas, espaciar periodo o subir `queue`/`power`.

### S.5.4 Configuración validada (Design of Experiments — DoE)
Ejecutaremos un barrido mínimo de parámetros por release para fijar **config recomendada**:
- **Canal**: {7, 20, 40}; **Group**: {42, 99}; **Power**: {4, 7}; **Queue**: {3, 10}; **Length**: {32, 64}.  
- Métricas objetivo: `t_alert p95`, ratio entrega, % colisión, % drop (cola).  
- Resultado: tabla “**CFG-r1**” en README de S con la mejor combinación por entorno (aula vacía/ocupada).

### S.5.5 Presupuestos (targets por release)
- **Asociación (r1):** `t_assoc p95 ≤ 1 s`; **colisión ≤ 5 %** (4 mesas).
- **Alerta (r1):** `t_alert p95 ≤ 300 ms` a 5–10 m (0/1 tabique).
- **Cierre (r1):** `t_close ≤ 1 s`.
- **Fiabilidad (r1):** éxito ≥ **95 %** (calibrado con CFG-r1).
- **Consumo (r1.1):** **≥8 h** en mesa (estimado con duty cycle beacons).

### S.5.6 Criterios de “Promoción” entre releases (Quality Gates)
- **r1 → r1.1:** T-ASSOC-01 y T-ALERT-02 superadas (S.6.1); 0 bugs críticos; CFG-r1 publicada.
- **r1.1 → r1.2:** re-asociación 10/10; caída de drops al cambiar `queue=10` en T-QUEUE-04; dashboard básico activo.

---

## S.6 Verification and Acceptance Criteria

### S.6.1 Matriz de aceptación por CU (funcional)
| CU | Métrica | Umbral (aceptación) | Oráculo | Condiciones |
|----|--------|----------------------|---------|------------|
| **CU-01** Asociar | `t_assoc` (gesto→ACK) | p95 ≤ **1 s** | marca en cliente + `ASSOC_ACK` en log | 4 mesas, 1 cliente, 5 m |
| | Colisiones | ≤ **5 %** | % `ERR{COLLISION}` | 2 mesas adyacentes |
| **CU-02** Notificar | `t_alert` (mostrador→cliente) | p95 ≤ **300 ms** | ACK/registro en cliente | 5 m y 10 m; 0/1 tabique |
| | Éxito de entrega | ≥ **95 %** | recibidos/enviados | 50 envíos por distancia |
| **CU-03** Cerrar | `t_close` | ≤ **1 s** | estado `DONE` + reset cliente | mesa fija; mostrador activo |

> **Notas HW/SW**: `radio.config(channel, group, power, queue, length)`; **cola=3** (descarta si llena); `receive_full()` para leer RSSI (dBm) y diagnosticar pérdidas. Trazas por **USB/REPL** (mu-editor). 

### S.6.2 Pruebas funcionales (T-*)
- **T-ASSOC-01 (CU-01)**: 30 asociaciones con 4 mesas.  
  **Pasos:** fijar `channel/group/power/queue`; beacons 500 ms; cliente ejecuta gesto; medir `t_assoc` hasta `ASSOC_ACK`; contar colisiones y RSSI medio. **Aceptar** si S.6.1.
- **T-ALERT-02 (CU-02)**: 50 avisos a 5 m + 50 a 10 m (0/1 tabique).  
  **Pasos:** enviar `ALERT_READY` cada 2 s; medir latencia en cliente; ratio entrega. **Aceptar** si p95 ≤ 300 ms y ≥95 %.
- **T-CLOSE-03 (CU-03)**: 20 cierres. **Aceptar** si `t_close ≤ 1 s` y vuelta a `UNASSIGNED`.

**Formato de log común (USB→CSV):**  
`ts,test_id,msg,idCli,idMesa,rssi,lat_ms,result` (lat_ms vacío si no aplica).

### S.6.3 Ensayos no funcionales (robustez, rendimiento, consumo)
- **T-QUEUE-04 (robustez cola):** saturar `queue` con `length=32`, periodo 100 ms (cola=3) y repetir con `queue=10`.  
  **Esperado:** caída notable con `queue=3`; mejora con `queue=10` → documentar en CFG-r1.
- **T-RSSI-05 (calibración):** curva `RSSI(d)` a 1–10 m; fijar umbrales de arbitraje por proximidad (colisiones).  
- **T-INT-06 (interferencias):** repetir T-ALERT-02 con aula ocupada (BT/Wi-Fi activos); reportar degradación y canal óptimo ({7,20,40}).  
- **T-DUR-07 (duración batería, mesas):** patrón beacons 500 ms; medir caída de voltaje/tiempo de actividad; **objetivo ≥8 h**.  
- **T-REC-08 (reconexión):** apagar/encender mesa/cliente en medio de T-ALERT-02; tiempo de recuperación ≤3 s; sin “orphan states”.

### S.6.4 Integridad de datos y API (Mostrador/BD)
- **T-DB-09 (consistencia):** por cada `ASSOC_ACK` debe haber fila `ASSIGNED` y al cerrar `DONE`; no se permite borrar (solo archivar).  
- **T-API-10 (latencia API):** llamadas `POST /assoc`, `/notify`, `/delivered` ≤500 ms (local); 0 errores 5XX en 100 invocaciones.  
- **T-AUD-11 (auditoría):** cada evento clave (`ASSOC_*`, `ALERT_*`, `DELIVERED`) aparece **una vez** en CSV y BD (correlación por `ts`).

### S.6.5 Condiciones del entorno (→ E) y variaciones
- **E.3 Restricciones:** BLE **≤10 m**, energía limitada, máximo 4 mesas simultáneas, privacidad.  
- **E.4 Supuestos:** PC mostrador encendido; mesas fijas; **batería ≥8 h**; sin interferencias graves.  
- **Variaciones:** se ensayan 3 canales, 2 grupos y 2 potencias (DoE en S.5.4). Si un supuesto cae ⇒ abrir riesgo y re-planificar.

### S.6.6 Gestión de errores (códigos/recovery)
- **TIMEOUT** (sin ACK ≤1 s): reintentos exponenciales (0.2/0.5/1/2 s) hasta 30 s; log `ERR{TIMEOUT}`; UI cliente “X”.
- **COLLISION** (dos mesas detectan): gana mayor **RSSI**; perdedora `ERR{COLLISION}` y descarta.
- **BUSY/QUEUE_DROP** (cola llena): aumentar `queue` o espaciar periodo; log `ERR{BUSY}`.

### S.6.7 Cobertura mínima y muestreo
- **r1:** T-ASSOC-01 (n≥30), T-ALERT-02 (n≥100 total), T-CLOSE-03 (n≥20), T-QUEUE-04 (2 perfiles), T-DB-09 (20 transacciones).  
- **Repetición por configuración:** al menos las 2 mejores CFG-r1 de S.5.4.

### S.6.8 Aceptación de release (gate final)
- Cumplir **todas** las filas de S.6.1 + **0 críticos** en T-*; publicar **CSV + capturas + vídeo corto** en MR; registrar CFG-r1.


---
**Changelog:** v1.2 (18/11/2025) — Versión completa final del System.
