# **ENVIRONMENT Book (E) - (V2.0, 21/01/2026)**

**Historial**
   - v1.0 - 11/11/2025 - Primera version de ENVIRONMENT.
   - v2.0 - 21/01/2026 - Alineación completa con el entorno real del sistema entregado en la rama `main`.

---

## E.1 Glosario

- **Cliente**: entidad lógica que representa a un usuario o dispositivo cliente identificado en el sistema.
- **Mesa**: entidad lógica que representa una mesa del establecimiento.
- **Asociación**: relación vigente entre un cliente y una mesa.
- **Ocupación**: estado del sistema que indica qué clientes están asociados a qué mesas.
- **Backend**: servidor REST que implementa la lógica del sistema.
- **ApiManager**: sistema externo que consume la API REST del backend.
- **Microbit**: dispositivo físico (o script equivalente) utilizado para representar clientes o mesas durante la demostración.
- **Seed**: conjunto de datos base cargados al iniciar el sistema para permitir su uso inmediato.
- **PEGS**: estructura de documentación basada en Project, Environment, Goals y System.

---

## E.2 Componentes del entorno

### E.2.1 Sistemas externos
- **ApiManager**:
  - Consume la API REST del backend.
  - Solicita operaciones de consulta y actualización de la ocupación.
  - No forma parte del sistema desarrollado, pero condiciona su contrato de interfaces.

---

### E.2.2 Plataforma de ejecución
- Sistema ejecutado en entorno local o de laboratorio.
- No requiere conectividad a Internet para su funcionamiento básico.
- Se ejecuta sobre un sistema operativo compatible con Python 3.

---

### E.2.3 Tecnologías y herramientas
- **Lenguaje**: Python 3.
- **Framework backend**: Flask.
- **Base de datos**: SQLite (persistencia local).
- **Control de versiones**: Git + GitLab.
- **Diseño de base de datos**: Excalidraw (modelo ER).
- **Pruebas**: scripts manuales (curl) y pruebas documentadas.

Estas tecnologías forman parte del entorno impuesto del sistema y condicionan su diseño e implementación.

---

### E.2.4 Entorno físico / dispositivos
- Uso de dispositivos **micro:bit** o scripts equivalentes para representar clientes y mesas.
- Los microbits no forman parte del backend, pero sí del entorno de demostración y validación del sistema.

---

## E.3 Restricciones

Las siguientes restricciones son **no negociables** y condicionan el diseño del sistema:

- El sistema debe exponer una **API REST** consumible por ApiManager.
- La persistencia debe realizarse mediante **SQLite**, sin dependencias externas.
- La API debe devolver respuestas en formato **JSON**.
- La integridad referencial debe mantenerse en todo momento.
- Un cliente no puede estar asociado simultáneamente a más de una mesa.
- El sistema debe poder arrancar y operar sin configuración manual compleja.
- La documentación debe seguir la estructura PEGS indicada en el enunciado del proyecto.

---

## E.4 Suposiciones

El diseño del sistema se apoya en las siguientes suposiciones:

- El número de clientes y mesas es reducido (escenario de laboratorio/demostración).
- ApiManager envía peticiones bien formadas conforme al contrato definido.
- No se requiere concurrencia masiva ni alta disponibilidad.
- Los datos base (clientes y mesas) existen o se generan mediante seed al arrancar.
- Los microbits utilizados en la demostración representan correctamente el dominio lógico.

Si alguna de estas suposiciones dejara de cumplirse, el sistema requeriría ajustes de diseño.

---

## E.5 Efectos

El funcionamiento del sistema produce los siguientes efectos en el entorno:

- Actualiza el estado de ocupación del establecimiento.
- Proporciona información centralizada y consistente a sistemas externos.
- Permite una demostración reproducible del flujo operativo.
- Facilita la validación del comportamiento mediante pruebas y documentación.

---

## E.6 Invariantes del entorno

Las siguientes propiedades deben cumplirse **siempre**, independientemente de la ejecución:

- Todo cliente referenciado debe existir previamente en el sistema.
- Toda mesa referenciada debe existir previamente en el sistema.
- No pueden existir asociaciones con referencias inválidas.
- La ocupación reflejada por el sistema debe ser coherente con el estado persistido.
- La documentación del sistema debe reflejar fielmente el estado del repositorio entregado.

Estas invariantes definen las condiciones de consistencia del sistema en su entorno.

