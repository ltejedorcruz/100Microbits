# Modelo Entidad–Relación (ER)

## 1. Introducción


El modelo representa el **alcance real del proyecto**, limitado deliberadamente a la gestión de **clientes**, **mesas** y su **asociación**, excluyendo funcionalidades como pedidos, notificaciones o histórico avanzado.


## 2. Entidades

### 2.1 Entidad CLIENTE

La entidad **CLIENTE** representa a los microbits asociados a clientes.

**Atributos:**
- **id** (clave primaria): identificador único del cliente.
- nombre: identificador lógico del cliente (por ejemplo, `CA`, `CB`).
- activo: indica si el cliente está activo en el sistema (`1`) o no (`0`).

La clave primaria **id** se representa subrayada en el diagrama ER.


### 2.2 Entidad MESA

La entidad **MESA** representa los microbits asociados a las mesas del sistema.

**Atributos:**
- **id** (clave primaria): identificador único de la mesa.
- nombre: identificador lógico de la mesa (por ejemplo, `A`, `B`).

Al igual que en la entidad CLIENTE, el atributo **id** actúa como clave primaria.


## 3. Relación ASIGNA

La relación **ASIGNA** modela la asignación de un cliente a una mesa.

### 3.1 Cardinalidad

- Un **CLIENTE** puede estar asociado, como máximo, a **una sola MESA**.
- Una **MESA** puede tener asociados **varios CLIENTES**.

Esta restricción se representa en el diagrama mediante una **flecha desde la entidad CLIENTE hacia la relación ASIGNA**, indicando una **restricción de clave** en el lado del cliente.


### 3.2 Participación

La participación de ambas entidades en la relación **ASIGNA** es **parcial**:

- Un cliente puede existir sin estar asociado a ninguna mesa.
- Una mesa puede existir sin tener clientes asociados.

Por este motivo, las conexiones entre entidades y la relación se representan mediante **líneas simples**, y no mediante líneas gruesas de participación total.


## 4. Correspondencia ER: Modelo Relacional


- Cada **entidad** se transforma en una **tabla**:
  - CLIENTE → `cliente`
  - MESA → `mesa`

- La relación **ASIGNA**, al presentar una restricción de clave, se implementa como una **tabla propia**:
  - `asociacion(cliente_id, mesa_id)`

En esta tabla:
- `cliente_id` es **clave primaria**, garantizando que un cliente no pueda estar asociado a más de una mesa.
- `mesa_id` es clave foránea que referencia a la tabla `mesa`.

Esta decisión mantiene una correspondencia directa y clara entre el diseño conceptual y la implementación real en la base de datos SQLite.


## 5. Diagrama ER


![Diagrama Entidad–Relación](ER_microbits.png)
