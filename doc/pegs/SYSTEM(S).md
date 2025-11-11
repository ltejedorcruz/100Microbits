# System Book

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
