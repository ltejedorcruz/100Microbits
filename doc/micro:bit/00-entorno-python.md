# Entorno de Python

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

## Componentes del proyecto en PC

El proyecto incluye dos componentes principales que se ejecutan en Python:

1. **Backend API** (`backend/main.py`) - Servidor Flask para gestión de datos
2. **Mostrador** (`mostrador.py`) - Sistema central que coordina los micro:bits

Ambos componentes requieren las mismas dependencias.

---

## Creación del entorno virtual (venv)

Se recomienda crear un entorno virtual para aislar dependencias.

### Linux / macOS

Desde la carpeta raíz del proyecto:

```bash
python3 -m venv venv
. venv/bin/activate
```

### Windows (PowerShell)

Desde la carpeta raíz del proyecto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Si el entorno se activa correctamente, el prompt mostrará `(venv)`.

---

## Instalación de paquetes necesarios

El proyecto requiere los siguientes paquetes:

- `pyserial` - Comunicación con micro:bit gateway
- `Flask` - Framework para la API web
- `requests` - Cliente HTTP para comunicación entre componentes

Instalación:

```bash
pip install pyserial Flask requests
```

> **Nota**: Anteriormente solo se requería `pyserial`. Las nuevas funcionalidades han agregado `Flask` y `requests`.

---

## Verificación de la instalación

Para comprobar que los paquetes están correctamente instalados:

```bash
python -c "import serial, flask, requests; print('pyserial:', serial.__version__, 'Flask:', flask.__version__, 'requests:', requests.__version__)"
```

Si no aparece ningún error, el entorno está listo.

---

## Relación con el proyecto

Este entorno de Python se utiliza para ejecutar los **scripts del proyecto en el PC**:

- `mostrador.py` - Mostrador principal (coordinación en tiempo real)
- `backend/main.py` - API REST para persistencia de datos
- `microbit_api_manager.py` - Gestor de comunicación con la API

Los micro:bits **no utilizan este entorno**, ya que ejecutan **MicroPython directamente en el dispositivo**.

---

## Ejecución de los componentes

### 1. Iniciar la API (Backend)

```bash
cd backend
python main.py
```

La API se ejecutará en `http://localhost:5001`

### 2. Iniciar el Mostrador

```bash
python mostrador.py
```

El mostrador detectará automáticamente el gateway y se conectará a la API.

---

## Buenas prácticas

- No subir el directorio `venv/` al repositorio (agregar a `.gitignore`).
- Activar siempre el entorno antes de ejecutar cualquier componente.
- Instalar dependencias solo dentro del entorno virtual.
- Mantener actualizado el archivo `requirements.txt` si se utiliza:
  ```bash
  pip freeze > requirements.txt
  ```

---

## Solución de problemas

### Error: "ModuleNotFoundError: No module named 'serial'"
- Asegúrate de que el entorno virtual está activado (`(venv)` en el prompt).
- Verifica la instalación: `pip list | grep pyserial`

### Error: "Address already in use"
- El puerto 5001 está ocupado. Detén otros procesos o cambia el puerto en `backend/main.py`.

### Error: Permisos en Linux/Mac
- Si hay problemas con puertos seriales:
  ```bash
  sudo usermod -a -G dialout $USER
  ```
  Reinicia la sesión después de ejecutar este comando.

---

## Conclusión

Con este entorno configurado, el sistema está preparado para ejecutar tanto el backend API como el mostrador en el PC de forma reproducible y controlada, independientemente del sistema operativo utilizado.