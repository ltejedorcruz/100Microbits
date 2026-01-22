# Modelo de Datos Relacional

## 1. Introducción

Este documento describe el **modelo de datos relacional** del sistema, obtenido a partir del diseño conceptual presentado en el documento **01-diseno-conceptual.md**.

El objetivo del modelo relacional es:
- Transformar las entidades y relaciones del modelo ER en **tablas relacionales**.
- Definir **claves primarias**, **claves foráneas** y **restricciones de integridad**.
- Servir como base para la implementación física de la base de datos en SQLite.

Este nivel de diseño es independiente del motor concreto, pero adopta la estructura tabular propia del modelo relacional.

---

## 2. Transformación del modelo ER al modelo relacional

La transformación se ha realizado siguiendo las reglas estándar del modelo relacional:

- Cada **entidad** del modelo ER se transforma en una **tabla**.
- Cada **atributo** del modelo ER se transforma en una **columna**.
- Las **claves primarias** del modelo ER se mantienen como claves primarias de las tablas.
- La relación **ASIGNA**, al presentar una restricción de clave, se transforma en una **tabla independiente**.

---

## 3. Tablas del modelo relacional

### 3.1 Tabla CLIENTE

Representa a los clientes del sistema.

**Atributos:**
- **id** — clave primaria.
- nombre — identificador lógico del cliente.
- activo — indica si el cliente está activo o no.

**Restricciones:**
- `id` es clave primaria.
- `nombre` es único.
- `activo` no puede ser nulo.

---

### 3.2 Tabla MESA

Representa las mesas del establecimiento.

**Atributos:**
- **id** — clave primaria.
- nombre — identificador lógico de la mesa.

**Restricciones:**
- `id` es clave primaria.
- `nombre` es único.

---

### 3.3 Tabla ASOCIACION

Representa la ocupación de mesas por clientes.

**Atributos:**
- **cliente_id** — clave primaria y clave foránea que referencia a CLIENTE(id).
- mesa_id — clave foránea que referencia a MESA(id).

**Restricciones:**
- `cliente_id` es clave primaria, garantizando que un cliente solo pueda estar asociado a una mesa.
- `mesa_id` debe existir en la tabla MESA.
- No pueden existir asociaciones con clientes o mesas inexistentes.

---

## 4. Esquema relacional resumido

El esquema relacional completo se resume de la siguiente forma:

```

CLIENTE(
id PK,
nombre UNIQUE,
activo
)

MESA(
id PK,
nombre UNIQUE
)

ASOCIACION(
cliente_id PK FK → CLIENTE(id),
mesa_id FK → MESA(id)
)

```

---

## 5. Restricciones de integridad

### 5.1 Integridad de entidad
- Todas las tablas poseen una clave primaria.
- Ningún valor de clave primaria puede ser nulo.

### 5.2 Integridad referencial
- `ASOCIACION.cliente_id` debe existir en `CLIENTE.id`.
- `ASOCIACION.mesa_id` debe existir en `MESA.id`.

### 5.3 Restricciones semánticas
- Un cliente no puede estar asociado simultáneamente a más de una mesa.
- Una mesa puede tener cero, uno o varios clientes asociados.
- El estado de ocupación se deriva exclusivamente del contenido de la tabla ASOCIACION.

---

## 6. Relación con la implementación física

El modelo relacional descrito en este documento se implementa físicamente en SQLite, tal como se detalla en el documento **03-implementacion-fisica.md**.

Las decisiones tomadas a nivel relacional se reflejan directamente en el código de inicialización de la base de datos (`db.py`).

---

## 7. Relación con otros artefactos

- Deriva directamente del **modelo ER** descrito en `01-diseno-conceptual.md`.
- Está alineado con:
  - Los **casos de uso** documentados en `doc/requisitos/casos-de-uso.md`.
  - El libro **SYSTEM (S)** del PEGS.
  - Las reglas de integridad definidas en **ENVIRONMENT (E)**.

Este modelo relacional garantiza una correspondencia clara y verificable entre el dominio conceptual y la implementación final del sistema.
