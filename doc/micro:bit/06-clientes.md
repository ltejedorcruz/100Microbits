# Micro:bits Cliente: detección de golpe y envío de secuencia

## Objetivo

Este documento describe el funcionamiento de los **micro:bits Cliente**:

- Qué firmware utiliza cada cliente.
- Cómo detecta un golpe mediante el acelerómetro.
- Cómo construye y envía la secuencia de vibración a las mesas.
- Qué indicadores visuales se usan para depuración.

---

## Firmware de clientes

### Archivos

- `cliente_v2_A.py` → Cliente A (`IDENTIFIER = "CA"`)
- `cliente_v2_B.py` → Cliente B (`IDENTIFIER = "CB"`)
- `cliente_v2_C.py` → Cliente C (`IDENTIFIER = "CC"`)

Cada cliente es funcionalmente idéntico; solo cambia el **identificador**, que permite a las mesas distinguirlos.

---

## Dependencias

Los clientes utilizan funciones comunes definidas en:

- `utils_microbits.py`

Por tanto, además de flashear el fichero principal, es necesario **copiar `utils_microbits.py` al micro:bit** usando Mu Editor.

---

## Configuración de radio

Los clientes usan el módulo `radio` para comunicarse con las mesas.

Parámetros principales:

- `radio.on()`
- `radio.config(length=100, queue=32, channel=7, group=0)`
- `radio.config(power=7)` (potencia máxima)

> Importante: `channel` y `group` deben coincidir con los de mesas y gateway.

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

- La media de la ventana supera un umbral.
- El valor actual también supera el umbral.
- La ventana tiene exactamente 10 muestras.

Umbral usado en el código:

- Magnitud > **1100**

Esto reduce falsos positivos por movimientos suaves o ruido.

---

## Construcción y envío del mensaje

Cuando se detecta un golpe válido:

1. Se construye un mensaje con el identificador del cliente y la secuencia completa:

```
Cx:v1,v2,v3,...,v10
```

Ejemplo:

```
CA:1020,1105,1340,1600,1500,1320,1180,1050,980,900
```

2. El mensaje se envía **varias veces** (por defecto 3) con pequeños retardos.

Esto aumenta la probabilidad de que al menos una mesa lo reciba correctamente.

---

## Indicadores en pantalla

El display del micro:bit cliente muestra:

- `C` → estado normal, esperando golpe.
- `+` → golpe detectado y mensaje enviado.

Tras el envío, el cliente vuelve al estado `C`.

---

## Temporización

El cliente ejecuta el bucle principal con un periodo fijo:

- `PERIOD = 100 ms`

Esto controla la frecuencia de muestreo del acelerómetro y el consumo de energía.

---

## Rol dentro del sistema

El cliente:

- No forma parte de la red mesh.
- No recibe ACKs ni mantiene estado de asociación.
- Simplemente emite su secuencia de vibración cuando detecta un golpe.

Toda la lógica de validación y asociación se delega en las **mesas** y el **mostrador**.

---

## Checklist de validación

- [ ] El cliente está flasheado con `cliente_v2_*.py`.
- [ ] `utils_microbits.py` está copiado en el micro:bit.
- [ ] En el display aparece `C`.
- [ ] Al golpear la mesa aparece `+`.

---

## Conclusión

Los micro:bits Cliente proporcionan una forma sencilla y robusta de identificar la presencia física de un usuario mediante vibración, enviando una huella temporal que las mesas utilizan para validar la asociación.
