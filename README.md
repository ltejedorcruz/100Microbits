# Proyecto ISI — Sistema de localización y asociación con micro:bit

Esquema del repositorio (se omiten por volumen los internos de `.git/` y `venv/`):
```
.
├── .DS_Store
├── .coverage
├── .gitignore
├── .qodo/
│   ├── agents/
│   └── workflows/
├── .vscode/
├── README.md
├── doc/
│   ├── .gitkeep
│   ├── bbdd/
│   │   ├── 01-diseno-conceptual.md
│   │   ├── 02-modelo-relacional.md
│   │   ├── 03-implementacion-fisica.md
│   │   └── ER_microbits.png
│   ├── micro:bit/
│   │   ├── 00-entorno-python.md
│   │   ├── 01-operaciones.md
│   │   ├── 02-flash-microbits.md
│   │   ├── 03-mostrador-pc.md
│   │   ├── 04-gateway.md
│   │   ├── 05-mesas-mesh.md
│   │   └── 06-clientes.md
│   ├── pegs/
│   │   ├── ENVIRONMENT(E).md
│   │   ├── GOALS(G).md
│   │   ├── PROJECT(P).md
│   │   ├── SYSTEM(S).md
│   │   └── .gitkeep
│   ├── requisitos/
│   │   ├── casos-de-uso.md
│   │   ├── historias-de-usuario.md
│   │   ├── uso-LLMs.md
│   │   └── .gitkeep
│   └── test/
│       ├── 01-Fase-inicial.md
│       ├── 02-Desarrollo-del-Backend-Flask.md
│       ├── 03-Testing-Componentes-microbit.md
│       └── 04-Aceptacion.md
├── pytest.ini
├── src/
│   ├── .DS_Store
│   ├── .gitkeep
│   ├── backend/
│   │   ├── asociaciones_controller.py
│   │   ├── clientes_controller.py
│   │   ├── db.py
│   │   ├── main.py
│   │   └── mesas_controller.py
│   ├── microbits/
│   │   ├── cliente.py
│   │   ├── gateway.py
│   │   ├── mesa_A.py
│   │   ├── mesa_B.py
│   │   ├── mesa_C.py
│   │   ├── mesa_D.py
│   │   ├── mesa_E.py
│   │   ├── mesa_F.py
│   │   ├── mesa_G.py
│   │   ├── microbit_api_manager.py
│   │   ├── mostrador.py
│   │   └── radio.py
│   ├── resources/
│   │   └── db/
│   │       └── restaurante.db
│   └── venv/
│       ├── bin/
│       ├── include/
│       ├── lib/
│       ├── pyvenv.cfg
│       └── .gitignore
├── test/
│   ├── .gitkeep
│   ├── conftest.py
│   ├── test_asociaciones_controller.py
│   ├── test_client_controller.py
│   ├── test_cliente.py
│   ├── test_db.py
│   ├── test_gateway.py
│   ├── test_main.py
│   ├── test_mesas.py
│   ├── test_mesas_controller.py
│   ├── test_microbit_api_manger.py
│   └── test_mostrador.py
├── tla+_pluscal/
│   ├── servicio_a_mesa.cfg
│   └── servicio_a_mesa.tla
└── venv/
    ├── bin/
    ├── lib/
    ├── lib64/
    └── pyvenv.cfg
```

Este repositorio contiene el código, la documentación y las pruebas de un sistema basado en micro:bits que permite activar clientes, asociarlos a mesas mediante red mesh y registrar el estado en una base de datos a través de una API REST.

## Contenido del repositorio (visión general)

- **`doc/`**: documentación funcional, técnica y de pruebas.
- **`src/`**: código fuente del backend y de los micro:bits.
- **`test/`**: tests unitarios y de integración.
- **`tla+_pluscal/`**: material de modelado formal.
- **`venv/`**: entorno virtual local (contiene los paquetes necesarios pero, no es necesario, se puede recrear en otro entorno).
- **`pytest.ini`**: configuración de pytest.
- **`.coverage`**: fichero de cobertura (si se ejecutó pytest con cobertura).

## Estructura detallada

