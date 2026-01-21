# Micro:bit Gateway (puente): flasheo y funcionamiento

## Objetivo

Este documento describe el rol del **micro:bit gateway** (también llamado "puente") dentro del sistema:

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

- `gateway.py`

### Flasheo

El flasheo se realiza con **Mu Editor**, igual que el resto de micro:bits:

1. Conectar el micro:bit por USB.
2. Abrir `gateway.py` en Mu.
3. Pulsar **Flash**.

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

Esto permite al mostrador enviar cualquier mensaje (NC, DC, MR, MA, MD) hacia los dispositivos.

---

## Tipos de mensajes gestionados

El gateway es transparente y reenvía todos los tipos de mensajes:

- `NC:*` → Activación de nuevo cliente
- `DC:*` → Desconexión de cliente
- `MR:*` → Solicitud de asociación (Mesh Request)
- `MA:*` → Confirmación de asociación (Mesh ACK)
- `MD:*` → Eliminación de asociación (Mesh Delete)

---

## Indicadores en pantalla

El firmware muestra letras para depuración rápida:

- `G` → gateway funcionando (estado normal).
- `R` → se ha recibido un mensaje por radio y se ha enviado al PC.
- `S` → se ha recibido un mensaje desde el PC y se ha enviado por radio.

---

## Integración con el mostrador

El script del PC (`mostrador.py`) funciona junto con el gateway así:

1. El gateway recibe mensajes por radio desde las mesas o clientes.
2. Los imprime por serie al PC.
3. El mostrador procesa los mensajes y responde cuando es necesario.
4. El gateway recibe las respuestas por serie y las reenvía por radio.
5. Los dispositivos destino reciben las respuestas y completan las acciones.

Ejemplo con asociación:
1. Gateway recibe `MR` por radio desde una mesa.
2. Lo envía al PC por serie.
3. Mostrador responde con `MA` por serie.
4. Gateway reenvía `MA` por radio.
5. La mesa origen recibe el `MA` y completa la asociación.

---

## Checklist rápida

- [ ] El gateway está flasheado con `gateway.py`.
- [ ] En el display aparece `G`.
- [ ] El mostrador en PC detecta el micro:bit y deja de mostrar "Waiting for micro:bit gateway...".
- [ ] Al ocurrir eventos de radio aparecen `R` y `S` en el display.

---

## Conclusión

El micro:bit gateway permite conectar la red radio mesh con el PC de forma simple y robusta, reenviando mensajes en ambos sentidos (radio↔serie) sin cargar a las mesas ni clientes con lógica de comunicación directa con el ordenador.