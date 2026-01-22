# **Project (v2.0, 21/01/2026) — Libro PEGS**

> Este documento organiza el trabajo del proyecto micro:bit para que lleguemos a demo con garantías. Está pensado para que cualquier compañero del grupo lo entienda rápido y sepa qué tocar.
**Este libro es 1/4 de PEGS (P,E,G,S).** Ver también: 
- `/doc/pegs/GOALS(G).md` 
- `/doc/pegs/ENVIROMENT(E).md`
- `/doc/pegs/SYSTEM(S).md`.

**Historial**  
- v1.0 — 11/11/2025 — Primera versión completa del Project.
- v2.0 — Versión final alineada con el repositorio entregado en la rama `main`.

---

## P.1 Organización y roles

El proyecto ha sido desarrollado por un equipo reducido, con responsabilidades distribuidas para garantizar trazabilidad, revisión y calidad del resultado final.

Roles principales:
- **Responsable de backend**: diseño e implementación de la API REST y controladores.
- **Responsable de base de datos**: diseño del modelo ER, modelo relacional, integridad y persistencia.
- **Responsable de documentación**: mantenimiento de PEGS, documentación BBDD y pruebas.
- **Responsable de pruebas**: definición y ejecución de pruebas de aceptación.
- **Coordinación del proyecto**: integración de ramas, revisión de MRs y coherencia global.

Un mismo miembro puede asumir varios roles, manteniendo siempre separación conceptual de responsabilidades.

---

## P.2 Elecciones técnicas impuestas

Las siguientes decisiones técnicas se consideran **impuestas** por el contexto académico y/o por el alcance del proyecto:

- Lenguaje de programación: **Python 3**.
- Framework backend: **Flask**.
- Persistencia: **SQLite**.
- Control de versiones: **Git** con repositorio en **GitLab**.
- Documentación estructurada mediante **PEGS (Standard Plan)**.
- Diseño conceptual de base de datos realizado con **Excalidraw**.

Estas elecciones condicionan el diseño y se aceptan como parte del entorno del proyecto.

---

## P.3 Planificación e hitos

El desarrollo se ha organizado en iteraciones incrementales, con hitos claros:

- **Hito 1**: Definición del alcance real del sistema y limpieza de funcionalidades no esenciales.
- **Hito 2**: Implementación estable del backend REST y la base de datos.
- **Hito 3**: Documentación de la base de datos (ER y modelo relacional).
- **Hito 4**: Definición y ejecución de pruebas de aceptación.
- **Hito 5**: Consolidación de la documentación PEGS (P/E/G/S) alineada con el producto final.

Cada hito queda respaldado por commits y ramas específicas en el repositorio.

---

## P.4 Entregables

Los entregables finales del proyecto son:

- Código fuente del backend (`src/backend/`).
- Scripts de microbits (`src/microbits/`).
- Base de datos SQLite con esquema definido.
- Documentación PEGS completa (`doc/pegs/`).
- Documentación de base de datos (ER y modelo relacional).
- Documentación y scripts de pruebas (`doc/test/`).
- Evidencias de ejecución y validación.

Todos los entregables se encuentran versionados en el repositorio GitLab del proyecto.

---

## P.5 Recursos

Recursos utilizados:
- Equipo de desarrollo (ordenadores personales).
- Entorno de ejecución local/laboratorio.
- Herramientas software: Python, Flask, SQLite, Git, GitLab, Excalidraw.

No se requiere infraestructura externa ni servicios de terceros para la ejecución del sistema.

---

## P.6 Riesgos y mitigación

Riesgos identificados durante el proyecto:

- **R1 – Crecimiento incontrolado del alcance**  
  *Mitigación*: definición explícita de limitaciones en GOALS (G.6).

- **R2 – Inconsistencia entre documentación y código**  
  *Mitigación*: alineación final de PEGS con la rama `main`.

- **R3 – Fallos en la persistencia o integridad de datos**  
  *Mitigación*: validaciones, restricciones en la base de datos y pruebas de aceptación.

- **R4 – Dificultad en la demostración del sistema**  
  *Mitigación*: uso de seeds, scripts de microbits y escenarios reproducibles.

- **R5 – Falta de evidencias evaluables**  
  *Mitigación*: commits, ramas, MRs y documentación de pruebas en el repositorio.

---

## P.7 Proceso de requisitos y reporte

El proceso seguido para la gestión de requisitos ha sido:

1. Identificación de necesidades y alcance inicial.
2. Traducción de necesidades a objetivos (GOALS).
3. Especificación del comportamiento del sistema (SYSTEM).
4. Definición del entorno y restricciones (ENVIRONMENT).
5. Implementación incremental con control de versiones.
6. Validación mediante pruebas y revisión de documentación.
7. Consolidación final de PEGS y entregables.

El reporte final del proyecto se apoya en:
- La documentación PEGS completa.
- La trazabilidad del repositorio GitLab.
- Las evidencias de ejecución y pruebas.

---
**Changelog:** v2.0 (21/01/2025) - Versión final alineada con el repositorio entregado en la rama `main`.

