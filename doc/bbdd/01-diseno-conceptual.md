# Diseño Conceptual de la Base de Datos
(Modelo Entidad–Relación)

## 1. Introducción

Este documento describe el **diseño conceptual de la base de datos** del sistema, utilizando el **modelo Entidad–Relación (ER)** como técnica de modelado.

El objetivo del diseño conceptual es **representar el dominio del problema** de forma abstracta, independiente de cualquier tecnología de implementación, y servir como base para:
- El diseño lógico (modelo relacional).
- La implementación física en SQLite.
- La correcta alineación con los requisitos definidos en PEGS y los casos de uso.

El diseño presentado refleja **exclusivamente el alcance final del proyecto**, evitando incluir elementos no implementados.

---

## 2. Dominio del problema

El sistema gestiona la **ocupación de un establecimiento**, entendida como la asignación vigente entre **clientes** y **mesas**.

Desde el punto de vista del dominio:
- Un **cliente** puede ocupar una mesa en un momento dado.
- Una **mesa** puede estar ocupada por uno o varios clientes.
- La ocupación puede cambiar dinámicamente (asociaciones, reasociaciones y liberaciones).

El sistema debe mantener esta información de forma consistente y consultable.

---

## 3. Entidades

### 3.1 Entidad CLIENTE

La entidad **CLIENTE** representa a los clientes del sistema (o dispositivos lógicos que los representan).

**Atributos:**
- **id**: identificador único del cliente (clave primaria).
- nombre: identificador lógico del cliente.
- activo: indica si el cliente se encuentra activo o disponible en el sistema.

Cada cliente es identificable de forma única y puede existir independientemente de su ocupación.

---

### 3.2 Entidad MESA

La entidad **MESA** representa las mesas del establecimiento.

**Atributos:**
- **id**: identificador único de la mesa (clave primaria).
- nombre: identificador lógico de la mesa.

Las mesas existen independientemente de que estén ocupadas o no.

---

## 4. Relación ASIGNA

La relación **ASIGNA** representa la ocupación de mesas por clientes.

### 4.1 Descripción

La relación **ASIGNA** vincula:
- Un **CLIENTE**
- Con una **MESA**

Indicando que el cliente ocupa dicha mesa en un momento dado.

---

### 4.2 Cardinalidad

- Un **CLIENTE** puede estar asociado, como máximo, a **una única MESA**.
- Una **MESA** puede tener asociados **varios CLIENTES**.

Esta restricción se representa en el diagrama ER mediante una **flecha desde la entidad CLIENTE hacia la relación**, indicando una restricción de clave.

---

### 4.3 Participación

La participación de ambas entidades en la relación **ASIGNA** es **parcial**:

- Un cliente puede existir sin estar asociado a ninguna mesa.
- Una mesa puede existir sin tener clientes asociados.

Por este motivo, la relación se representa con **líneas simples**, sin participación total.

---

## 5. Restricciones del modelo conceptual

El modelo ER incorpora las siguientes restricciones semánticas:

- Un cliente no puede estar asociado simultáneamente a más de una mesa.
- Una mesa puede tener cero, uno o varios clientes asociados.
- No pueden existir asociaciones sin un cliente y una mesa válidos.
- El estado de ocupación se deriva exclusivamente de la relación ASIGNA.

Estas restricciones garantizan la coherencia del dominio representado.

---

## 6. Diagrama Entidad–Relación

La Figura siguiente muestra el **diagrama Entidad–Relación del sistema**, elaborado con la herramienta Excalidraw y siguiendo la notación utilizada en la asignatura:

- Rectángulos: entidades.
- Óvalos: atributos.
- Rombo: relación.
- Claves primarias subrayadas.
- Flecha para representar la restricción de clave.
- Líneas simples para participación parcial.

![Diagrama ER del sistema](ER_microbits.png)

---

## 7. Relación con otros artefactos

- Este diseño conceptual sirve de base para el **modelo relacional**, descrito en el documento `02-modelo-relacional.md`.
- El modelo ER está alineado con:
  - Los **casos de uso** documentados en `doc/requisitos/casos-de-uso.md`.
  - Los **objetivos** definidos en el libro GOALS (G).
  - El comportamiento del sistema descrito en el libro SYSTEM (S).

El diseño conceptual garantiza que la estructura de la base de datos refleja fielmente el dominio funcional del sistema.
