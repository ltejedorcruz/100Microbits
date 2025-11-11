# **GOALS book (G) - (v1.0, 11/11/2025)**

**Historial**
- v1.0 - 11/11/2025 - Primera versión de GOALS.

## **G.1 Contexto y Objetivo General**

El proyecto tiene como objetivo mejorar la **gestión de pedidos** en restaurantes del cliente, proporcionando una solución digital que permita a los clientes realizar pedidos en el mostrador y llevarse un identificador que avisa cuando está su pedido, mientras que los empleados gestionan estos pedidos de forma eficiente.

El sistema ayudará a reducir los errores en los pedidos y a agilizar la comunicación entre los clientes y el personal, mejorando la **experiencia del cliente** y optimizando el **proceso de trabajo** del restaurante.
Debido a que el cliente ya sabe cuando va a llegar el pedido, y por parte del personal, sabe en todo momento en que mesa se encuntra el cliente de cada comanda.

---

## **G.2 Situación Actual**

Actualmente, la cadena de restaurantes del cliente utiliza un sistema de pedidos completamente manual y de servicio a mesa, donde los clientes deben interactuar con los camareros para realizar sus pedidos, y el personal debe buscar a que mesa hay llevar cada comanda.

El proceso actual carece de un sistema centralizado que permita a los empleados gestionar los pedidos de manera eficiente y la localización de cada mesa a servir. La falta de un sistema digitalizado aumenta el riesgo de errores en la toma de pedidos y entrega de los mismos, lo que afecta negativamente la satisfacción del cliente.

---

## **G.3 Beneficios Esperados**

Los beneficios que se esperan con la implementación del sistema incluyen:

- **Mejora en la eficiencia** del proceso de toma de pedidos; pero sobretodo, el control casi absoluto por parte del personal trabajor de la situación de los clientes en el restaurante en cuestión.
- **Reducción de errores** en la toma de pedidos, ya que el sistema estará diseñado para evitar malentendidos entre clientes y empleados una vez la comanda está lista para servir.
- **Optimización del tiempo** en el proceso trasladar la comanda a la mesa del cliente en cuestión, debido a que desde el mostrador se sabe a través de la API creada la localización de la mesa de cada cliente.
- **Mejora en la experiencia del cliente**, proporcionando un servicio más rápido y preciso, y reduciendo los tiempos de espera y errores.
- **Mejora en la productividad** de los empleados, al permitirles gestionar los pedidos de manera más eficiente, reduciendo las tareas repetitivas y el tiempo dedicado a buscar la mesa de cada cliente.
- **Rendimiento económico creciente** tanto por parte de la empresa que nos pide el producto, la cual al ofrecer un servicio óptimo, aumentará sus ganancias al atraer a mucho más público. Como por parte de nuestra empresa, donde pediremos un presupuesto inicial de 3 millones de euros por dicho diseño del servicio.

---

## **G.4 Descripción General de Funcionalidades**

El sistema de gestión de pedidos tendrá las siguientes funcionalidades principales:

- **Pedido asociado a un cliente**: Los clientes realizarán el pedido en el mostrador del local, y una vez pagado, se le asignará un Micro:bit, el cual irá asociado a dicho pedido.
- **Gestión de pedidos**: Una vez el cliente esté situado en una mesa, con una vibración cercana al Micro:bit de la mesa (DTW), se asocia el Micro:bit a esa mesa. Una vez asociado, el Micro:bit de la mesa envía la localización de la comanda mediante la Red mesh diseñada entre mesas hasta el mostrador, sabiendo donde está en todo momento. Se puede cambiar de mesa mediante el mismo método, una vez detectado en otro Micro:bit de otra mesa, se desasocia la mesa anterior y se relaciona con la nueva la comanda.
- **Notificaciones en tiempo real**: El sistema notificará a los clientes cuando su pedido esté listo y en camino para ser servido, mediante vibración y luces. Esta notificación la mandará el camarero a servir dicha comanda desde el mostrador mediante la API diseñada, marcando la mesa asociada al pedido como 'comanda terminada y en camino'.
- **Pediddo entregado**: Una vez la comanda es entregada en la mesa correspondiente, el camarero se levará el Micro:bit del cliente, y desde el mostrador se desasociará dicho Micro:bit del pedido. En caso de olvido de recogida del Micro:bit por parte del camarero, se podrán dar cuenta los camareros mediante la API del mostrador donde aparecerán las comandas ya terminadas y en camino, por lo que se darán cuenta que no se recogío el Micro:bit.
- **Interfaz de administración**: El personal del local tendrá a la disposición del mostrador, una API, en la que se ve reflejada la localización de cada mesa con su pedido asignado, guardándolo en una base de datos. Dónde se puede asociar y desasociar un pedido específico a cada Micro:bit de un cliente.

---

## **G.5 Escenarios de Uso de Alto Nivel**

- **Escenario 1**: El cliente ingresa al restaurante y realiza un pedido en el mostrador.
- **Escenario 2**: El camarero registra la comanda y una vez el cliente pague, se le asigna la comanda a un Micro:bit que se le da al cliente. Dicha comanda queda en manos de la cocina hasta su finalización.
- **Escenario 3**: El cliente se sienta en una mesa y con un pequeño golpe o vibración, asocia su Micro:bit al de la mesa, quedando registrada su localización en la base de datos del mostrador.
- **Escenario 4**: Desde la cocina, se termina la comanda y el camarero a servir, notifica mediante la API que la comanda ya está en camino a la mesa.
- **Escenario 5**: El cliente recibe la notificación en su Micro:bit, mediante sus luces y vibraciones, y espera a que llegue el camarero con el pedido y se lleve el Micro:bit de vuelta.
- **Escenario 6**: El camarero una vez entregado el pedido, recoge el Micro:bit del cliente y lo desasocia al pedido en la API del mostrador. Quedando libre dicho Micro:bit hasta una nueva comanda que se le asocie.

---

## **G.6 Limitaciones y Exclusiones**

- **Limitaciones**: El sistema no incluirá **gestión de inventarios** ni la integración con **sistemas de fidelización de clientes**, ni **sistemas de pagos**. La gestión de estos aspectos se llevará a cabo a través de otros sistemas externos.
- **Exclusiones**: El sistema no permitirá **modificar precios** de los productos ni **comandas ya realizadas y pagadas**, ya que estos aspectos se gestionarán manualmente por los administradores o por APIs externas desde el mostrador.

---

## **G.7 Partes Interesadas y Fuentes de Requisitos**

- **Partes interesadas**:
  - **Gerente del restaurante**: Responsable de la implementación y supervisión del sistema.
  - **Camareros**: Personal que interactuará con el sistema para gestionar asignación y entrega de pedidos.
  - **Clientes**: Usuarios finales que recibirá su pedido de forma precisa por parte del personal y con aviso previo.
  - **Equipo de desarrollo**: Encargados de implementar el sistema y asegurarse de que cumpla con los requisitos dados por el cliente.

  
- **Fuentes de requisitos**:
  - **Entrevistas con el gerente/dueño de franquicia de restaurantes**: Para obtener una comprensión clara de los procesos actuales y las necesidades del sistema.
  - **Documentación de Micro:bit**: Para obtener información necesaria para la implentación del sistema y ver las limitaciones del mismo.
  - **Estudio de sistemas de gestión de pedidos existentes**: Para identificar las mejores prácticas y características necesarias.

---
