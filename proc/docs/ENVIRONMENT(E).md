# **ENVIRONMENT Book (E) - (V1.0, 11/11/2025)**

**Historial**
   - v1.0 - 11/11/2025 - Primera version de ENVIRONMENT.

## E.1 Glosario

- **Micro:bit**  
  Placa de desarrollo con procesador ARM Cortex-M4, 128 KB RAM, 512 KB Flash, equipada con sensores (acelerómetro, magnetómetro, temperatura, táctil, luz) y conectividad Bluetooth 5.0 (BLE).

- **Red mesh**  
  Topología de red donde todos los micro:bits se comunican entre sí, permitiendo la transmisión de datos sin un único punto central de fallo.

- **Mostrador**  
  Interfaz gráfica (API) desarrollada en Python que centraliza la información de pedidos y localización de micro:bits en las mesas.

- **Mesa / Estación fija**  
  Posición física del local equipada con un micro:bit fijo conectado a la red mesh, utilizada para detectar la presencia y ubicación de los micro:bits asignados a los clientes.

- **Cliente**  
  Usuario que realiza un pedido y recibe un micro:bit que se asocia temporalmente a su mesa.

- **Camarero**  
  Personal encargado de entregar pedidos y gestionar la asociación/desasociación de micro:bits en el mostrador.

- **Base de datos**  
  Sistema de registro donde se almacenan los pedidos, las asociaciones entre micro:bits y mesas, y los eventos de conexión/desconexión.

- **DTW (Dynamic Time Warping)**  
  Algoritmo utilizado para determinar la localización del micro:bit del cliente mediante análisis de señales y vibraciones comparadas con las de los micro:bits fijos.

---

## E.2 Componentes del entorno

1. **Hardware externo:**
   - 5 micro:bits (1 en mostrador + 4 distribuidos en mesas).
   - Ordenador conectado por USB para control de la API y registro en base de datos.
   - Baterías externas para los micro:bits ubicados en mesas.

2. **Sistemas externos:**
   - Sistema operativo del ordenador (Windows/Linux) ejecutando la API Python.
   - Módulos de red BLE para comunicación entre dispositivos.
   - Base de datos local o en red (SQLite/MySQL/PostgreSQL).

3. **Actores humanos:**
   - Clientes (interactúan con los micro:bits).
   - Camareros (gestionan asociaciones desde el mostrador).
   - Administrador del sistema (mantiene la red y la base de datos).

4. **Redes y protocolos:**
   - Conectividad Bluetooth 5.0 BLE (para comunicación mesh).
   - Conexión USB entre mostrador y micro:bit principal.

---

## E.3 Restricciones

1. **Hardware:**
   - Cada micro:bit dispone de 128 KB RAM y 512 KB Flash (limitación para almacenamiento de programas y buffers).
   - Limitada capacidad de energía en modo batería.
   - Rango de conexión BLE ≤ 10 metros en entorno cerrado.

2. **Software:**
   - La API del mostrador debe desarrollarse en Python y comunicarse mediante interfaz BLE con los micro:bits.
   - Los micro:bits deben ejecutarse con MicroPython.
   - La base de datos debe permitir consultas en tiempo real sin retardos perceptibles (>500 ms no permitido).

3. **Entorno físico:**
   - Interferencia electromagnética posible entre mesas cercanas.
   - Limitación espacial: máximo 4 mesas conectadas simultáneamente.
   - Debe cumplir normativas de radiofrecuencia y privacidad (BLE + datos personales del cliente).

4. **Operativas:**
   - Cada micro:bit solo puede estar asociado a un pedido a la vez.
   - El sistema debe evitar conflictos de asociación cuando un cliente cambia de mesa.

---

## E.4 Suposiciones

1. La conexión BLE entre micro:bits es estable durante todo el tiempo que el cliente permanezca en el local.  
2. El ordenador del mostrador está encendido y conectado permanentemente.  
3. El software de la API y la base de datos están correctamente sincronizados.  
4. Los micro:bits de las mesas están ubicados en posiciones fijas conocidas.  
5. Los micro:bits tienen suficiente batería para funcionar durante una jornada de trabajo (≥ 8 h).  
6. No hay interferencias graves entre dispositivos Bluetooth cercanos.  
7. Todos los camareros tienen acceso autorizado al sistema del mostrador.  

---

## E.5 Efectos

1. **En la operación del local:**
   - Mejora la trazabilidad de los pedidos y localización de clientes.
   - Reduce los errores de entrega.
   - Permite una respuesta más rápida al cliente mediante vibración del micro:bit asignado.

2. **En los procesos del personal:**
   - El camarero puede gestionar las asociaciones desde el mostrador, optimizando la comunicación.
   - Se digitaliza la gestión de pedidos, reduciendo uso de papel.

3. **En la infraestructura tecnológica:**
   - Introducción de una red mesh BLE local.
   - Generación de registros automáticos en la base de datos sobre movimientos y pedidos.

---

## E.6 Invariantes del entorno

1. Cada mesa debe mantener su micro:bit fijo encendido y en red durante toda la jornada.  
2. En todo momento, un micro:bit asignado a un cliente debe pertenecer exactamente a una mesa (o estar sin asociar).  
3. Las asociaciones entre micro:bits y mesas deben registrarse y persistir en la base de datos.  
4. El mostrador central debe ser siempre el nodo principal de la red mesh.  
5. No se puede borrar ni sobrescribir información de pedidos cerrados (solo archivar).  
6. Las conexiones BLE deben cerrarse correctamente al desasociar un micro:bit.  