### `doc/`
Documentación del proyecto por áreas.
```
doc/
├── bbdd/
├── micro:bit/
├── pegs/
├── requisitos/
└── test/
```

- **`doc/requisitos/`**
  - `casos-de-uso.md`: casos de uso y criterios.
  - `historias-de-usuario.md`: historias de usuario con criterios de aceptación.
  - `uso-LLMs.md`: cómo se usaron LLMs para aprender y acelerar el desarrollo.

- **`doc/test/`**
  - `01-Fase-inicial.md`: enfoque TDD y pruebas de caja negra.
  - `02-Desarrollo-del-Backend-Flask.md`: estrategia y ejemplos de tests del backend.
  - `03-Testing-Componentes-microbit.md`: estrategia de pruebas para micro:bits (stubs/mocks).
  - `04-Aceptacion.md`: pruebas de aceptación con evidencias de ejecución.

- **`doc/micro:bit/`**
  - `00-entorno-python.md`: preparación de entorno.
  - `01-operaciones.md`: operaciones base.
  - `02-flash-microbits.md`: flasheo de micro:bits.
  - `03-mostrador-pc.md`: componente mostrador en PC.
  - `04-gateway.md`: gateway radio↔UART.
  - `05-mesas-mesh.md`: funcionamiento de mesas en red mesh.
  - `06-clientes.md`: funcionamiento de clientes.

- **`doc/bbdd/`**
  - `01-diseno-conceptual.md`: diseño conceptual.
  - `02-modelo-relacional.md`: modelo relacional.
  - `03-implementacion-fisica.md`: implementación en SQLite.
  - `ER_microbits.png`: diagrama entidad–relación (notación Chen).

- **`doc/pegs/`**
  - `PROJECT(P).md`, `SYSTEM(S).md`, `ENVIRONMENT(E).md`, `GOALS(G).md`: documentación PEGS.

### `src/`
Código fuente del sistema.
```
src/
├── backend/
├── microbits/
└── resources/
```

- **`src/backend/`** (API + BD en Flask)
  - `main.py`: servidor Flask con endpoints `/clientes`, `/mesas`, `/assocs`, `/assoc`, `/deassoc`, `/cliente/on`, `/cliente/off`.
  - `db.py`: gestión y validación de la base de datos SQLite.
  - `clientes_controller.py`: operaciones sobre clientes.
  - `mesas_controller.py`: operaciones sobre mesas.
  - `asociaciones_controller.py`: operaciones sobre asociaciones cliente↔mesa.

- **`src/microbits/`** (firmware y lógica de red mesh del hardware flasheado en micro:bits)
  - `mostrador.py`: lógica del mostrador en PC (serial + API).
  - `microbit_api_manager.py`: cliente de la API para el mostrador.
  - `gateway.py`: puente radio↔UART para el mostrador.
  - `mesa_A.py` … `mesa_G.py`: lógica de mesas en red mesh.
  - `cliente.py`: lógica del micro:bit cliente.
  - `radio.py`: stub para pruebas en PC.

- **`src/resources/db/`**
  - `restaurante.db`: base de datos SQLite de trabajo.

### `test/`
Tests automáticos (pytest).
```
test/
├── conftest.py
├── test_main.py
├── test_mostrador.py
└── ...
```

- `test_main.py`: endpoints Flask.
- `test_db.py`: base de datos y utilidades.
- `test_client_controller.py`, `test_mesas_controller.py`, `test_asociaciones_controller.py`.
- `test_mostrador.py`, `test_microbit_api_manger.py`, `test_gateway.py`, `test_cliente.py`, `test_mesas.py`.
- `conftest.py`: fixtures y mocks globales.

## Cómo llegar a cada parte

- **API (backend)**: `src/backend/main.py`
- **Lógica del mostrador (PC)**: `src/microbits/mostrador.py`
- **Gateway**: `src/microbits/gateway.py`
- **Mesas (mesh)**: `src/microbits/mesa_*.py`
- **Cliente**: `src/microbits/cliente.py`
- **Base de datos**: `src/resources/db/restaurante.db`
- **Pruebas**: `test/` y documentación en `doc/test/`
- **Requisitos y casos de uso**: `doc/requisitos/`
