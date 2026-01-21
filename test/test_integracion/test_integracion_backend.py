import sys
import os
import tempfile
import pytest

# Añadir el directorio src/backend al path para importar los módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../src/backend'))

from main import app
import db

class TestIntegration:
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
        # Necesitamos importar los controladores y llamar a load_data() o replicar su lógica
        # Como load_data() está en main, la importamos
        from main import load_data
        load_data()
        
        # Configurar app para testing
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
        
        # Limpiar: restaurar la base de datos original y eliminar el archivo temporal
        db.DATABASE_NAME = original_db_name
        os.unlink(tmp_file.name)
    
    def test_cliente_on_off_integration(self, client):
        """Prueba de integración: activar y desactivar cliente"""
        # 1. Activar un cliente (debe existir por load_data())
        response = client.get('/cliente/on')
        assert response.status_code == 200
        data = response.get_json()
        cliente_id = data['id']
        
        # 2. Verificar que está activo
        response = client.get(f'/cliente/{cliente_id}')
        assert response.status_code == 200
        cliente_data = response.get_json()
        assert cliente_data[2] == 1  # activo=1
        
        # 3. Desactivar cliente
        response = client.get(f'/cliente/off/{cliente_id}')
        assert response.status_code == 200
        
        # 4. Verificar que está inactivo
        response = client.get(f'/cliente/{cliente_id}')
        cliente_data = response.get_json()
        assert cliente_data[2] == 0  # activo=0
    
    def test_asociacion_mesa_cliente_integration(self, client):
        """Prueba completa: mesa → asociar cliente → desasociar"""
        # 1. Activar un cliente
        response = client.get('/cliente/on')
        cliente_id = response.get_json()['id']
        
        # 2. Obtener una mesa
        response = client.get('/mesas')
        mesas = response.get_json()
        mesa_id = mesas[0][0]
        
        # 3. Asociar cliente a mesa
        response = client.post('/assoc', json={
            "cliente_id": cliente_id,
            "mesa_id": mesa_id
        })
        assert response.status_code == 200
        assert response.get_json() == True
        
        # 4. Verificar asociación
        response = client.get('/assocs')
        asociaciones = response.get_json()
        # Verificar que la mesa tiene al cliente asociado
        mesa_asociaciones = {mesa: clientes for mesa, clientes in asociaciones}
        assert mesa_id in mesa_asociaciones
        assert cliente_id in mesa_asociaciones[mesa_id]
        
        # 5. Desasociar
        response = client.post('/deassoc', json={
            "cliente_id": cliente_id
        })
        assert response.status_code == 200
        
        # 6. Verificar desasociación
        response = client.get('/assocs')
        asociaciones = response.get_json()
        # El cliente no debe estar en ninguna mesa
        for _, clientes in asociaciones:
            assert cliente_id not in clientes
    
    def test_crear_y_eliminar_mesa(self, client):
        """Prueba de integración para crear y eliminar una mesa"""
        # 1. Crear una nueva mesa
        response = client.post('/mesa', json={'name': 'MesaZ'})
        assert response.status_code == 200
        assert response.get_json() == True
        
        # 2. Verificar que la mesa se ha creado
        response = client.get('/mesas')
        mesas = response.get_json()
        assert any(mesa[1] == 'MesaZ' for mesa in mesas)
        
        # 3. Obtener el ID de la mesa creada
        mesa_id = None
        for mesa in mesas:
            if mesa[1] == 'MesaZ':
                mesa_id = mesa[0]
                break
        
        # 4. Eliminar la mesa
        response = client.get(f'/mesa/del/{mesa_id}')
        assert response.status_code == 200
        assert response.get_json() == True
        
        # 5. Verificar que la mesa se ha eliminado
        response = client.get('/mesas')
        mesas = response.get_json()
        assert not any(mesa[1] == 'MesaZ' for mesa in mesas)