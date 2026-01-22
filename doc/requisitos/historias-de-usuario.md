#### [HU-01] Consultar estado de ocupación de las mesas

* **Como un** camarero de sala (o aplicación de mostrador / ApiManager)  
* **Para que** pueda saber rápidamente qué mesas están ocupadas y por qué clientes, sin tener que recorrer el salón  
* **Quiero** que el sistema permita consultar la ocupación actual (mesa → lista de clientes asociados) mediante la API

**Criterios de aceptación:**

1. **Dado** que el backend está en ejecución, **cuando** se invoca `GET /assocs`, **entonces** el sistema devuelve `200` y una estructura JSON con las asociaciones actuales en formato agregable por mesa.
2. **Dado** que un cliente ha sido asociado previamente a una mesa, **cuando** se invoca `GET /assocs`, **entonces** el cliente aparece asociado a esa mesa en la respuesta.
3. **Dado** que no existen asociaciones activas, **cuando** se invoca `GET /assocs`, **entonces** el sistema devuelve `200` y una respuesta coherente (sin asociaciones), sin errores.

---

#### [HU-02] Activar un cliente disponible

* **Como un** responsable de mostrador (o ApiManager)  
* **Para que** pueda iniciar una nueva asignación sin elegir manualmente qué cliente está libre  
* **Quiero** que el sistema me devuelva un cliente disponible y lo marque como activo automáticamente

**Criterios de aceptación:**

1. **Dado** que existe al menos un cliente con `activo = 0`, **cuando** se invoca `GET /cliente/on`, **entonces** el sistema devuelve `200` y un JSON con `{ "id": <int>, "name": <str> }`.
2. **Dado** que se ha activado un cliente mediante `GET /cliente/on`, **cuando** se consulta `GET /clientes`, **entonces** ese cliente aparece con `activo = 1`.
3. **Dado** que no hay clientes disponibles (`activo = 0`), **cuando** se invoca `GET /cliente/on`, **entonces** el sistema devuelve `404` con un JSON de error.

---

#### [HU-03] Asociar un cliente a una mesa (ocupación)

* **Como un** responsable de mostrador (o ApiManager)  
* **Para que** pueda asignar un cliente activo a una mesa y reflejar la ocupación de forma consistente  
* **Quiero** que el sistema permita asociar un cliente a una mesa mediante la API y que esa asociación sea única por cliente

**Criterios de aceptación:**

1. **Dado** un `cliente_id` existente y una `mesa_id` existente, **cuando** se invoca `POST /assoc` con `{ "cliente_id": X, "mesa_id": Y }`, **entonces** el sistema devuelve `200` con `true`.
2. **Dado** que la asociación se ha creado, **cuando** se invoca `GET /assocs`, **entonces** el cliente aparece asociado a la mesa indicada.
3. **Dado** un cliente ya asociado a una mesa, **cuando** se invoca `POST /assoc` con el mismo `cliente_id` y otra `mesa_id`, **entonces** el cliente solo aparece en la nueva mesa (unicidad cliente→mesa).

---

#### [HU-04] Liberar cliente: desasociar y desactivar

* **Como un** responsable de mostrador (o ApiManager)  
* **Para que** pueda liberar una mesa y dejar al cliente listo para una nueva asignación  
* **Quiero** poder desasociar un cliente de su mesa y marcarlo como inactivo mediante la API

**Criterios de aceptación:**

1. **Dado** un cliente asociado, **cuando** se invoca `POST /deassoc` con `{ "cliente_id": X }`, **entonces** el sistema devuelve `200` con `true` y el cliente deja de aparecer en `GET /assocs`.
2. **Dado** un cliente existente, **cuando** se invoca `GET /cliente/off/<id>`, **entonces** el sistema devuelve `200` con `true` y el cliente queda con `activo = 0` en `GET /clientes`.
3. **Dado** un cliente asociado, **cuando** se invoca `GET /cliente/off/<id>`, **entonces** el sistema garantiza que el cliente queda sin asociación activa (liberación completa).

---

## Trazabilidad HU - Casos de uso - Endpoints - Tests

| HU | Caso de uso (Cockburn) | Endpoints | PEGS | Evidencia (tests del repo) |
|---|---|---|---|---|
| HU-01 | UC-03 Consultar ocupación | `GET /assocs` | G.4, S.2.3, S.3, S.6 | `test/test_asociaciones_controller.py`, `test/test_mostrador.py` |
| HU-02 | UC-01 Activar cliente | `GET /cliente/on`, `GET /clientes` | G.4, S.2.1, S.3, S.6 | `test/test_main.py`, `test/test_client_controller.py`, `test/test_cliente.py` |
| HU-03 | UC-02 Asociar cliente | `POST /assoc`, `GET /assocs` | G.4, S.2.3, S.3, S.6 | `test/test_main.py`, `test/test_asociaciones_controller.py` |
| HU-04 | UC-04 Liberar cliente | `POST /deassoc`, `GET /cliente/off/<id>` | G.4, S.2.1, S.2.3, S.3, S.6 | `test/test_main.py`, `test/test_asociaciones_controller.py`, `test/test_client_controller.py` |
