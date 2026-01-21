# Casos de Uso del Sistema
(Formato Cockburn – Standard Plan)

Este documento describe los **casos de uso** del sistema, siguiendo la notación  propuesta por Cockburn y utilizada en el *Handbook of Requirements and Business Analysis*.

Los casos de uso describen el comportamiento del sistema desde el punto de vista de los actores externos, y están alineados con:
- El libro **GOALS (G)** del PEGS.
- El libro **SYSTEM (S)** del PEGS.
- La implementación final del backend REST en la rama `main`.

---

## UC-01 — Activar cliente disponible

**Name:** Activar_cliente_disponible  
**Scope:** Sistema de gestión de ocupación  
**Level:** User goal  
**Primary actor:** ApiManager (mostrador / sistema externo)  
**Context of use:** El sistema necesita un cliente activo para iniciar una operación de ocupación.

### Preconditions
- El sistema está en ejecución.
- Existen clientes registrados en la base de datos.
- Existe al menos un cliente con `activo = 0`.

### Trigger
El ApiManager solicita un cliente disponible.

### Main success scenario
1. El actor envía una petición `GET /cliente/on`.
2. El sistema busca un cliente con estado `activo = 0`.
3. El sistema marca el cliente como activo (`activo = 1`).
4. El sistema devuelve el identificador y nombre del cliente activado.

### Success guarantee
- El cliente queda activo y preparado para ser asociado a una mesa.

### Extensions
- **A. No hay clientes disponibles**
  - A.1 El sistema devuelve un error `404` indicando que no existen clientes libres.

### Stakeholders and interests
- **Mostrador / ApiManager:** obtener rápidamente un cliente disponible.
- **Sistema:** mantener coherencia en el estado de los clientes.

---

## UC-02 — Asociar cliente a mesa

**Name:** Asociar_cliente_a_mesa  
**Scope:** Sistema de gestión de ocupación  
**Level:** User goal  
**Primary actor:** ApiManager  
**Context of use:** Un cliente activo debe ocupar una mesa concreta.

### Preconditions
- El cliente existe y está activo.
- La mesa existe.
- El sistema está operativo.

### Trigger
El ApiManager solicita la asociación cliente↔mesa.

### Main success scenario
1. El actor envía `POST /assoc` con `cliente_id` y `mesa_id`.
2. El sistema valida que el cliente y la mesa existen.
3. Si el cliente estaba asociado a otra mesa, el sistema elimina la asociación previa.
4. El sistema crea la nueva asociación cliente↔mesa.
5. El sistema confirma la operación.

### Success guarantee
- El cliente queda asociado únicamente a la mesa indicada.

### Extensions
- **A. Cliente o mesa no existen**
  - A.1 El sistema devuelve `400` con un mensaje de error.
- **B. Datos de entrada inválidos**
  - B.1 El sistema devuelve `400`.

### Stakeholders and interests
- **Mostrador / ApiManager:** reflejar correctamente la ocupación.
- **Sistema:** garantizar la unicidad cliente→mesa.

---

## UC-03 — Consultar ocupación

**Name:** Consultar_ocupacion  
**Scope:** Sistema de gestión de ocupación  
**Level:** User goal  
**Primary actor:** ApiManager  
**Context of use:** El mostrador necesita conocer el estado actual del sistema.

### Preconditions
- El sistema está en ejecución.

### Trigger
El ApiManager solicita la ocupación actual.

### Main success scenario
1. El actor envía una petición `GET /assocs`.
2. El sistema consulta las asociaciones vigentes.
3. El sistema devuelve la ocupación actual (mesas y clientes asociados).

### Success guarantee
- La información devuelta refleja fielmente el estado persistido.

### Extensions
- No aplican.

### Stakeholders and interests
- **Mostrador / ApiManager:** visión clara y actualizada de la ocupación.
- **Sistema:** coherencia entre estado y persistencia.

---

## UC-04 — Desasociar y liberar cliente

**Name:** Desasociar_y_liberar_cliente  
**Scope:** Sistema de gestión de ocupación  
**Level:** User goal  
**Primary actor:** ApiManager  
**Context of use:** Un cliente deja de ocupar una mesa y queda disponible para una nueva asignación.

### Preconditions
- El cliente existe.

### Trigger
El ApiManager solicita liberar un cliente.

### Main success scenario
1. El actor envía `POST /deassoc` con `cliente_id`.
2. El sistema elimina la asociación si existe.
3. El actor envía `GET /cliente/off/<id>`.
4. El sistema marca el cliente como inactivo (`activo = 0`).
5. El sistema confirma la operación.

### Success guarantee
- El cliente queda inactivo y sin ninguna asociación activa.

### Extensions
- **A. El cliente no estaba asociado**
  - A.1 El sistema continúa sin error.
- **B. El cliente no existe**
  - B.1 El sistema devuelve `400`.

### Stakeholders and interests
- **Mostrador / ApiManager:** liberar correctamente clientes y mesas.
- **Sistema:** mantener consistencia global del estado.

---

## Tabla de trazabilidad Casos de Uso

| Caso de uso | Endpoints implicados | PEGS | Evidencias |
|------------|---------------------|------|------------|
| UC-01 | `GET /cliente/on` | G.4, S.2.1, S.3, S.6 | Scripts curl / tests de cliente |
| UC-02 | `POST /assoc`, `GET /assocs` | G.4, S.2.3, S.3, S.6 | Tests de asociaciones |
| UC-03 | `GET /assocs` | G.4, S.2.3, S.3, S.6 | Tests de consulta |
| UC-04 | `POST /deassoc`, `GET /cliente/off/<id>` | G.4, S.2.1, S.2.3, S.3, S.6 | Tests de liberación |

---

## Relación con PEGS

- **GOALS (G):**  
  Los casos de uso materializan los escenarios de alto nivel descritos en G.5.

- **SYSTEM (S):**  
  Cada caso de uso corresponde a funcionalidades (S.2), interfaces (S.3) y criterios de aceptación (S.6).

Este conjunto de casos de uso constituye la referencia funcional principal del sistema.
