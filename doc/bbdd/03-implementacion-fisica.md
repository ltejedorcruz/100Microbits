# Implementación Física de la Base de Datos

## 1. Introducción

Este documento describe la **implementación física de la base de datos** del sistema, a partir del modelo relacional definido en el documento **02-modelo-relacional.md**.

El objetivo de esta fase es:
- Definir el esquema físico de la base de datos.
- Concretar el motor de persistencia utilizado.
- Justificar las decisiones técnicas adoptadas.
- Mostrar la correspondencia directa entre el modelo relacional y el código implementado.

---

## 2. Motor de base de datos

La base de datos se implementa utilizando **SQLite**, por las siguientes razones:

- Simplicidad de configuración y despliegue.
- Adecuación al entorno de laboratorio y demostración.
- Persistencia local sin dependencias externas.
- Soporte nativo de claves primarias, claves foráneas y restricciones.

SQLite cumple los requisitos funcionales y no funcionales definidos en el libro **ENVIRONMENT (E)** del PEGS.

---

## 3. Estructura física de la base de datos

La base de datos se materializa en un fichero SQLite persistente, cuyo esquema se crea automáticamente al arrancar el sistema.

Las tablas implementadas son:
- `cliente`
- `mesa`
- `asociacion`

---

## 4. Definición de tablas (SQL)

### 4.1 Tabla CLIENTE

```sql
CREATE TABLE IF NOT EXISTS cliente(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    activo INTEGER NOT NULL DEFAULT 0
);
````

**Justificación:**

* `id`: clave primaria autoincremental.
* `nombre`: identificador lógico único.
* `activo`: estado del cliente (0/1), obligatorio y con valor por defecto.

---

### 4.2 Tabla MESA

```sql
CREATE TABLE IF NOT EXISTS mesa(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
);
```

**Justificación:**

* `id`: clave primaria autoincremental.
* `nombre`: identificador lógico único de la mesa.

---

### 4.3 Tabla ASOCIACION

```sql
CREATE TABLE IF NOT EXISTS asociacion(
    cliente_id INTEGER NOT NULL PRIMARY KEY,
    mesa_id INTEGER NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES cliente(id)
        ON DELETE CASCADE ON UPDATE NO ACTION,
    FOREIGN KEY (mesa_id) REFERENCES mesa(id)
        ON DELETE CASCADE ON UPDATE NO ACTION
);
```

**Justificación:**

* `cliente_id`: clave primaria y foránea, garantiza unicidad cliente→mesa.
* `mesa_id`: clave foránea que referencia a la mesa ocupada.
* `ON DELETE CASCADE`: elimina asociaciones inválidas si se borra un cliente o una mesa.

---

## 5. Restricciones y reglas de integridad

La implementación física garantiza:

### 5.1 Integridad de entidad

* Todas las tablas tienen clave primaria.
* No se permiten valores nulos en claves primarias.

### 5.2 Integridad referencial

* No pueden existir asociaciones con clientes o mesas inexistentes.
* La eliminación de un cliente o mesa elimina automáticamente sus asociaciones.

### 5.3 Restricciones semánticas

* Un cliente solo puede estar asociado a una mesa simultáneamente.
* Una mesa puede tener varios clientes asociados.
* El estado de ocupación se deriva exclusivamente de la tabla `asociacion`.

---

## 6. Inicialización y validación

La base de datos se inicializa mediante código Python, que:

* Activa explícitamente las claves foráneas (`PRAGMA foreign_keys = ON`).
* Crea las tablas si no existen.
* Verifica la integridad del esquema.
* Recrea la base de datos si se detecta corrupción o inconsistencia.

Este comportamiento está implementado en el módulo `db.py` del backend.

---

## 7. Relación con el backend

El acceso a la base de datos se realiza exclusivamente a través del backend REST:

* Las operaciones CRUD se ejecutan mediante funciones del módulo de persistencia.
* Los endpoints del backend reflejan directamente las operaciones sobre las tablas.
* No existe acceso directo a la base de datos desde sistemas externos.

Esta separación garantiza encapsulación y coherencia.

---

## 8. Relación con otros artefactos

* Implementa físicamente el **modelo relacional** definido en `02-modelo-relacional.md`.
* Deriva del **modelo conceptual ER** descrito en `01-diseno-conceptual.md`.
* Da soporte directo a:

  * Los **casos de uso** del sistema.
  * Las funcionalidades descritas en **SYSTEM (S)**.
  * Las restricciones del entorno definidas en **ENVIRONMENT (E)**.

La implementación física cierra el ciclo completo de diseño de la base de datos, desde el dominio conceptual hasta el código ejecutable.

