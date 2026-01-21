# Micro:bits Cliente: detección de golpe y gestión dinámica

## Objetivo

Este documento describe el funcionamiento de los **micro:bits Cliente**:

- Qué firmware utilizan los clientes.
- **Cómo se activan y obtienen su identificador dinámicamente** desde la API.
- Cómo detectan un golpe mediante el acelerómetro.
- Cómo construyen y envían la secuencia de vibración a las mesas.
- Qué indicadores visuales se usan para depuración.
- **Especificación completa de los mensajes** que envía y recibe.

---

## Firmware de clientes

### Archivo

- `cliente.py` → **Firmware único para todos los clientes**

**Importante**: Todos los clientes usan exactamente el mismo firmware. El identificador (CA, CB, CC, CD, CE, CF, CG) se asigna dinámicamente desde la API cuando el cliente se activa.

---

## Asignación dinámica de identificadores

### Sistema actual
- **Un solo firmware** para todos los clientes.
- El identificador se asigna **automáticamente** cuando el cliente se activa.
- La API asigna el primer identificador disponible (CA, CB, ... CG).
- **Ventajas**:
  - Más fácil de mantener (solo un archivo).
  - Los clientes son intercambiables.
  - Se puede expandir fácilmente agregando más clientes en la API.

---

## Dependencias

El firmware `cliente.py` incluye todas las funciones necesarias. **No se necesita copiar** `utils_microbits.py` al micro:bit.

---

## Configuración de radio

Los clientes usan el módulo `radio` para comunicarse con las mesas y el gateway.

Parámetros principales:

- `radio.on()`
- `radio.config(length=100, queue=32, channel=7, group=0)`
- `radio.config(power=7)` (potencia máxima)

> **Importante**: `channel` y `group` deben coincidir con los de mesas y gateway.

---

## Especificación de mensajes del cliente

### Tabla de mensajes

| Tipo | Dirección | Formato | Ejemplo | Descripción |
|------|-----------|---------|---------|-------------|
| **NC** (Nuevo Cliente) | Cliente → Mostrador | `NC:id_temp` | `NC:12345` | Solicita activación de un cliente nuevo |
| **NC+** (Confirmación activación) | Mostrador → Cliente | `NC:id_temp:IDENTIFICADOR` | `NC:12345:CA` | Asigna identificador al cliente |
| **DC** (Desconectar Cliente) | Cliente → Mostrador | `DC:id_temp:IDENTIFICADOR` | `DC:12345:CA` | Solicita desactivación del cliente |
| **DC+** (Confirmación desactivación) | Mostrador → Cliente | `DC:id_temp:IDENTIFICADOR` | `DC:12345:CA` | Confirma la desactivación |
| **Golpe** (Secuencia vibración) | Cliente → Mesas | `IDENTIFICADOR:v1,v2,...,v10` | `CA:1020,1105,...,900` | Envía secuencia de vibración para asociación |

### Campos explicados

- **id_temp**: Número aleatorio generado por el cliente para identificar la transacción.
- **IDENTIFICADOR**: Nombre asignado por la API (CA, CB, CC, CD, CE, CF, CG).
- **v1,...,v10**: Valores de magnitud del acelerómetro (10 muestras).

---

## Activación y desactivación dinámica

### Activación (ON) - Flujo completo
1. **Estado inicial**: Cliente inactivo, muestra `C`.
2. **Usuario**: Presiona **ambos botones (A+B) durante 3 segundos**.
3. **Cliente**: Genera `id_temp` aleatorio (ej: 12345).
4. **Cliente → Mostrador**: Envía `NC:12345`.
5. **Mostrador**: Recibe NC, busca cliente libre en API, asigna identificador (ej: CA).
6. **Mostrador → Cliente**: Responde `NC:12345:CA`.
7. **Cliente**: Muestra `CA` (activado), guarda identificador.
8. **API**: Actualiza estado del cliente a "activo=1".

