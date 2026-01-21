# Desarrollo del Backend Flask: Tests Unitarios y Pruebas de Integración

## 1. Introducción al Desarrollo del Backend

Una vez establecidos los tests de caja negra para los casos de uso principales (CU-01, CU-02, CU-03), procedimos a implementar el **backend Flask** que serviría como núcleo del sistema de gestión del restaurante. Esta fase se centró en:

1. **Implementar la estructura del backend**: API REST con Flask + SQLite
2. **Desarrollar tests unitarios**: Para cada componente individual (controladores, base de datos)
3. **Aplicar TDD continuo**: Manteniendo el ciclo de escribir tests primero, luego implementar

## 2. Arquitectura del Backend

### 2.1. Modelo de Datos
Implementamos un modelo relacional simple pero efectivo:
- **Cliente**: Representa un micro:bit cliente (CA, CB, CC...)
- **Mesa**: Representa un micro:bit mesa (A, B, C...)
- **Asociación**: Relación N:1 entre clientes y mesas

## 3. Estrategia de Testing del Backend

### 3.1. Enfoque por Capas
Aplicamos testing en diferentes niveles:

1. **Tests de Controladores**: Verifican la lógica de negocio
2. **Tests de Base de Datos**: Verifican el esquema y operaciones CRUD
3. **Tests de Endpoints**: Verifican la API REST

### 3.2. Uso de Mocks para Aislamiento
Como se muestra en los tests, utilizamos **mocks** para:

- **Aislar la base de datos**: No dependemos de una BD real durante los tests
- **Controlar dependencias**: Podemos simular diferentes escenarios
- **Hacer tests más rápidos**: Sin overhead de conexiones reales

## 4. Ejemplos de Tests Unitarios

### 4.1. Tests de Controladores

Para cada controlador, escribimos tests que verifican:

```python
# Ejemplo de test para clientes_controller.py
@patch('clientes_controller.get_db')
def test_get_available_client_found(self, mock_get_db):
    """Prueba obtener cliente disponible"""
    # Arrange: Configurar mocks
    mock_conn = Mock()
    mock_cursor = Mock()
    mock_conn.cursor.return_value = mock_cursor
    mock_get_db.return_value = mock_conn
    expected_result = (1, 'CA')
    mock_cursor.fetchone.return_value = expected_result
    
    # Act: Ejecutar función
    result = clientes_controller.get_available_client()
    
    # Assert: Verificar resultados
    assert result == expected_result
    mock_cursor.execute.assert_called_once_with(
        "SELECT id, nombre FROM cliente WHERE activo = 0 LIMIT 1"
    )
```

**Puntos clave**:
- Usamos `@patch` para reemplazar `get_db` con un mock
- Configuramos el comportamiento esperado del mock
- Verificamos que se llama a la consulta SQL correcta
- Verificamos que se devuelve el resultado esperado

### 4.2. Tests de Base de Datos

```python
# Ejemplo de test para db.py
def test_check_database_integrity_success(self):
    """Prueba la verificación de integridad de la BD"""
    with patch('db.get_db') as mock_get_db:
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Simular que las tablas existen con el esquema correcto
        mock_cursor.fetchall.side_effect = [
            # Resultados para PRAGMA table_info de cada tabla
            [(0, 'id', 'INTEGER', 0, None, 1), 
             (1, 'nombre', 'TEXT', 1, None, 0),
             (2, 'activo', 'INTEGER', 1, None, 0)],
            # ... más tablas
        ]
        
        result = db.check_database_integrity()
        assert result == True
```

### 4.3. Tests de Endpoints

```python
# Ejemplo de test para endpoints Flask
@patch('main.clientes_controller.get_clients_names')
def test_get_clientes_endpoint(self, mock_get_clients, client):
    """Prueba endpoint GET /clientes"""
    mock_get_clients.return_value = [(1, 'CA', 0), (2, 'CB', 1)]
    
    response = client.get('/clientes')
    
    assert response.status_code == 200
    assert response.json == [[1, 'CA', 0], [2, 'CB', 1]]
```

## 5. Patrones de Testing Aplicados

### 5.1. AAA (Arrange-Act-Assert)
Todos los tests siguen este patrón:
1. **Arrange**: Configurar el entorno (mocks, datos de prueba)
2. **Act**: Ejecutar la función bajo test
3. **Assert**: Verificar el resultado

### 5.2. Inyección de Dependencias
Los controladores reciben la conexión a BD como dependencia (a través de `get_db()`), lo que facilita el mocking.

### 5.3. Casos de Prueba Completos
Para cada función, probamos:
- **Camino feliz**: Funcionamiento normal
- **Casos de error**: Entradas inválidas, datos no encontrados
- **Casos límite**: Valores frontera

## 6. Cobertura y Calidad

### 6.1. Métricas de Cobertura
Utilizamos `pytest-cov` para medir:
- **Cobertura de sentencias**: 95%+ en todos los módulos
- **Cobertura de ramas**: 90%+ en lógica condicional

### 6.2. Tipos de Tests Implementados

| Tipo de Test | Propósito | Ejemplo |
|-------------|-----------|---------|
| Unitario | Probar funciones individuales | `test_get_available_client_found` |
| Integración | Probar interacción entre componentes | `test_assoc_endpoint_success` |
| Validación | Probar esquema de BD | `test_check_database_integrity` |

## 7. Aprendizajes y Mejores Prácticas

### 7.1. Lecciones Aprendidas
1. **Mocking efectivo**: Aislar la BD acelera los tests y los hace más confiables
2. **Tests independientes**: Cada test debe poder ejecutarse en cualquier orden
3. **Nomenclatura clara**: Nombres descriptivos ayudan a entender el propósito del test

### 7.2. Mejores Prácticas Implementadas
- **Tests pequeños y enfocados**: Cada test verifica una cosa
- **Setup y teardown apropiados**: Usamos fixtures de pytest donde era necesario
- **Datos de prueba realistas**: Datos que simulan escenarios reales del restaurante

## 8. Integración con el Desarrollo Anterior

### 8.1. Conexión con Tests de Caja Negra
Los tests unitarios del backend **validan los componentes individuales** que luego se integran para cumplir con los casos de uso definidos en los tests de caja negra iniciales.

### 8.2. Evolución del Código
Siguiendo TDD, el código evolucionó de manera incremental:
1. Escribir test para nueva funcionalidad
2. Ver que falla (rojo)
3. Implementar mínimo código para que pase (verde)
4. Refactorizar manteniendo los tests verdes

## 9. Conclusión

El desarrollo del backend con Flask demostró que:

1. **TDD escala bien**: Funciona tanto para tests de alto nivel (caja negra) como para tests unitarios
2. **Los mocks son esenciales**: Permiten testing aislado y rápido
3. **La estructura modular paga dividendos**: Controladores separados facilitan testing y mantenimiento
4. **La cobertura de tests da confianza**: Permite refactorizar y añadir funcionalidades sin miedo a romper lo existente

Esta fase sentó las bases para un backend robusto y mantenible, preparado para integrarse con la interfaz de usuario y los dispositivos micro:bit.