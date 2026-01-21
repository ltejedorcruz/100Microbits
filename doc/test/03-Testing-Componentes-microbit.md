# Testing de Componentes micro:bit: Configuración, Stubs y Estrategia de Pruebas

## 1. Introducción: Testing de Software Embebido en PC

Una vez completado el backend Flask y su suite de tests, abordamos el **desafío más complejo**: testear el código destinado a ejecutarse en dispositivos micro:bit. Dado que:

1. **No siempre disponemos de hardware físico** para cada desarrollador
2. **Los tests en hardware real son lentos** y propensos a errores de entorno
3. **Necesitamos integración continua** que se ejecute en servidores sin micro:bits

Implementamos una estrategia que permite **ejecutar y testear código de micro:bit en un PC**, utilizando técnicas avanzadas de mocking y stubbing.

## 2. Configuración del Entorno de Testing

### 2.1. Dependencias Requeridas

Creamos un entorno virtual aislado con todas las dependencias necesarias:

```bash
# Crear y activar entorno virtual
python -m venv venv
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias de desarrollo
pip install pytest pytest-mock pytest-cov
pip install requests flask  # Para el backend
pip install pyserial       # Para comunicación serial (mockeada)
```

### 2.2. Configuración de pytest (`pytest.ini`)

El archivo `pytest.ini` centraliza la configuración de los tests:

```ini
[pytest]
testpaths = tests
pythonpath = src/backend src/microbits
addopts = -v --cov=src/backend --cov=src/microbits --cov-report=html --cov-report=term-missing
```

**Propósito de cada opción**:
- `testpaths = tests`: Indica dónde buscar los tests
- `pythonpath = src/backend src/microbits`: Añade estos directorios al PYTHONPATH
- `addopts`: Opciones por defecto:
  - `-v`: Salida verbosa
  - `--cov=src/backend --cov=src/microbits`: Mide cobertura para ambos directorios
  - `--cov-report=html --cov-report=term-missing`: Genera informe HTML y muestra líneas no cubiertas

## 3. El Problema: Código micro:bit ≠ Entorno PC

### 3.1. Incompatibilidad Inherente

El código para micro:bit importa módulos específicos de la plataforma:
```python
from microbit import accelerometer, display, button_a, button_b, sleep, Image
import radio
```

Estos módulos **no existen en un PC estándar**, causando errores de importación al intentar ejecutar tests.

### 3.2. Solución: Stubs y Mocks

Implementamos una **jerarquía de sustituciones**:

1. **Stubs básicos** (`__init__.py`, `radio.py`): Reemplazan módulos faltantes
2. **Mocks dinámicos** (`conftest.py`): Configuran comportamiento específico para cada test
3. **Patches selectivos**: Reemplazan funciones concretas durante los tests

## 4. Stubs: Sustitutos de Módulos Faltantes

### 4.1. `src/microbits/__init__.py` - Stub del Módulo micro:bit

**Propósito**: Proporcionar versiones "dummy" de todos los componentes del micro:bit que puedan importarse en un PC.

**Contenido clave**:
```python
# Simula el acelerómetro con funciones que devuelven 0
accelerometer = types.SimpleNamespace()
accelerometer.get_x = lambda: 0
accelerometer.get_y = lambda: 0
accelerometer.get_z = lambda: 0

# Simula la pantalla LED
display = types.SimpleNamespace()
display.show = lambda x: None  # No hace nada en PC

# Simula botones
button_a = types.SimpleNamespace()
button_a.is_pressed = lambda: False

# Simula funciones de tiempo
sleep = lambda ms: None  # No espera realmente
```

**Por qué es necesario**: Sin este stub, cualquier `import microbit` fallaría en PC, imposibilitando la importación de los scripts para testing.

### 4.2. `src/microbits/radio.py` - Stub del Módulo Radio

**Propósito**: Simular la comunicación por radio entre micro:bits.

**Funciones implementadas**:
- `on()`, `off()`: Activar/desactivar radio
- `config()`: Configurar parámetros (ignorado)
- `send(message)`: "Enviar" mensaje (en realidad solo registra)
- `receive()`: "Recibir" mensaje (devuelve None por defecto)

**Importancia**: La radio es crucial para la comunicación mesh entre dispositivos. El stub permite testear la lógica de comunicación sin hardware.

## 5. `conftest.py`: Configuración Global de Tests

### 5.1. Mocking Global de Importaciones

El `conftest.py` intercepta las importaciones **antes de que ocurran**:

```python
# Sobrescribir la función built-in __import__
real_import = builtins.__import__

def mock_import(name, *args, **kwargs):
    if name == 'microbit':
        # Devolver mock del micro:bit
        return create_microbit_mock()
    elif name == 'radio':
        # Devolver mock de radio
        return create_radio_mock()
    # Para otros módulos, importar normalmente
    return real_import(name, *args, **kwargs)

builtins.__import__ = mock_import
```

**Ventaja**: Los módulos se mockean automáticamente, sin necesidad de modificar el código bajo test.

### 5.2. Fixtures Compartidas

Definimos fixtures reutilizables en `conftest.py`:

```python
@pytest.fixture
def mock_db():
    """Fixture para mock de base de datos"""
    mock_conn = Mock()
    mock_cursor = Mock()
    mock_conn.cursor.return_value = mock_cursor
    return mock_conn, mock_cursor

@pytest.fixture
def client():
    """Fixture para cliente Flask de testing"""
    from main import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
```

**Beneficio**: Estos fixtures están disponibles automáticamente en todos los tests del directorio.

## 6. Tests para Cada Tipo de micro:bit

### 6.1. Tests para Cliente (`test_cliente.py`)

