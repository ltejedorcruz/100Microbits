# **System book(v1.0, 11/11/2025) — Libro PEGS**

**Historial**
- v1.0 - 11/11/2025 - Primera versión de SYSTEM.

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