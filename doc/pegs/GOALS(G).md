# **GOALS book (G) - (v2.0, 21/01/2026)**

**Historial**
- v1.0 - 11/11/2025 - Primera versión de GOALS.
- v2.0 - 21/01/2025 - Alineación con el repositorio final (`main`): backend REST + BBDD + scripts micro:bit + pruebas + especificación TLA+ y documentación asociada.

---

## **G.1 Contexto y Objetivo General**

El proyecto aborda una necesidad operativa típica en restauración: disponer de una forma **rápida, uniforme y verificable** de conocer y actualizar la **ocupación** del local, entendida como la asignación vigente **cliente ↔ mesa**, y de soportar esa operativa con dispositivos (micro:bit) y un backend consultable.

El objetivo general del sistema es:
- Ofrecer una **fuente única de verdad** sobre qué cliente está asociado a qué mesa.
- Permitir que un **mostrador / sistema externo** pueda consultar y actualizar esa ocupación mediante una API.
- Facilitar una **demostración reproducible** con componentes micro:bit (scripts) y una base de datos persistente.

Este libro describe el “por qué” del sistema (necesidades y beneficios), dejando el “cómo” para el libro SYSTEM (S).

---

## **G.2 Situación Actual**

En el proceso manual habitual:
- La asignación cliente–mesa se gestiona verbalmente o de memoria, lo que introduce errores.
- Si un cliente cambia de mesa, la información se desactualiza rápidamente.
- No existe un registro centralizado accesible desde el mostrador o por un sistema auxiliar.
- Las pruebas y la demostración del comportamiento dependen demasiado de “lo que recuerde el equipo” en cada ejecución.

El resultado es pérdida de tiempo, errores operativos y dificultad para auditar qué ocurrió durante la ejecución o una demo.

---

## **G.3 Beneficios Esperados**

Los beneficios esperados del sistema (en su alcance final) son:

- **Reducción de errores** en la asignación cliente↔mesa: una operación pasa a estar registrada y consultable.
- **Mejora en eficiencia operativa**: consultar ocupación y reasignar clientes se convierte en una acción estándar (API), no en una coordinación verbal.
- **Trazabilidad y reproducibilidad**: el estado se mantiene en una BBDD persistente y el sistema puede validarse con pruebas automáticas.
- **Capacidad de demostración**: los scripts de micro:bit permiten representar la interacción cliente/mesa/mostrador y verificar el flujo sin depender de improvisación.
- **Calidad técnica verificable**: la existencia de tests y una especificación formal (TLA+) refuerzan que el comportamiento esperado está controlado.

---

## **G.4 Descripción General de Funcionalidades**

A nivel de visión (sin entrar en detalles de implementación), el sistema cubre:

- **Gestión de clientes**:
  - Existencia de clientes con identificador lógico y estado activo/inactivo.
  - Activación de un cliente disponible y desactivación (liberación).

- **Gestión de mesas**:
  - Existencia de mesas con identificador lógico.
  - Consulta de mesas existentes.

- **Gestión de ocupación mediante asociaciones**:
  - Asociar un cliente a una mesa.
  - Reasociar un cliente a otra mesa manteniendo coherencia.
  - Desasociar un cliente.
  - Consultar ocupación agregada (mesa → lista de clientes).

- **Soporte de validación**:
  - Documentación de la base de datos (modelo ER y modelo relacional).
  - Conjunto de pruebas (unitarias/integración) para validar el comportamiento.
  - Especificación formal del comportamiento del servicio (TLA+/PlusCal) como soporte de consistencia conceptual.

---

## **G.5 Escenarios de Uso de Alto Nivel**

> Escenarios “en términos de usuario/operación”, sin casos de error (los detalles van en SYSTEM).

- **Escenario 1: Arranque y disponibilidad de datos base**
  1) Se arranca el sistema.
  2) El mostrador consulta clientes y mesas disponibles.
  3) El sistema devuelve datos base listos para operar/demostrar.

- **Escenario 2: Activar un cliente y asociarlo a una mesa**
  1) El mostrador solicita un cliente disponible.
  2) Se selecciona una mesa.
  3) Se registra la asociación cliente↔mesa.
  4) La ocupación queda visible en la consulta.

- **Escenario 3: Reasignación (cambio de mesa)**
  1) Un cliente ya asociado cambia de mesa.
  2) El mostrador actualiza la asociación.
  3) El sistema refleja al cliente solo en la mesa nueva.

- **Escenario 4: Liberación**
  1) Se desasocia un cliente.
  2) Se desactiva el cliente.
  3) El cliente queda disponible para un nuevo ciclo.

---

## **G.6 Limitaciones y Exclusiones**

Para mantener el sistema **delimitado y evaluable**, se excluyen explícitamente (aunque aparezcan como ideas en versiones previas del proyecto):

- Gestión completa de pedidos/comandas (creación, estados, cocina, pagos).
- Notificaciones avanzadas al cliente (más allá de lo demostrable por scripts).
- Algoritmos de localización complejos (p.ej., DTW/RSSI) como requisito obligatorio del backend.
- Red mesh “real” como requisito de backend (el proyecto entrega soporte de demostración y simulación mediante scripts, no una infraestructura completa de despliegue).
- Interfaz gráfica completa: el canal principal es la API y los scripts de demostración.

Estas exclusiones protegen el foco del proyecto y evitan crecimiento de alcance sin valor directo para la entrega final.

---

## **G.7 Partes Interesadas y Fuentes de Requisitos**

**Partes interesadas (stakeholders)**
- **Personal de mostrador / administración**: necesita consultar ocupación y actualizar asociaciones de forma rápida.
- **Personal de sala**: necesita que la ocupación sea coherente para reducir errores operativos.
- **Equipo de desarrollo**: necesita una especificación consistente, documentación, y evidencias de pruebas.
- **Evaluadores/docentes**: necesitan trazabilidad, coherencia documental y verificaciones reproducibles.
- **Usuarios finales (clientes del restaurante)**: beneficiarios indirectos (menos errores, mejor coordinación).

**Fuentes de requisitos**
- Documento PEGS (Standard Plan) como estructura de requisitos.
- Historias de usuario en `doc/requisitos/`.
- Documentación de base de datos en `doc/bbdd/` (ER + relacional).
- Pruebas automatizadas en `test/` y evidencias en `doc/test/`.
- Especificación formal en `tla+_pluscal/` como apoyo a la consistencia de comportamiento.
- Código final y su contrato de uso a través del backend REST.

