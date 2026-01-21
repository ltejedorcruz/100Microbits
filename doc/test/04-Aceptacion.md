# Pruebas de Aceptación - Sistema Mesh micro:bit + API

## 1. Objetivo
Validar que el sistema completo (micro:bits + mostrador + API + BD) funciona de forma coherente para los casos de uso implementados: activar clientes, asociar/desasociar mesas y consultar estado por API.

## 2. Alcance
Incluye los flujos reales implementados en el proyecto:
- Activacion/desactivacion de micro:bit cliente.
- Asociación cliente↔mesa por red mesh.
- Cambio de mesa (desasociación + nueva asociación).
- Persistencia y consulta en BD via API REST.

## 3. Entorno de prueba
- Python venv activo.
- Backend Flask ejecutado localmente en `http://127.0.0.1:5001`.
- Gateway micro:bit conectado al PC.
- Mesas activas: A, B y C.

## 4. Evidencias (logs de ejecución) --> en MacOS (igual en Linux)

### 4.1 Log de arranque API y peticiones
```text
(venv) noelito@MacBook-Air-de-Noel backend % python3 main.py
✓ Database loaded: ../resources/db/restaurante.db
✓ No existing associations found in database.
✓ Database initialized - ready to serve.
 * Serving Flask app 'main'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5001
 * Running on http://192.168.0.27:5001
Press CTRL+C to quit
127.0.0.1 - - [21/Jan/2026 10:54:17] "GET /clientes HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:54:17] "GET /mesas HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:54:17] "GET /assocs HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:55:15] "GET /cliente/on HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:55:51] "GET /cliente/on HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:56:49] "POST /assoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:57:29] "POST /assoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:57:43] "GET /assocs HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:58:24] "GET /mesas HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:58:31] "GET /clientes HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:59:04] "POST /deassoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 10:59:04] "POST /assoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:00:05] "GET /assocs HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:00:33] "GET /cliente/off/1 HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:00:33] "POST /deassoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:01:10] "GET /assocs HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:01:29] "GET /cliente/off/2 HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:01:29] "POST /deassoc HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:02:15] "GET /clientes HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:02:38] "GET /cliente/1 HTTP/1.1" 200 -
127.0.0.1 - - [21/Jan/2026 11:02:48] "GET /mesa/1 HTTP/1.1" 200 -
```

### 4.2 Log de mostrador (microbits/mostrador.py)
```text
(venv) noelito@MacBook-Air-de-Noel src % python3 ./microbits/mostrador.py
--- 🤑 LAUNCHING COUNTER (PC) 🤑 ---
✅ Micro:bit gateway connected: /dev/cu.usbmodem1202
--- Loading data from  API... ---
Clients loaded: {'CA': 1, 'CB': 2, 'CC': 3, 'CD': 4, 'CE': 5, 'CF': 6, 'CG': 7}
Active clients: {'CA': 0, 'CB': 0, 'CC': 0, 'CD': 0, 'CE': 0, 'CF': 0, 'CG': 0}
Loaded tables: {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5}
Table ocupation loaded: {'A': [], 'B': [], 'C': [], 'D': [], 'E': []}
✅ Connected to API
[NC<->ON]: NC:76132
✅ [API] New client ON: CA (ID: 1)
NC:76132:CA -> New NC ack sent
[NC<->ON]: NC:76132
[NC<->ON]: NC:76132
[NC<->ON]: NC:82102
✅ [API] New client ON: CB (ID: 2)
NC:82102:CB -> New NC ack sent
[NC<->ON]: NC:82102
[NC<->ON]: NC:82102
[MESH_REQ]: MR:424287C:C:CA
✅ [API] Association OK: Client CA -> Table C
MA:424287C:C:CA -> New MESH ACKs sent
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_REQ]: MR:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_ACK]: MA:424287C:C:CA
[MESH_REQ]: MR:418845A:A:CB
✅ [API] Association OK: Client CB -> Table A
MA:418845A:A:CB -> New MESH ACKs sent
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_REQ]: MR:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_ACK]: MA:418845A:A:CB
[MESH_REQ]: MR:559460C:C:CB
⚠️ [API] Client CB already associated in table -> A -> Changing to table: C
✅ [API] Disassociation OK: Client CB -> Table A
MD:5514737:A:CB -> New MESH DELs sent
✅ [API] Association OK: Client CB -> Table C
MA:559460C:C:CB -> New MESH ACKs sent
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_DEL]: MD:5514737:A:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_DEL]: MD:5514737:A:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_DEL]: MD:5514737:A:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_REQ]: MR:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[MESH_ACK]: MA:559460C:C:CB
[DC<->OFF]: DC:50638:CA
✅ [API] Client OFF: CA (ID: 1)
✅ [API] Disassociation OK: Client CA -> Table C
MD:3769985:C:CA -> New MESH DELs sent
DC:50638:CA -> New DC ack sent
[DC<->OFF]: DC:50638:CA
[DC<->OFF]: DC:50638:CA
[MESH_DEL]: MD:3769985:C:CA
[MESH_DEL]: MD:3769985:C:CA
[MESH_DEL]: MD:3769985:C:CA
[MESH_DEL]: MD:3769985:C:CA
[MESH_DEL]: MD:3769985:C:CA
[MESH_DEL]: MD:3769985:C:CA
[DC<->OFF]: DC:50638:CA
[DC<->OFF]: DC:50638:CA
[DC<->OFF]: DC:50638:CA
[DC<->OFF]: DC:43553:CB
✅ [API] Client OFF: CB (ID: 2)
✅ [API] Disassociation OK: Client CB -> Table C
MD:4828754:C:CB -> New MESH DELs sent
DC:43553:CB -> New DC ack sent
[DC<->OFF]: DC:43553:CB
[DC<->OFF]: DC:43553:CB
[MESH_DEL]: MD:4828754:C:CB
[MESH_DEL]: MD:4828754:C:CB
[MESH_DEL]: MD:4828754:C:CB
[MESH_DEL]: MD:4828754:C:CB
[MESH_DEL]: MD:4828754:C:CB
[MESH_DEL]: MD:4828754:C:CB
[DC<->OFF]: DC:43553:CB
[DC<->OFF]: DC:43553:CB
[DC<->OFF]: DC:43553:CB
^C
💸 Closing counter...
```

