# **System (v2.0, 21/01/2026) — Libro PEGS**

> Este libro es 1/4 de PEGS (P,E,G,S) y especifica **cómo** se comporta el sistema.  
> Referencias: 
* **Goals (G)** → G.4 Funcionalidades y G.5 Escenarios; 
* **Environment (E)** → E.2 Componentes, E.3 Restricciones, E.4 Suposiciones. 

**Historial**  
- v1.0 — 11/11/2025 — Primera versión completa del System.
- v1.1 — 17/11/2025 — Primera versión completa mejorada del System.
- v1.2 - 18/11/2025 — Versión completa final del System.
- v2.0 — 21/01/2026 — Alineación al producto final en `main` (API de clientes/mesas/asociaciones).


## S.1 Componentes del sistema

El sistema se estructura en los siguientes componentes principales:

### S.1.1 Backend REST
Implementado en `src/backend/`, constituye el núcleo funcional del sistema.

Responsabilidades:
- Exponer una API REST para la gestión de clientes, mesas y asociaciones.
- Validar peticiones y mantener la coherencia del dominio.
- Orquestar el acceso a la base de datos.

Tecnología:
- Python 3
- Framework Flask

---

### S.1.2 Base de Datos
Sistema de persistencia local basado en SQLite.

Responsabilidades:
- Almacenar clientes, mesas y asociaciones vigentes.
- Garantizar integridad referencial y unicidad.
- Mantener el estado entre reinicios del sistema.

Estructura lógica:
- Tabla `cliente`
- Tabla `mesa`
- Tabla `asociacion`

El esquema está documentado mediante un modelo ER y su correspondiente modelo relacional.

---

### S.1.3 Scripts de microbits
Ubicados en `src/microbits/`.

Responsabilidades:
- Simular o representar el comportamiento de dispositivos físicos (microbits).
- Proveer soporte a la demostración y pruebas del sistema.
- Facilitar la interacción con el backend durante la ejecución del proyecto.

Estos scripts no forman parte del backend productivo, pero sí del sistema entregado como soporte funcional y demostrativo.

---
### S.1.3 Scripts de microbits
Ubicados en `src/microbits/`.

Responsabilidades:
- Representar el comportamiento de dispositivos físicos (microbits) a nivel de demostración.
- Servir como soporte para la validación del sistema y la ejecución de escenarios de uso.
- Facilitar la interacción controlada con el backend durante pruebas y demostraciones.

Estos scripts no forman parte del backend productivo ni del contrato API, pero sí del sistema entregado como soporte funcional y demostrativo.


### S.1.4 Documentación técnica
Ubicada en `doc/`.

Incluye:
- Documentación PEGS.
- Documentación de base de datos (ER y modelo relacional).
- Documentación de pruebas.

Forma parte del sistema como **artefacto verificable**, necesario para comprensión, mantenimiento y evaluación.

---

## S.2 Funcionalidades del sistema

### S.2.1 Gestión de clientes
El sistema permite:
- Mantener un conjunto de clientes identificables de forma única.
- Consultar el estado de los clientes existentes.
- Activar un cliente disponible para su uso operativo.
- Desactivar un cliente, liberando cualquier asociación activa.
- Eliminar clientes del sistema.

---

### S.2.2 Gestión de mesas
El sistema permite:
- Crear mesas.
- Consultar mesas existentes.
- Eliminar mesas.

---

### S.2.3 Gestión de asociaciones cliente–mesa
El sistema permite:
- Asociar un cliente a una mesa.
- Reasociar un cliente a otra mesa (manteniendo unicidad).
- Desasociar un cliente.
- Consultar la ocupación actual del sistema.

Restricciones:
- Un cliente no puede estar asociado a más de una mesa simultáneamente.
- Una mesa puede tener varios clientes asociados.

---

### S.2.4 Inicialización y persistencia
Al arrancar:
- Se crean las tablas necesarias si no existen.
- Se validan las estructuras de la base de datos.
- Se cargan datos base (seeds) para permitir la demostración.

---

## S.3 Interfaces externas

### S.3.1 API REST

El sistema expone una API REST basada en HTTP y JSON.

#### Clientes
- `GET /clientes`
- `POST /cliente`
- `GET /cliente/<id>`
- `GET /cliente/del/<id>`
- `GET /cliente/on`
- `GET /cliente/off/<id>`

#### Mesas
- `GET /mesas`
- `POST /mesa`
- `GET /mesa/<id>`
- `GET /mesa/del/<id>`

#### Asociaciones
- `GET /assocs`
- `POST /assoc`
- `POST /deassoc`

Todas las respuestas se devuelven en formato JSON y utilizan códigos HTTP estándar.

---

### S.3.2 Sistemas externos
El principal consumidor del sistema es un **ApiManager** externo, que:
- Consulta la ocupación.
- Solicita asociaciones y desasociaciones.
- Activa y desactiva clientes.

---

## S.4 Escenarios de uso
Los siguientes escenarios describen el comportamiento del sistema desde el punto de vista operativo, alineados con los objetivos definidos en el libro GOALS.

### S.4.1 Asociación de un cliente a una mesa
1. Un sistema externo solicita un cliente libre.
2. El sistema devuelve un cliente disponible.
3. El sistema externo solicita asociar el cliente a una mesa.
4. El sistema registra la asociación.
5. La ocupación queda reflejada en la consulta.

---

### S.4.2 Desasociación y liberación
1. El sistema externo solicita desasociar un cliente.
2. El sistema elimina la asociación.
3. El sistema externo solicita desactivar el cliente.
4. El cliente queda libre y disponible.

---

## S.5 Variantes y priorización

Funcionalidades críticas:
- Gestión de asociaciones.
- Consulta de ocupación.
- Persistencia estable.

Funcionalidades secundarias:
- Scripts de microbits como soporte.
- Documentación de pruebas detallada.

Funcionalidades excluidas:
- Gestión de pedidos.
- Notificaciones.
- Algoritmos avanzados de localización.

---

## S.6 Verificación y criterios de aceptación

### CA-1 Arranque del sistema
Dado el sistema arrancado desde cero, cuando se inicia el backend, entonces las tablas existen y los datos base están disponibles.

---

### CA-2 Asociación válida
Dado un cliente activo y una mesa existente, cuando se solicita una asociación, entonces la ocupación refleja correctamente dicha asociación.

---

### CA-3 Unicidad de asociación
Dado un cliente ya asociado, cuando se asocia a otra mesa, entonces solo existe la nueva asociación.

---

### CA-4 Desactivación
Dado un cliente asociado, cuando se desactiva, entonces no permanece ninguna asociación activa.

---

### Evidencias
- Scripts de prueba manual (curl).
- Capturas de ejecución.
- Documentación en `doc/test/`.
- Estado persistente verificable en la base de datos SQLite.

---
**Changelog:** v2.0 (21/01/2026) — Alineación al producto final en `main` (API de clientes/mesas/asociaciones).
