# Desarrollo Guiado por Pruebas (TDD) - Fase Inicial: Tests de Caja Negra

## 1. Introducción y Enfoque

Este proyecto siguió una metodología de **Desarrollo Guiado por Pruebas (TDD)** desde el inicio, aplicando específicamente el enfoque de **pruebas de caja negra** para diseñar los tests antes de implementar el código. La estrategia consistió en:

1. **Escribir tests primero**: Partiendo únicamente de la especificación de los casos de uso, sin conocimiento del código interno.
2. **Implementar después**: Desarrollar el código mínimo necesario para hacer pasar los tests.
3. **Refactorizar**: Mejorar el código manteniendo los tests en verde.

Este enfoque asegura que el código cumpla exactamente con los requisitos especificados y facilita la detección temprana de errores.

## 2. Contexto del Proyecto

El sistema desarrollado es un **sistema de gestión de restaurante** que utiliza dispositivos micro:bit para:

- **Clientes**: Dispositivos que solicitan asociación a mesas.
- **Mesas**: Dispositivos que reciben asociaciones de clientes.
- **Mostrador**: Componente central (en PC) que coordina las asociaciones y notificaciones.
- **Gateway**: Puente de comunicación entre micro:bits y el mostrador.

Los **casos de uso principales** (CU) implementados inicialmente fueron:

- **CU-01**: Asociar cliente a mesa
- **CU-02**: Notificar al cliente que su pedido está listo
- **CU-03**: Cerrar asociación (pedido entregado)

## 3. Fase 1: Diseño de Tests de Caja Negra

Antes de escribir una sola línea de código de producción, se diseñaron tests basados exclusivamente en la **especificación funcional** de cada caso de uso.

### 3.1. Principios Aplicados

1. **Independencia del código**: Los tests se diseñaron sin conocer la implementación interna.
2. **Enfoque en comportamiento**: Cada test verifica que el sistema se comporte según lo especificado.
3. **Casos límite**: Se incluyeron tests para entradas inválidas y casos de error.

### 3.2. Estructura de los Tests Iniciales

Los tests siguieron la estructura **Arrange-Act-Assert**:

1. **Arrange**: Configurar el entorno (crear mocks de dependencias)
2. **Act**: Ejecutar la operación del sistema
3. **Assert**: Verificar que el resultado sea el esperado

## 4. Ejemplos de Tests Iniciales

### 4.1. Test CU-01: Asociar Cliente a Mesa

```python
import pytest
from mostrador import Mostrador

def test_cu01_asociar_deja_cliente_assigned(mocker):
    """
    CU-01 Asociar: al asociar cliente↔mesa, el estado en BD debe ser ASSIGNED.
    """
    db = mocker.Mock()
    radio = mocker.Mock()

    sut = Mostrador(db=db, radio=radio)

    sut.asociar(id_cliente="c1", id_mesa="m1")

    db.guardar_asociacion.assert_called_once_with(
        id_cliente="c1",
        id_mesa="m1",
        estado="ASSIGNED",
    )

def test_cu01_asociar_rechaza_entradas_invalidas(mocker):
    db = mocker.Mock()
    radio = mocker.Mock()
    sut = Mostrador(db=db, radio=radio)

    with pytest.raises(ValueError):
        sut.asociar(id_cliente="", id_mesa="m1")

    with pytest.raises(ValueError):
        sut.asociar(id_cliente="c1", id_mesa="")

    db.guardar_asociacion.assert_not_called()
```

**Puntos clave del diseño**:
- Se verifica que la asociación se guarda con estado `ASSIGNED`
- Se prueban casos de error con entradas vacías
- Se usan mocks para aislar las dependencias (BD y radio)

### 4.2. Test CU-02: Notificar Pedido Listo

```python
import pytest
from mostrador import Mostrador

def test_cu02_notificar_solo_si_assigned(mocker):
    """
    CU-02 depende de estado ASSIGNED.
    """
    db = mocker.Mock()
    radio = mocker.Mock()
    sut = Mostrador(db=db, radio=radio)

    # No está asociado => debe fallar
    with pytest.raises(RuntimeError):
        sut.notificar_listo("c1")

    # Asociamos y ya debe notificar
    sut.asociar("c1", "m1")
    sut.notificar_listo("c1")

    radio.enviar_alerta.assert_called_once_with(id_cliente="c1")
```