### 4.3 Consultas API (curl)
```text
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/clientes 
[[1,"CA",1],[2,"CB",1],[3,"CC",0],[4,"CD",0],[5,"CE",0],[6,"CF",0],[7,"CG",0]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/mesas   
[[1,"A"],[2,"B"],[3,"C"],[4,"D"],[5,"E"]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/mesa/1
[1,"A"]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs  
[[2,[1]],[3,[2]]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[[2,[1,2]]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[[3,[1]],[2,[2]]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[[2,[2]]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/mesa/1
[1,"A"]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/mesas 
[[1,"A"],[2,"B"],[3,"C"],[4,"D"],[5,"E"]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[[3,[1]]]
noelito@MacBook-Air-de-Noel proyecto_isi % curl http://127.0.0.1:5001/assocs
[]
```

## 5. Casos de aceptacion ejecutados

### CA-01 Activacion de cliente
**Dado** un cliente que solicita activacion (NC), **cuando** el mostrador procesa el mensaje, **entonces** el backend asigna un cliente disponible y se responde con `NC:ID:CLIENTE`.
- Evidencia: `NC:76132:CA -> New NC ack sent` y `GET /cliente/on` en logs API.

### CA-02 Asociacion cliente↔mesa
**Dado** un cliente activo, **cuando** una mesa emite `MR`, **entonces** se crea asociacion en BD y se emite `MA`.
- Evidencia: `MR:424287C:C:CA` → `Association OK` → `MA:424287C:C:CA`.

### CA-03 Cambio de mesa
**Dado** un cliente ya asociado, **cuando** otra mesa emite `MR`, **entonces** se desasocia la mesa anterior (`MD`) y se asocia la nueva (`MA`).
- Evidencia: `MR:559460C:C:CB` → `Disassociation OK` → `MD:5514737:A:CB` → `Association OK` → `MA:559460C:C:CB`.

### CA-04 Desactivacion de cliente
**Dado** un cliente activo, **cuando** llega `DC`, **entonces** se desactiva y se desasocia en BD.
- Evidencia: `Client OFF: CA (ID: 1)` y `MD:3769985:C:CA`.

### CA-05 Verificacion de estado via API
**Dado** el flujo anterior, **cuando** se consulta `/clientes`, `/mesas`, `/assocs`, **entonces** la BD refleja el estado esperado.
- Evidencia: salidas de `curl` mostrando asociaciones y su limpieza.

## 6. Resultado
Todos los casos de aceptacion del alcance definido pasan con evidencias registradas en logs.

## 7. Limitaciones conocidas
- El reenvio de mensajes mesh depende de la red fisica y condiciones de radio.
- No hay un protocolo de mensajería de lo más consistente existente, solo proporcionando asentimientos en asociaciones y desasociaciones.
