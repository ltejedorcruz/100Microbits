import pytest
from unittest.mock import Mock, patch, call
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))

# Lista de todas las mesas para testear
MESA_MODULES = ['mesa_A', 'mesa_B', 'mesa_C', 'mesa_D', 'mesa_E', 'mesa_F', 'mesa_G']

@pytest.fixture(params=MESA_MODULES)
def mesa_module(request, mocker):
    """Fixture parametrizado para testear todas las mesas"""
    module_name = request.param
    
    # Mockear todas las dependencias del microbit
    mocker.patch(f'{module_name}.radio')
    mocker.patch(f'{module_name}.accelerometer')
    mocker.patch(f'{module_name}.display')
    mocker.patch(f'{module_name}.running_time')
    mocker.patch(f'{module_name}.sleep')
    mocker.patch(f'{module_name}.Image')
    
    # Importar el módulo después de mockear
    module = __import__(module_name)
    
    # Configurar valores por defecto para los mocks
    module.radio.send = Mock()
    module.radio.receive_full = Mock(return_value=None)
    module.accelerometer.get_x = Mock(return_value=0)
    module.accelerometer.get_y = Mock(return_value=0)
    module.accelerometer.get_z = Mock(return_value=0)
    module.display.show = Mock()
    module.display.clear = Mock()
    module.running_time = Mock(return_value=0)
    module.sleep = Mock()
    module.Image.YES = Mock()
    module.Image.HEART = Mock()
    
    return module

class TestMesas:
    """Tests para todas las mesas (son idénticas excepto el IDENTIFIER)"""
    
    def test_get_mag(self, mesa_module):
        """Prueba de caja negra para get_mag en todas las mesas"""
        # Configurar valores del acelerómetro
        mesa_module.accelerometer.get_x.return_value = 100
        mesa_module.accelerometer.get_y.return_value = 200
        mesa_module.accelerometer.get_z.return_value = 300
        
        result = mesa_module.get_mag()
        
        # Verificar cálculo
        expected = int((100**2 + 200**2 + 300**2)**0.5)
        assert result == expected
        
        # Verificar llamadas
        mesa_module.accelerometer.get_x.assert_called_once()
        mesa_module.accelerometer.get_y.assert_called_once()
        mesa_module.accelerometer.get_z.assert_called_once()
    
    def test_add_id_type(self, mesa_module):
        """Prueba de caja negra para add_id_type"""
        ids = []
        
        # Añadir primer ID
        mesa_module.add_id_type("id1", ids)
        assert ids == ["id1"]
        
        # Añadir segundo ID
        mesa_module.add_id_type("id2", ids)
        assert ids == ["id1", "id2"]
        
        # Añadir ID duplicado (no debería añadirse)
        mesa_module.add_id_type("id1", ids)
        assert ids == ["id1", "id2"]
        
        # Probar límite de MAX_IDS (20)
        for i in range(25):
            mesa_module.add_id_type(f"id_{i}", ids)
        
        # Solo deberían quedar los últimos 20
        assert len(ids) == 20
        assert "id1" not in ids  # El primero ya no está
    
    def test_verify_same_cli(self, mesa_module):
        """Prueba de caja negra para verify_same_cli"""
        # Configurar estado de la mesa
        mesa_module.clients = ["C1", "C2"]
        mesa_module.msgs_mesh = ["MR:123:A:C3"]
        mesa_module.mesh_reqs = {"MR:456:A:C4": 0}
        mesa_module.mesh_acks = {"MA:789:A:C5": 0}
        
        # Clientes que deberían estar en la mesa
        assert mesa_module.verify_same_cli("C1") == True  # En clients
        assert mesa_module.verify_same_cli("C3") == True  # En msgs_mesh
        assert mesa_module.verify_same_cli("C4") == True  # En mesh_reqs
        assert mesa_module.verify_same_cli("C5") == True  # En mesh_acks
        
        # Cliente que NO está en la mesa
        assert mesa_module.verify_same_cli("C6") == False
    
    def test_manage_clients_similar_vibration(self, mesa_module):
        """Prueba de caja negra: cliente con vibración similar"""
        # Configurar estado
        mesa_module.secuencia_mesa = [1000] * 10
        mesa_module.clients = []
        mesa_module.msgs_mesh = []
        mesa_module.IDENTIFIER = "A"
        mesa_module.running_time.return_value = 123456
        
        # Mensaje de cliente con secuencia similar (dentro del umbral)
        raw_msg = "C1:" + ",".join(["1000"] * 10)
        
        mesa_module.manage_clients(raw_msg)
        
        # Debería enviar un mensaje MESH_REQ
        expected_msg = "MR:123456A:A:C1"
        mesa_module.radio.send.assert_called_with(expected_msg)
        mesa_module.display.show.assert_called_with(mesa_module.Image.HEART)
        assert expected_msg in mesa_module.msgs_mesh
    
    def test_manage_mesh_MR_from_other_table(self, mesa_module):
        """Prueba de caja negra: recibir MESH_REQ de otra mesa"""
        mesa_module.mesh_reqs = {}
        mesa_module.mesh_acks = {}
        mesa_module.ids_sent_mr = []
        mesa_module.IDENTIFIER = "A"
        
        raw_msg = "MR:123:B:C1"
        
        mesa_module.manage_mesh(raw_msg)
        
        # Debería añadirse a mesh_reqs
        assert raw_msg in mesa_module.mesh_reqs
        assert mesa_module.mesh_reqs[raw_msg] == 0
        assert "123" in mesa_module.ids_sent_mr
    
    def test_send_mesh_packages(self, mesa_module):
        """Prueba de caja negra: enviar paquetes mesh"""
        # Configurar mensajes
        mesa_module.msgs_mesh = ["MR:123:A:C1"]
        mesa_module.mesh_reqs = {"MR:456:B:C2": 0}
        mesa_module.mesh_acks = {"MA:789:C:C3": 0}
        mesa_module.mesh_dels = {"MD:999:D:C4": 0}
        
        mesa_module.send_mesh_packages()
        
        # Debería enviar todos los mensajes
        assert mesa_module.radio.send.call_count == 4
        
        # Los contadores deberían incrementarse
        assert mesa_module.mesh_reqs["MR:456:B:C2"] == 1
        assert mesa_module.mesh_acks["MA:789:C:C3"] == 1
        assert mesa_module.mesh_dels["MD:999:D:C4"] == 1