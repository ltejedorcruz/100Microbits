# Flasheo de firmware en micro:bit usando Mu Editor

## Objetivo

Este documento explica **cómo cargar (flash)** el firmware de cada micro:bit usando **Mu Editor (MicroPython)** y cómo copiar los ficheros auxiliares necesarios.

> Nota: este proyecto usa varios firmwares distintos según el rol del micro:bit (cliente, mesa, gateway).

---

## Requisitos

- 1 o más **BBC micro:bit** (v1 o v2).
- Cable USB **con datos**.
- **Mu Editor** instalado (modo MicroPython).
- Ficheros del proyecto:
  - Clientes: `cliente_v2_A.py`, `cliente_v2_B.py`, `cliente_v2_C.py`
  - Mesas: `mesa_v2_A.py`, `mesa_v2_B.py`, `mesa_v2_C.py`
  - Gateway: `gateway_v2.py`
  - Utilidades comunes: `utils_microbits.py`

---

## Mapeo: qué firmware va en cada micro:bit

| Rol | Archivo a flashear | Identificador en código |
|---|---|---|
| Cliente A | `cliente_v2_A.py` | `IDENTIFIER = "CA"` |
| Cliente B | `cliente_v2_B.py` | `IDENTIFIER = "CB"` |
| Cliente C | `cliente_v2_C.py` | `IDENTIFIER = "CC"` |
| Mesa A | `mesa_v2_A.py` | `IDENTIFIER = "A"` |
| Mesa B | `mesa_v2_B.py` | `IDENTIFIER = "B"` |
| Mesa C | `mesa_v2_C.py` | `IDENTIFIER = "C"` |
| Gateway (puente) | `gateway_v2.py` | muestra `G` en display |

---

## Paso 0 — Conectar el micro:bit y poner Mu en modo MicroPython

1. Conecta el micro:bit al PC por USB.
2. Abre **Mu Editor**.
3. Si Mu lo pide, selecciona el modo **BBC micro:bit (MicroPython)**.

Si todo está bien, Mu detectará el micro:bit (suele verse un icono/estado de conexión).

---

## Paso 1 — Flashear el programa principal (clientes/mesas/gateway)

1. En Mu, abre el fichero `.py` correspondiente al rol (tabla de arriba).
2. Comprueba que el código tiene un `main()` y que termina con:
   - `if __name__ == "__main__": main()`
3. Pulsa **Flash**.
4. Espera a que termine el proceso y se reinicie el micro:bit.

### Señales visuales esperadas

- **Clientes**: muestran `C` (y `+` cuando detectan golpe).
- **Mesas**: muestran `M` mientras están escuchando.
- **Gateway**: muestra `G`.

---

## Paso 2 — Copiar `utils_microbits.py` al sistema de ficheros del micro:bit

Clientes y mesas importan `get_mag()` desde `utils_microbits.py` (por ejemplo: `from utils_microbits import get_mag`).

Para que ese `import` funcione, **hay que copiar** `utils_microbits.py` dentro del micro:bit.

### Cómo copiarlo con Mu

1. En Mu, abre el panel **Files** (o “Archivos”).
2. Localiza:
   - A la izquierda: archivos de tu PC.
   - A la derecha: archivos del micro:bit.
3. Selecciona `utils_microbits.py` en tu PC.
4. Pulsa **Copy to micro:bit** (o arrastra al lado del micro:bit).

sAl terminar, en la lista de archivos del micro:bit debe aparecer `utils_microbits.py`.

> Importante: si flasheas un micro:bit y luego no copias `utils_microbits.py`, es común ver errores de import o que el programa no se ejecute correctamente.

---

## Paso 3 — Repetir el proceso para todos los micro:bits

Repite los pasos anteriores para **cada dispositivo**:

- **Clientes (CA/CB/CC)**: flashear `cliente_v2_*.py` + copiar `utils_microbits.py`.
- **Mesas (A/B/C)**: flashear `mesa_v2_*.py` + copiar `utils_microbits.py`.
- **Gateway**: flashear `gateway_v2.py` (no necesita `utils_microbits.py`).

---

## Checklist de validación rápida

- [ ] Cada micro:bit tiene el firmware correcto según su rol.
- [ ] En **clientes y mesas**, `utils_microbits.py` está copiado dentro del micro:bit.
- [ ] Todos usan la misma configuración de radio (canal/grupo), para que se comuniquen.
- [ ] Al encender:
  - Cliente: `C`
  - Mesa: `M`
  - Gateway: `G`
