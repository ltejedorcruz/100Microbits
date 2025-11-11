# **System (v1.0, 11/11/2025) — Libro PEGS**

> Este libro es 1/4 de PEGS (P,E,G,S) y especifica **cómo** se comporta el sistema.  
> Referencias: 
* **Goals (G)** → G.4 Funcionalidades y G.5 Escenarios; 
* **Environment (E)** → E.2 Componentes, E.3 Restricciones, E.4 Suposiciones.  
> Regla del Standard Plan: el **System no referencia Project**. :contentReference[oaicite:13]{index=13}


**Historial**  
- v1.0 — 11/11/2025 — Primera versión completa del System.

## S.5 Prioridades

### S.5.1 Estrategia
- **MVP (Must) – Release r1 (M1):** CU-01 Asociar, CU-02 Notificar (básico), logging USB; métricas p95 operativas.
- **Should – r1.1 (M2):** re-asociación mesa↔mesa, reintentos exponenciales, dashboard mínimo en mostrador.
- **Could – r1.2 (M3):** heurística híbrida gesto+RSSI y modo ahorro (duty cycle beacons).
- **Won’t (ahora):** pagos, fidelización, inventario (ver G.6). ↗️ G.6. :contentReference[oaicite:15]{index=15}

### S.5.2 Mapa CU ↔ Componentes ↔ Datos
| CU | S-RADIO | S-CLIENTE | S-MESA | S-MOSTRADOR/API/BD | S-LOG | Datos clave |
|----|---------|-----------|--------|---------------------|-------|------------|
| CU-01 Asociar | `ASSOC_REQ/ACK`, `BEACON`, `LOC_UPDATE` | LEDs/btns/acelerómetro | gesto+RSSI, arbitraje | `POST /assoc`, registro `ASSIGNED` | USB CSV | `idCli,idMesa,RSSI,ts` |
| CU-02 Notificar | `ALERT_READY` | patrón LED/ACK | eco opcional | `POST /notify`, `DELIVERED` | USB CSV | `idCli,lat_ms,ok` |
| CU-03 Cerrar | `DELIVERED` | reset estado | n/a | `POST /delivered`, `DONE` | USB CSV | `idCli,ts_close` |

*(Los mensajes y límites de radio provienen de `radio.config` y cola por defecto=3; ver S.3). :contentReference[oaicite:16]{index=16}*

### S.5.3 Dependencias técnicas
- **r1** requiere: E.2 HW listo (5 µbit; PC), E.3 **BLE ≤10 m**, E.4 **batería ≥8 h**, **1 pedido/µbit**. Si un supuesto E.4 cae, re-planificar. :contentReference[oaicite:17]{index=17}
- **CU-02** depende de **CU-01** (estado `ASSIGNED` en BD).
- **Reintentos** dimensionados por **cola=3** y `length≤251` (evitar drop). :contentReference[oaicite:18]{index=18}

### S.5.4 Presupuestos (targets de diseño)
- **Latencia alerta (r1):** p95 ≤ **300 ms** a 5–10 m, 0–1 tabique. (E.3) :contentReference[oaicite:19]{index=19}
- **Asociación (r1):** `t_assoc` p95 ≤ **1 s**; **colisión ≤5 %** con 4 mesas.
- **Entrega (r1):** `t_close` ≤ **1 s**.
- **Fiabilidad:** entrega ≥ **95 %** (cola configurada `queue≥3`, `power≥5` si necesario). :contentReference[oaicite:20]{index=20}

### S.5.5 Criterios de “Promoción” de release
- r1 → r1.1: pasar **T-ASSOC-01** y **T-ALERT-02** con umbrales de S.6; 0 bugs críticos abiertos.
- r1.1 → r1.2: re-asociación estable (10/10 casos), dashboard operando; consumo < objetivo (si medís).

## S.6 Verificación y aceptación de criterios