### Desactivación (OFF) - Flujo completo
1. **Estado**: Cliente activo, muestra su identificador (ej: CA).
2. **Usuario**: Presiona **ambos botones (A+B) durante 3 segundos**.
3. **Cliente**: Genera nuevo `id_temp` (ej: 67890).
4. **Cliente → Mostrador**: Envía `DC:67890:CA`.
5. **Mostrador**: Recibe DC, desactiva cliente en API.
6. **Mostrador**: Si cliente estaba asociado a mesa, envía `MD` para desasociarlo.
7. **Mostrador → Cliente**: Responde `DC:67890:CA`.
8. **Cliente**: Muestra `Image.NO`, luego `C` (inactivo).
9. **API**: Actualiza estado del cliente a "activo=0".

---

## Ventana de aceleración

El cliente lee continuamente el acelerómetro y calcula la **magnitud total**:

\[ \sqrt{x^2 + y^2 + z^2} \]

Los valores se almacenan en una ventana deslizante:

- Lista `secuencia`
- Tamaño fijo: **10 muestras**

Si la lista supera 10 elementos, se elimina el más antiguo.

---

## Detección de golpe

Un golpe se considera válido cuando:

1. El cliente está **activo** (tiene identificador asignado).
2. La ventana tiene **exactamente 10 muestras**.
3. La **media** de la ventana supera el umbral.
4. El **valor actual** también supera el umbral.

Umbral usado:

- Magnitud > **1100**

Esto reduce falsos positivos por movimientos suaves o ruido.

---

## Construcción y envío del mensaje de golpe

Cuando se detecta un golpe válido:

1. Se construye un mensaje con el identificador asignado y la secuencia completa:

```
IDENTIFICADOR:v1,v2,v3,...,v10
```

Ejemplo:

```
CA:1020,1105,1340,1600,1500,1320,1180,1050,980,900
```

2. El mensaje se envía **3 veces** (burst) con retardos de 10ms entre envíos.

> **Nota**: La ráfaga aumenta la probabilidad de recepción, importante en entornos con interferencias.

---

## Indicadores en pantalla

| Estado | Display | Descripción |
|--------|---------|-------------|
| **Inactivo** | `C` | Cliente apagado, esperando activación |
| **Activando** | `+` | Enviando solicitud NC |
| **Activado** | `IDENTIFICADOR` (ej: CA) | Cliente activo con identificador asignado |
| **Golpe detectado** | `+` (breve) | Secuencia de vibración enviada |
| **Desactivando** | `Image.NO` | Confirmación de desactivación recibida |

---

## Temporización

El cliente ejecuta el bucle principal con un periodo fijo:

- `PERIOD = 100 ms`

Esto controla:
- Frecuencia de muestreo del acelerómetro.
- Detección de pulsaciones de botones.
- Consumo de energía (bajo cuando inactivo).


---

## Rol dentro del sistema

El cliente actúa como **sensor físico inteligente**:

-  **Detección física**: Acelerómetro para golpes.
-  **Interfaz de usuario**: Botones para activación/desactivación.
-  **Comunicación bidireccional**: Envía y recibe mensajes.
-  **Estado dinámico**: Se activa/desactiva según necesidad.

**No gestiona**:
- Asociaciones con mesas (lo hace el mostrador).
- Persistencia de estado (lo hace la API).
- Red mesh (solo comunicación punto a punto).

---

## Checklist de validación

- [ ] Cliente flasheado con `cliente.py`.
- [ ] Al inicio muestra `C`.
- [ ] Presionar A+B 3s activa el cliente (muestra identificador como CA, CB, etc.).
- [ ] Golpear mesa (activo) muestra `+` brevemente.
- [ ] Presionar A+B 3s (activo) desactiva el cliente (muestra `C`).
- [ ] Los mensajes se ven en el mostrador (NC, DC, secuencias).

---

## Conclusión

Los micro:bits Cliente proporcionan una forma **dinámica, robusta e intercambiable** de identificar usuarios:

1. **Flexibilidad**: Un firmware para todos, identificadores asignados dinámicamente.
2. **Fiabilidad**: Múltiples validaciones (umbral, ventana completa, estado activo).
3. **Usabilidad**: Interfaz simple (botones A+B) con feedback visual claro.
4. **Integración**: Comunicación bidireccional con el sistema completo.

El sistema soporta **hasta 7 clientes simultáneos** que pueden ser intercambiados y reasignados sin reprogramación.

---
