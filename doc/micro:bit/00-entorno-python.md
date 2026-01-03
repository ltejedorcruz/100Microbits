# Entorno de Python para el mostrador (PC)

## Objetivo

Este documento describe cómo preparar el **entorno de Python en el PC** necesario para ejecutar los **scripts del proyecto** que se ejecutan fuera de los micro:bits.

El objetivo es que cualquier persona pueda reproducir la ejecución del proyecto en PC de forma limpia, sin depender del Python global del sistema.

---

## Requisitos previos

- **Python 3.8 o superior** instalado.
- Acceso a terminal:
  - Linux / macOS: Terminal
  - Windows: PowerShell

Para comprobar la versión instalada:

```bash
python3 --version
```
(o en Windows)
```powershell
python --version
```

---



## Creación del entorno virtual (venv)

Se recomienda crear un entorno virtual para aislar dependencias.

### Linux / macOS

Desde la carpeta del proyecto:

```bash
python3 -m venv venv
. venv/bin/activate
```

### Windows (PowerShell)

Desde la carpeta del proyecto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Si el entorno se activa correctamente, el prompt mostrará `(venv)`.

---

## Instalación de paquetes necesarios

El mostrador utiliza comunicación por puerto serie para hablar con el micro:bit gateway.

Paquete requerido:

- `pyserial`

Instalación:

```bash
pip install pyserial
```

---

## Verificación de la instalación

Para comprobar que el paquete está correctamente instalado:

```bash
python -c "import serial; print(serial.__version__)"
```

Si no aparece ningún error, el entorno está listo.

---

## Relación con el proyecto

Este entorno de Python se utiliza para ejecutar los **scripts del proyecto en el PC**, principalmente:

- `mostrador_v2.py` (mostrador / lógica central)

Los micro:bits **no utilizan este entorno**, ya que ejecutan **MicroPython directamente en el dispositivo**.

---

## Buenas prácticas

- No subir el directorio `venv/` al repositorio (`.gitignore`).
- Activar siempre el entorno antes de ejecutar el mostrador.
- Instalar dependencias solo dentro del entorno virtual.

---

## Conclusión

Con este entorno configurado, el sistema está preparado para ejecutar el mostrador en el PC de forma reproducible y controlada, independientemente del sistema operativo utilizado.
