import sys
import os
import tempfile
import pytest

# Añadir el directorio src/backend al path para importar los módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src/backend'))

from main import app
import db

class TestAceptacion:
    @pytest.fixture
    def client(self):
        """Fixture que crea una BD temporal en memoria"""
        # Crear archivo temporal para la base de datos
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        tmp_file.close()
        
        # Sobrescribir temporalmente la ruta de la BD en el módulo db
        original_db_name = db.DATABASE_NAME
        db.DATABASE_NAME = tmp_file.name
        
        # Crear tablas
        from db import load_db
        load_db()
        
        # Cargar datos iniciales (como hace main.py)
        from main import load_data
        load_data()
        
        # Configurar app para testing
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
        
        # Limpiar: restaurar la base de datos original y eliminar el archivo temporal
        db.DATABASE_NAME = original_db_name
        os.unlink(tmp_file.name)
    
    def test_caso_uso_1_asignar_cliente_a_mesa(self, client):
        """Caso de uso: Un cliente llega y se le asigna una mesa"""
        # 1. Cliente solicita atención (activa microbit)
        response = client.get('/cliente/on')
        assert response.status_code == 200
        cliente = response.get_json()
        print(f"Cliente activado: {cliente}")
        
        # 2. Sistema busca mesa disponible (todas están vacías al inicio)
        response = client.get('/mesas')
        mesas = response.get_json()
        print(f"Mesas disponibles: {mesas}")
        
        # 3. Asignar cliente a una mesa (por ejemplo, la primera)
        mesa_id = mesas[0][0]
        response = client.post('/assoc', json={
            "cliente_id": cliente["id"],
            "mesa_id": mesa_id
        })
        assert response.status_code == 200
        print(f"Asociación creada: cliente {cliente['id']} -> mesa {mesa_id}")
        
        # 4. Verificar estado del sistema
        response = client.get('/assocs')
        estado = response.get_json()
        print(f"Estado actual: {estado}")
        
        # Aceptación: Cliente está en una mesa
        # Convertir estado a diccionario para facilitar la búsqueda
        estado_dict = {mesa: clientes for mesa, clientes in estado}
        assert cliente["id"] in estado_dict.get(mesa_id, [])
        print("✓ Caso de uso 1: Cliente asignado a mesa exitosamente")
    
    def test_caso_uso_2_cliente_deja_restaurante(self, client):
        """Caso de uso: Cliente termina y libera recursos"""
        # Setup: Cliente activo en mesa
        response = client.get('/cliente/on')
        cliente = response.get_json()
        cliente_id = cliente["id"]
        
        # Asignar a una mesa (primera mesa)
        response = client.get('/mesas')
        mesas = response.get_json()
        mesa_id = mesas[0][0]
        response = client.post('/assoc', json={
            "cliente_id": cliente_id,
            "mesa_id": mesa_id
        })
        assert response.status_code == 200
        
        # 1. Cliente indica que se va (desactiva microbit)
        response = client.get(f'/cliente/off/{cliente_id}')
        assert response.status_code == 200
        
        # 2. Sistema libera mesa (automáticamente por el endpoint /cliente/off)
        #    Verificamos que la asociación se haya eliminado
        response = client.get('/assocs')
        estado = response.get_json()
        # El cliente no debe estar en ninguna mesa
        for _, clientes in estado:
            assert cliente_id not in clientes
        
        # 3. Cliente disponible para nuevos usos (activo=0)
        #    Podemos verificar que el cliente está inactivo
        response = client.get(f'/cliente/{cliente_id}')
        cliente_data = response.get_json()
        assert cliente_data[2] == 0  # activo=0
        
        # 4. Podemos volver a activar el mismo cliente (porque ahora está libre)
        response = client.get('/cliente/on')
        # Debe haber clientes libres (al menos el que acabamos de liberar)
        # Nota: El endpoint /cliente/on busca clientes con activo=0, que es el caso.
        #       Pero si hay más de uno, puede que no sea el mismo. En este test, 
        #       como solo hay uno, debería ser el mismo.
        #       Sin embargo, no podemos garantizar que sea el mismo porque la función
        #       get_available_client() toma el primero con activo=0.
        #       Vamos a verificar que al menos se activa algún cliente.
        assert response.status_code == 200
        nuevo_cliente = response.get_json()
        # El cliente activado puede ser el mismo u otro, pero al menos uno.
        
        print("✓ Caso de uso 2: Recursos liberados exitosamente")
    
    def test_caso_uso_3_multiples_clientes_misma_mesa(self, client):
        """Caso de uso: Varios clientes se sientan en la misma mesa"""
        # 1. Activar dos clientes
        response = client.get('/cliente/on')
        cliente1 = response.get_json()
        response = client.get('/cliente/on')
        cliente2 = response.get_json()
        
        # 2. Asignar ambos a la misma mesa (por ejemplo, mesa con id=1)
        mesa_id = 1
        response = client.post('/assoc', json={
            "cliente_id": cliente1["id"],
            "mesa_id": mesa_id
        })
        assert response.status_code == 200
        
        response = client.post('/assoc', json={
            "cliente_id": cliente2["id"],
            "mesa_id": mesa_id
        })
        assert response.status_code == 200
        
        # 3. Verificar que la mesa tiene dos clientes
        response = client.get('/assocs')
        estado = response.get_json()
        # Buscar la mesa
        for mesa, clientes in estado:
            if mesa == mesa_id:
                assert cliente1["id"] in clientes
                assert cliente2["id"] in clientes
                assert len(clientes) == 2
                break
        else:
            pytest.fail(f"Mesa {mesa_id} no encontrada en las asociaciones")
        
        print("✓ Caso de uso 3: Múltiples clientes en la misma mesa")