**Estrategia**: Mockear el hardware específico y probar la lógica de:
- **Activación/desactivación**: Simular pulsación de botones
- **Detección de movimiento**: Mockear valores del acelerómetro
- **Comunicación por radio**: Mockear envío/recepción

**Ejemplo clave**:
```python
def test_check_2_long_press_true(self, mocker):
    """Prueba que detecta pulsación larga de ambos botones"""
    # Configurar mocks para simular botones presionados
    cliente.button_a.is_pressed = mocker.Mock(return_value=True)
    cliente.button_b.is_pressed = mocker.Mock(return_value=True)
    cliente.running_time = mocker.Mock(side_effect=[0, 1000, 4000])
    
    result = cliente.check_2_long_press(3)
    assert result is True  # Debería detectar 3 segundos de pulsación
```

### 6.2. Tests para Mesas (A-G) (`test_mesas.py`)

**Desafío**: 7 archivos idénticos excepto por el identificador.

**Solución**: Fixture parametrizado que prueba todas las mesas:

```python
MESA_MODULES = ['mesa_A', 'mesa_B', 'mesa_C', 'mesa_D', 'mesa_E', 'mesa_F', 'mesa_G']

@pytest.fixture(params=MESA_MODULES)
def mesa_module(request, mocker):
    """Fixture que prueba cada mesa automáticamente"""
    module_name = request.param
    # Mockear todas las dependencias
    mocker.patch(f'{module_name}.radio')
    mocker.patch(f'{module_name}.accelerometer')
    # ... más mocks
    return imported_module
```

**Tests comunes a todas las mesas**:
1. **Detección de vibraciones similares** (`test_get_mag`)
2. **Gestión de clientes** (`test_manage_clients`)
3. **Comunicación mesh** (`test_manage_mesh`)
4. **Reenvío de paquetes** (`test_send_mesh_packages`)

### 6.3. Tests para Gateway (`test_gateway.py`)

**Propósito**: Verificar la comunicación bidireccional:
- **Radio → UART**: Recibir mensajes de micro:bits y enviarlos al PC
- **UART → Radio**: Recibir mensajes del PC y enviarlos por radio

**Casos probados**:
- Recepción de mensajes por radio
- Envío de mensajes desde UART
- Comportamiento cuando no hay datos

### 6.4. Tests para Mostrador (`test_mostrador.py`)

**Complejidad**: Integra comunicación serial, API REST y lógica de negocio.

**Estrategia**:
1. Mockear el puerto serial (`pyserial`)
2. Mockear las llamadas a la API (`requests`)
3. Verificar el procesamiento correcto de mensajes

**Flujos probados**:
- Activación de nuevos clientes (`rec_new_client`)
- Desconexión de clientes (`rec_del_client`)
- Procesamiento de solicitudes mesh (`rec_mesh_req`)

### 6.5. Tests para ApiManager (`test_microbit_api_manager.py`)

**Enfoque**: Probar la integración con el backend Flask sin servidor real.

**Técnica**: Mockear `requests.get` y `requests.post` para simular respuestas de la API.

**Funcionalidades verificadas**:
- Carga inicial de datos desde API
- Activación/desactivación de clientes
- Asociación/desasociación de mesas

## 7. Ejecución y Cobertura

### 7.1. Comandos de Ejecución

```bash
# Ejecutar todos los tests
pytest

# Ejecutar tests específicos
pytest tests/test_cliente.py
pytest tests/test_mesas.py::TestMesas::test_get_mag

# Con cobertura detallada
pytest --cov=src/microbits --cov-report=html
```

### 7.2. Métricas de Cobertura Alcanzadas

- **Cobertura de código micro:bit**: ~85-90%
- **Líneas excluidas**: Principalmente imports específicos de micro:bit y configuraciones de hardware
- **Ramas cubiertas**: Todos los caminos lógicos principales

## 8. Lecciones Aprendidas y Mejores Prácticas

### 8.1. Beneficios de esta Estrategia

1. **Independencia del hardware**: Tests ejecutables en cualquier PC
2. **Velocidad**: Los tests se ejecutan en segundos vs. minutos con hardware
3. **Confiabilidad**: Resultados consistentes independientes del estado del hardware
4. **Integración continua**: Compatible con pipelines CI/CD

### 8.2. Desafíos Superados

1. **Mocking de módulos built-in**: Solucionado con `conftest.py` y sobreescritura de `__import__`
2. **Estado compartido entre tests**: Resuelto con fixtures de pytest y mocks frescos para cada test
3. **Pruebas de código asíncrono**: Simulado con mocks controlados de tiempo

### 8.3. Recomendaciones para Proyectos Similares

1. **Invertir en stubs temprano**: Crear stubs básicos al inicio del proyecto
2. **Usar fixtures parametrizados**: Para código repetitivo con variaciones mínimas
3. **Mockear a nivel de módulo**: En `conftest.py` para cobertura global
4. **Validar con hardware periódicamente**: Aunque los tests se ejecuten en PC, verificar periódicamente con hardware real

## 9. Conclusión

La estrategia de testing implementada demuestra que es posible **testear exhaustivamente código para hardware embebido sin el hardware**. Combinando:

- **Stubs** para módulos faltantes
- **Mocks** para comportamiento específico
- **Fixtures** para configuración reutilizable
- **Cobertura** para métricas objetivas

Logramos una suite de tests que:
-  Se ejecuta en cualquier entorno de desarrollo
-  Detecta regresiones de forma fiable
-  Permite refactorizar con confianza
-  Facilita la integración continua

Este enfoque no solo es aplicable a micro:bits, sino a cualquier proyecto que involucre hardware específico o dependencias externas difíciles de usar en entornos de testing.