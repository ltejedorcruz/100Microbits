# Micro:bit Gateway (puente): flasheo y funcionamiento

## Objetivo

Este documento describe el rol del **micro:bit gateway** (también llamado “puente”) dentro del sistema:

- Qué firmware lleva.
- Cómo se comunica con el PC.
- Cómo reenvía mensajes entre la red radio (mesh) y el mostrador.

---

## Qué es el gateway

El gateway es un micro:bit dedicado que actúa como **pasarela** entre:

- La **red radio** (mesas/mesh) usando el módulo `radio`.
- El **PC** usando el puerto serie por USB (UART).

Su función es desacoplar el sistema:

- Las mesas y clientes solo hablan por **radio**.
- El PC solo habla por **serie**.

---

## Firmware del gateway

### Archivo

- `gateway_v2.py`

### Flasheo

El flasheo se realiza con **Mu Editor**, igual que el resto de micro:bits:

1. Conectar el micro:bit por USB.
2. Abrir `gateway_v2.py` en Mu.
3. Pulsar **Flash**.

> El gateway no necesita copiar `utils_microbits.py`.

---

## Configuración radio y serie

Para poder comunicarse con las mesas, el gateway configura la radio con los mismos parámetros:

- `channel = 7`
- `group = 0`
- `length = 100`

Además inicializa la UART a 115200 baudios para hablar con el PC:

- `uart.init(baudrate=115200)`

---

## Funcionamiento interno

El gateway hace dos tareas en bucle:

### 1) Radio → PC

- Lee mensajes recibidos por radio.
- Si llega uno, lo manda al PC con `print(received)`.

Esto hace que el script del mostrador (en el PC) pueda leerlos con `pyserial`.

### 2) PC → Radio

- Comprueba si hay datos por UART (`uart.any()`).
- Lee una línea enviada desde el PC.
- La reenvía a la red radio con `radio.send(msg_pc)`.

Esto permite al mostrador enviar `MA` (ACKs) o cualquier otro mensaje hacia las mesas.

---

## Indicadores en pantalla

El firmware muestra letras para depuración rápida:

- `G` → gateway funcionando (estado normal).
- `R` → se ha recibido un mensaje por radio y se ha enviado al PC.
- `S` → se ha recibido un mensaje desde el PC y se ha enviado por radio.

---

## Integración con el mostrador

El script del PC (`mostrador_v2.py`) funciona junto con el gateway así:

1. El gateway recibe `MR` por radio desde las mesas.
2. Lo imprime por serie.
3. El mostrador lo lee y responde con `MA` (ACK).
4. El gateway recibe el `MA` por serie y lo reenvía por radio.
5. La mesa origen recibe el `MA` y completa la asociación.

---

## Checklist rápida

- [ ] El gateway está flasheado con `gateway_v2.py`.
- [ ] En el display aparece `G`.
- [ ] El mostrador en PC detecta el micro:bit y deja de mostrar “Waiting for micro:bit...”.
- [ ] Al ocurrir eventos (MR/MA) aparecen `R` y `S` en el display.

---

## Conclusión

El micro:bit gateway permite conectar la red radio mesh con el PC de forma simple y robusta, reenviando mensajes en ambos sentidos (radio<->serie) sin cargar a las mesas con lógica de comunicación con el ordenador.
