# 02-flash-microbits.md

# Flasheo de firmware en micro:bit usando Mu Editor

## Objetivo

Este documento explica **cómo cargar (flash)** el firmware de cada micro:bit usando **Mu Editor (MicroPython)**. El proyecto utiliza diferentes firmwares según el rol del dispositivo (cliente, mesa, gateway) y soporta **7 mesas y 7 clientes**.

---

## Requisitos

- **Micro:bits** (mínimo 1 gateway + 1 mesa + 1 cliente para pruebas, idealmente 15 para sistema completo)
- **Cables USB con datos** (uno por micro:bit)
- **Mu Editor** instalado (modo MicroPython)
- **Ficheros del proyecto**:
  - Gateway: `gateway.py`
  - Mesas: `mesa_A.py`, `mesa_B.py`, `mesa_C.py`, `mesa_D.py`, `mesa_E.py`, `mesa_F.py`, `mesa_G.py`
  - Clientes: `cliente.py` (único para todos)

---

## Mapeo: qué firmware va en cada micro:bit

| Rol | Archivo a flashear | Identificador | Cantidad |
|-----|-------------------|---------------|----------|
| Gateway (puente) | `gateway.py` | Muestra `G` en display | 1 |
| Mesa A | `mesa_A.py` | `IDENTIFIER = "A"` | 1 |
| Mesa B | `mesa_B.py` | `IDENTIFIER = "B"` | 1 |
| Mesa C | `mesa_C.py` | `IDENTIFIER = "C"` | 1 |
| Mesa D | `mesa_D.py` | `IDENTIFIER = "D"` | 1 |
| Mesa E | `mesa_E.py` | `IDENTIFIER = "E"` | 1 |
| Mesa F | `mesa_F.py` | `IDENTIFIER = "F"` | 1 |
| Mesa G | `mesa_G.py` | `IDENTIFIER = "G"` | 1 |
| Cliente (cualquiera) | `cliente.py` | Se asigna desde API (CA, CB, ... CG) | 7 |

---

## Paso 0 — Conectar el micro:bit y configurar Mu

1. Conecta el micro:bit al PC por USB.
2. Abre **Mu Editor**.
3. Selecciona el modo **BBC micro:bit (MicroPython)**.

Si todo está bien, Mu detectará el micro:bit (aparecerá un mensaje de conexión).

---

## Paso 1 — Flashear el programa principal

1. En Mu, abre el fichero `.py` correspondiente al rol.
2. Comprueba que el código incluye:
   - Para mesas: `IDENTIFIER = "X"` (donde X es la letra correcta)
   - Para todos: función `main()` y `if __name__ == "__main__": main()`
3. Pulsa **Flash** (icono de rayo o menú "Flash").
4. Espera a que termine (el micro:bit se reiniciará).

### Señales visuales esperadas

- **Gateway**: Muestra `G` constantemente, parpadea `R` (recibido por radio) o `S` (enviado por serie).
- **Mesas**: Muestran `M` mientras escuchan, corazón cuando detectan cliente, tick cuando completan asociación.
- **Clientes**: Muestran `C` en espera, `+` al detectar golpe, identificador asignado cuando están activos.

---

## Paso 2 — Verificar configuración de radio

**Todos los dispositivos** deben usar la misma configuración de radio para comunicarse:

- `channel = 7`
- `group = 0`
- `length = 100`

Verifica en cada firmware que estas configuraciones coincidan:

**Gateway** (`gateway.py`):
```python
radio.config(channel=7, group=0, length=100)
```

**Mesas** (`mesa_X.py`):
```python
radio.config(length=100, queue=32, channel=7, group=0)
```

**Clientes** (`cliente.py`):
```python
radio.config(length=100, queue=32, channel=7, group=0)
```

---

## Paso 3 — Repetir para todos los dispositivos

Conecta y flashea **cada micro:bit** siguiendo esta secuencia recomendada:

1. **Gateway** (1 dispositivo)
2. **Mesas** (7 dispositivos, A-G)
3. **Clientes** (7 dispositivos)

> **Consejo**: Etiqueta físicamente cada micro:bit con su rol (ej: "Mesa A", "Cliente 1") para evitar confusiones.


## Checklist de validación

- [ ] Gateway flasheado con `gateway.py` → muestra `G`
- [ ] Cada mesa flasheada con su archivo específico (ej: `mesa_A.py` para mesa A) → muestra `M`
- [ ] Cada cliente flasheado con `cliente.py` → muestra `C`
- [ ] Todos usan `channel=7` y `group=0`
- [ ] Gateway conectado al PC por USB
- [ ] API y mostrador ejecutándose en el PC

---

## Configuración mínima para pruebas

Si no tienes 15 micro:bits, puedes empezar con:

1. **1 Gateway** - Conectado al PC
2. **1 Mesa** (ej: Mesa A) - Para detectar clientes
3. **1 Cliente** - Para pruebas de asociación

Esto permite probar el flujo completo: cliente golpea mesa → se detecta → asociación → ACK.

---

## Conclusión

Con todos los dispositivos correctamente flasheados y configurados, el sistema está listo para la **integración con el mostrador**.