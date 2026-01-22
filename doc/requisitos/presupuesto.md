
# Presupuesto del Proyecto

* **Proyecto:** Sistema Microbits – API y gestión de ocupación
* **Asignatura:** Ingeniería de Sistemas de Información
* **Curso:** 2025–2026

---

## 1. Introducción

Este documento detalla el **presupuesto estimado del proyecto**, considerando **únicamente los recursos físicos y técnicos realmente utilizados** durante su desarrollo y demostración.

---

## 2. Alcance del presupuesto

El presupuesto incluye:

* Dispositivos **micro:bit v2** utilizados como clientes y mesas.
* Sistemas de alimentación asociados (pilas).
* Software empleado (todo **open source o gratuito**).
* Infraestructura mínima de desarrollo.

Quedan **explícitamente excluidos**:

* Infraestructura preexistente (ordenadores personales).
* Costes de red o servidores externos.
* Servicios cloud o licencias comerciales.

---

## 3. Material hardware

### 3.1 Dispositivos micro:bit

El sistema utiliza **13 micro:bit versión 2**, que representan:

* Clientes
* Mesas
* Dispositivos de prueba y demostración

| Elemento     | Cantidad | Precio unitario (€) | Subtotal (€) |
| ------------ | -------- | ------------------- | ------------ |
| micro:bit v2 | 13       | 22,00               | 286,00       |

(Precio orientativo basado en distribuidores educativos y kits universitarios)

---

### 3.2 Sistemas de alimentación

Cada micro:bit puede alimentarse de dos formas, ambas contempladas en el proyecto.

#### Opción A: Pilas tipo botón (3V)

| Elemento               | Cantidad | Precio unitario (€) | Subtotal (€) |
| ---------------------- | -------- | ------------------- | ------------ |
| Pila botón CR2032 (3V) | 13       | 1,00                | 13,00        |

#### Opción B: Pilas AAA (1,5V)

| Elemento       | Cantidad | Precio unitario (€) | Subtotal (€) |
| -------------- | -------- | ------------------- | ------------ |
| Pack pilas AAA | 13       | 1,50                | 19,50        |

Se consideran ambas opciones porque el proyecto **soporta alimentación alternativa**, aunque no simultánea.

---

## 4. Software y herramientas

Todo el software utilizado en el proyecto es **gratuito o de código abierto**, por lo que **no supone coste económico directo**.

| Software / Herramienta | Coste |
| ---------------------- | ----- |
| Python 3               | 0 €   |
| Flask                  | 0 €   |
| SQLite3                | 0 €   |
| MicroPython            | 0 €   |
| GitLab (educativo)     | 0 €   |
| Excalidraw / Graphviz  | 0 €   |

---
## 5. Costes de personal

### Perfiles del equipo

En un proyecto real, los tres miembros asumen **roles mixtos**, pero a efectos de presupuesto se desglosan para reflejar correctamente el trabajo.

| Perfil                          | Coste hora (€) | Justificación                     |
| ------------------------------- | -------------- | --------------------------------- |
| Ingeniero de software           | 35 €           | Backend, API, micro:bits          |
| Ingeniero de sistemas           | 35 €           | BBDD, ER, PEGS, arquitectura      |
| Ingeniero de QA / documentación | 30 €           | Pruebas, casos de uso, validación |


---

### Distribución de horas (2 meses)

| Actividad                              | Horas     |
| -------------------------------------- | --------- |
| Análisis de requisitos y alcance       | 90 h      |
| Diseño de arquitectura y PEGS          | 120 h     |
| Diseño BBDD (ER + relacional + físico) | 120 h     |
| Desarrollo backend API                 | 240 h     |
| Scripts micro:bit                      | 180 h     |
| Pruebas funcionales y de aceptación    | 90 h      |
| Documentación técnica completa         | 150 h     |
| Integración, depuración y revisiones   | 80 h      |
| **TOTAL**                              | **1070 h**|

---

### Coste total de personal

| Perfil                 | Horas imputadas | Coste hora (€) | Subtotal (€) |
| ---------------------- | --------------- | -------------- | ------------ |
| Ingeniería de software | 360 h           | 35 €           | 12.600 €     |
| Ingeniería de sistemas | 390 h           | 35 €           | 13.650 €     |
| QA / documentación     | 320 h           | 30 €           | 9.600 €      |
| **TOTAL PERSONAL**     | **1070 h**      |                | **35.850 €** |

## Costes indirectos

| Concepto                | Coste (€) |
| ----------------------- | --------- |
| Equipos de desarrollo   | 200       |
| Electricidad y recursos | 100       |
| **TOTAL INDIRECTOS**    | **300 €** |
---
## 6. Resumen económico

### 6.1 Coste total estimado

| Concepto                   | Coste (€)    |
| -------------------------- | ------------ |
| micro:bit v2 (13 unidades) | 286,00       |
| Pilas botón CR2032         | 13,00        |
| Pilas AAA                  | 19,50        |
| Costes indirectos          | 300          |
| Personal                   | 35.850       |
| **TOTAL**                  | **36442,5 €** |

---

## 7. Relación con PEGS

* **P.4 (Tareas y entregables):** incluye hardware final utilizado.
* **P.5 (Elementos tecnológicos):** micro:bit, baterías, software.
* **P.6 (Riesgos):** bajo impacto económico ante fallos o sustituciones.
* **E.3 (Restricciones):** uso de material disponible en entorno académico.