### S.6.1 Matriz de aceptación (por CU)
| CU | Métrica | Umbral (aceptación) | Oráculo | Condiciones ens. |
|----|--------|----------------------|---------|------------------|
| CU-01 Asociar | `t_assoc` (gesto→ACK) | p95 ≤ **1 s** | marca y log `ASSOC_ACK` | 4 mesas, 1 cliente, 5 m |
|  | Colisiones | ≤ **5 %** | conteo `ERR{COLLISION}` | 2 mesas adyacentes |
| CU-02 Notificar | `t_alert` (mostrador→cliente) | p95 ≤ **300 ms** | marca/ACK + log | 5 m y 10 m; 0/1 tabique |
|  | Éxito entrega | ≥ **95 %** | ratio recibidos/enviados | 50 envíos por distancia |
| CU-03 Cerrar | `t_close` | ≤ **1 s** | estado `DONE` + reset cliente | mesa fija, mostrador activo |

> **Notas de HW:** radio por MicroPython con `radio.config(channel,group,power,queue,length)`; cola por defecto **3** (descarta si llena); usar `receive_full()` para obtener **RSSI dBm** y diagnosticar pérdidas. :contentReference[oaicite:21]{index=21}

### S.6.2 Plan de pruebas (T-*) y dataset/logs
**Formato de log común (CSV USB/REPL):**  
`ts, test_id, msg, idCli, idMesa, rssi, lat_ms, result` (lat_ms vacío si no aplica).  
*(USB/REPL en mu-editor; ver doc micro:bit).* :contentReference[oaicite:22]{index=22}

- **T-ASSOC-01 (CU-01):** 30 asociaciones, 4 mesas.  
  **Pasos:** inicializa `group/channel/power`, beacons 500 ms, cliente ejecuta gesto; medir `t_assoc` (mesa→ACK).  
  **Datos:** CSV con 30 filas mín.; % colisiones; RSSI medio. **Aceptar** si tabla S.6.1.  
- **T-ALERT-02 (CU-02):** 50 notificaciones a 5 m y 50 a 10 m, con 0/1 tabique.  
  **Pasos:** enviar `ALERT_READY` cada 2 s; cliente registra marca y, si procede, ACK; medir `lat_ms` y ratio.  
  **Aceptar** si `p95 ≤300 ms` y éxito ≥95 %.  
- **T-CLOSE-03 (CU-03):** 20 cierres. **Aceptar** si `t_close ≤1 s` y cliente vuelve a `UNASSIGNED`.  
- **T-QUEUE-04 (robustez cola):** saturar `queue` con `length=32`, periodo 100 ms (cola=3); contar drop vs `queue=10`.  
  **Esperado:** caída notable con `queue=3`; mejora con `queue=10` → documentar config recomendada. :contentReference[oaicite:23]{index=23}
- **T-RSSI-05 (calibración):** curva `rssi(d)` a 1–10 m; fijar umbral decisión colisión/eco.

### S.6.3 Condiciones del entorno de prueba (→ E)
- **BLE ≤10 m**, **1 pedido por micro:bit**, **PC mostrador encendido**, **batería ≥8 h** (si falla algún supuesto E.4 ⇒ abrir riesgo y re-planificar). :contentReference[oaicite:24]{index=24}
- **Interferencias**: registrar presencia de otras radios BLE/Wi-Fi (E.3). :contentReference[oaicite:25]{index=25}

### S.6.4 Criterios de fallo y gestión de errores
- **TIMEOUT** (no ACK en 1 s): reintentos exponenciales (0.2/0.5/1/2 s) hasta 30 s; log `ERR{TIMEOUT}`; UI cliente “X”.  
- **COLLISION** (dos mesas): elegir mayor **RSSI**; perdedora log `ERR{COLLISION}`.  
- **QUEUE_DROP** (cola llena): incrementar `queue` o espaciar `PERIOD`; log `ERR{BUSY}`. :contentReference[oaicite:26]{index=26}

### S.6.5 Cobertura y muestreo
- **Ensayos mínimos por release:** T-ASSOC-01 (n=30), T-ALERT-02 (n=100 en total), T-CLOSE-03 (n=20), T-QUEUE-04 (n=2 perfiles).  
- **Variación canal/grupo:** probar al menos **3 canales** (7/20/40) y **2 grupos**.

### S.6.6 Aceptación final de release
- Cumplir **todas** las filas de S.6.1 + **0 errores críticos** en T-*.  
- Entregar **CSV + vídeo corto** + captura de mu-editor (serial/trazador) como evidencia.

---
**Changelog:** v1.0 (11/11/2025) — Primera versión completa del System.