**Puntos clave del diseño**:
- Verifica la precondición (cliente debe estar asociado)
- Prueba el flujo completo: asociación → notificación
- Valida que se envíe la alerta por radio

### 4.3. Test CU-03: Cerrar Asociación

```python
import pytest
from mostrador import Mostrador

def test_cu03_cerrar_marca_done(mocker):
    """
    CU-03: POST
    """
    db = mocker.Mock()
    radio = mocker.Mock()
    sut = Mostrador(db=db, radio=radio)

    sut.asociar("c1", "m1")
    sut.cerrar("c1")

    db.guardar_asociacion.assert_called_with(
        id_cliente="c1",
        id_mesa="m1",
        estado="DONE",
    )

def test_cu03_no_cierra_si_cliente_no_existe(mocker):
    db = mocker.Mock()
    radio = mocker.Mock()
    sut = Mostrador(db=db, radio=radio)

    with pytest.raises(RuntimeError):
        sut.cerrar("c999")

    db.guardar_asociacion.assert_not_called()
```

**Puntos clave del diseño**:
- Verifica el cambio de estado a `DONE`
- Prueba casos de error (cliente no existente)
- Asegura integridad del flujo de estados

## 5. Fase 2: Implementación Guiada por Tests

Una vez escritos los tests, se procedió a implementar el código del `Mostrador`:

### 5.1. Ciclo TDD Aplicado

Para cada test:
1. **Ejecutar test**: Fallaba porque el código no existía
2. **Implementar mínimo código**: Solo lo necesario para pasar el test
3. **Refactorizar**: Mejorar el código manteniendo los tests en verde

### 5.2. Ejemplo de Implementación Resultante

```python
class Mostrador:
    def __init__(self, db, radio):
        self.db = db
        self.radio = radio
    
    def asociar(self, id_cliente, id_mesa):
        if not id_cliente or not id_mesa:
            raise ValueError("ID de cliente o mesa inválido")
        
        self.db.guardar_asociacion(
            id_cliente=id_cliente,
            id_mesa=id_mesa,
            estado="ASSIGNED"
        )
    
    def notificar_listo(self, id_cliente):
        # Verificar que el cliente está asociado
        asociacion = self.db.obtener_asociacion(id_cliente)
        if not asociacion or asociacion.estado != "ASSIGNED":
            raise RuntimeError("Cliente no asociado")
        
        self.radio.enviar_alerta(id_cliente=id_cliente)
    
    def cerrar(self, id_cliente):
        asociacion = self.db.obtener_asociacion(id_cliente)
        if not asociacion:
            raise RuntimeError("Cliente no existe")
        
        self.db.guardar_asociacion(
            id_cliente=id_cliente,
            id_mesa=asociacion.id_mesa,
            estado="DONE"
        )
```

## 6. Beneficios Obtenidos

### 6.1. Calidad del Código
- **Cobertura de requisitos**: Cada línea de código responde a un requisito verificado por tests
- **Detección temprana de errores**: Los tests fallaban inmediatamente si la implementación no cumplía la especificación
- **Documentación viva**: Los tests sirven como documentación ejecutable del comportamiento esperado

### 6.2. Mantenibilidad
- **Refactorización segura**: Cualquier cambio que rompa funcionalidad es detectado inmediatamente
- **Regresión controlada**: Nuevas funcionalidades no rompen las existentes
- **Diseño desacoplado**: El uso de mocks obliga a pensar en interfaces claras

### 6.3. Proceso de Desarrollo
- **Ritmo constante**: Ciclos cortos de test-implementación-refactorización
- **Feedback inmediato**: Saber en segundos si el código funciona correctamente
- **Confianza**: Poder realizar cambios con la seguridad de que los tests detectarán errores

## 7. Conclusión

El enfoque de **escribir tests de caja negra primero** demostró ser efectivo para:

1. **Clarificar requisitos**: Forzó a pensar detenidamente en el comportamiento esperado
2. **Guiar el diseño**: La necesidad de mockear dependencias llevó a un diseño más modular
3. **Garantizar calidad**: Cada funcionalidad fue verificada antes de considerarse completa

Los tres tests iniciales (CU-01, CU-02, CU-03) sentaron las bases para una implementación robusta y mantenible del sistema de gestión de restaurante, estableciendo un patrón que se mantuvo a lo largo de todo el proyecto.

**Lección clave**: Comenzar con tests de caja negra no solo mejora la calidad del código, sino que también acelera el desarrollo al proporcionar objetivos claros y verificables desde el inicio.