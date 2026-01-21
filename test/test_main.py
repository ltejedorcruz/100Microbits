import pytest
import json
from unittest.mock import patch, Mock

class TestFlaskEndpoints:
    
    @patch('main.clientes_controller.get_clients_names')
    def test_get_clientes_endpoint(self, mock_get_clients, client):
        """Prueba endpoint GET /clientes"""
        mock_get_clients.return_value = [(1, 'CA', 0), (2, 'CB', 1)]
        
        response = client.get('/clientes')
        
        assert response.status_code == 200
        # Flask's jsonify convierte tuplas a listas
        assert response.json == [[1, 'CA', 0], [2, 'CB', 1]]
    
    @patch('main.clientes_controller.insert_client')
    def test_insert_client_endpoint(self, mock_insert, client):
        """Prueba endpoint POST /cliente"""
        mock_insert.return_value = True
        
        response = client.post('/cliente', 
                             json={'name': 'CC'},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.clientes_controller.delete_by_id')
    def test_delete_client_endpoint(self, mock_delete, client):
        """Prueba endpoint GET /cliente/del/<id>"""
        mock_delete.return_value = True
        
        response = client.get('/cliente/del/1')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.clientes_controller.get_by_id')
    def test_get_cliente_endpoint(self, mock_get, client):
        """Prueba endpoint GET /cliente/<id>"""
        mock_get.return_value = (1, 'CA', 0)
        
        response = client.get('/cliente/1')
        
        assert response.status_code == 200
        assert response.json == [1, 'CA', 0]
    
    @patch('main.clientes_controller.get_available_client')
    @patch('main.clientes_controller.set_activo_status')
    def test_client_on_endpoint_success(self, mock_set_status, mock_get_client, client):
        """Prueba endpoint GET /cliente/on (éxito)"""
        mock_get_client.return_value = (1, 'CA')
        mock_set_status.return_value = True
        
        response = client.get('/cliente/on')
        
        assert response.status_code == 200
        assert response.json == {'id': 1, 'name': 'CA'}
        mock_set_status.assert_called_once_with(1, True)
    
    @patch('main.clientes_controller.get_available_client')
    def test_client_on_endpoint_no_available(self, mock_get_client, client):
        """Prueba endpoint GET /cliente/on (sin clientes disponibles)"""
        mock_get_client.return_value = None
        
        response = client.get('/cliente/on')
        
        assert response.status_code == 404
        assert response.json == {'error': 'No available clients'}
    
    @patch('main.clientes_controller.set_activo_status')
    @patch('main.asociaciones_controller.val_asociacion_activa')
    @patch('main.asociaciones_controller.desasociar_cliente')
    def test_client_off_endpoint(self, mock_desasociar, mock_val_asociacion, mock_set_status, client):
        """Prueba endpoint GET /cliente/off/<c_id>"""
        mock_val_asociacion.return_value = True
        mock_set_status.return_value = True
        mock_desasociar.return_value = True
        
        response = client.get('/cliente/off/1')
        
        assert response.status_code == 200
        assert response.json == True
        mock_set_status.assert_called_once_with(1, False)
        mock_desasociar.assert_called_once_with(1)
    
    # --- Tests para Endpoints de Mesas ---
    
    @patch('main.mesas_controller.get_mesas_names')
    def test_get_mesas_endpoint(self, mock_get_mesas, client):
        """Prueba endpoint GET /mesas"""
        mock_get_mesas.return_value = [(1, 'A'), (2, 'B')]
        
        response = client.get('/mesas')
        
        assert response.status_code == 200
        assert response.json == [[1, 'A'], [2, 'B']]
    
    @patch('main.mesas_controller.insert_mesa')
    def test_insert_mesa_endpoint(self, mock_insert, client):
        """Prueba endpoint POST /mesa"""
        mock_insert.return_value = True
        
        response = client.post('/mesa', 
                             json={'name': 'C'},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.mesas_controller.delete_by_id')
    def test_delete_mesa_endpoint(self, mock_delete, client):
        """Prueba endpoint GET /mesa/del/<id>"""
        mock_delete.return_value = True
        
        response = client.get('/mesa/del/1')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.mesas_controller.get_by_id')
    def test_get_mesa_endpoint(self, mock_get, client):
        """Prueba endpoint GET /mesa/<id>"""
        mock_get.return_value = (1, 'A')
        
        response = client.get('/mesa/1')
        
        assert response.status_code == 200
        assert response.json == [1, 'A']
    
    # --- Tests para Endpoints de Asociaciones ---
    
    @patch('main.asociaciones_controller.get_asociaciones')
    def test_get_assocs_endpoint(self, mock_get_assocs, client):
        """Prueba endpoint GET /assocs"""
        mock_get_assocs.return_value = [[1, [1, 2]], [2, [3]]]
        
        response = client.get('/assocs')
        
        assert response.status_code == 200
        assert response.json == [[1, [1, 2]], [2, [3]]]
    
    @patch('main.asociaciones_controller.val_asociacion_activa')
    @patch('main.asociaciones_controller.desasociar_cliente')
    @patch('main.asociaciones_controller.crear_asociacion')
    def test_assoc_endpoint_success(self, mock_crear, mock_desasociar, mock_val_asociacion, client):
        """Prueba endpoint POST /assoc (éxito)"""
        mock_val_asociacion.return_value = False
        mock_crear.return_value = True
        
        response = client.post('/assoc',
                             json={'cliente_id': 1, 'mesa_id': 2},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.asociaciones_controller.val_asociacion_activa')
    @patch('main.asociaciones_controller.desasociar_cliente')
    @patch('main.asociaciones_controller.crear_asociacion')
    def test_assoc_endpoint_with_existing(self, mock_crear, mock_desasociar, mock_val_asociacion, client):
        """Prueba endpoint POST /assoc con asociación existente"""
        mock_val_asociacion.return_value = True
        mock_crear.return_value = True
        
        response = client.post('/assoc',
                             json={'cliente_id': 1, 'mesa_id': 2},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == True
        mock_desasociar.assert_called_once_with(1)
    
    @patch('main.asociaciones_controller.crear_asociacion')
    def test_assoc_endpoint_error(self, mock_crear, client):
        """Prueba endpoint POST /assoc con error"""
        mock_crear.side_effect = Exception("Error de base de datos")
        
        response = client.post('/assoc',
                             json={'cliente_id': 1, 'mesa_id': 2},
                             content_type='application/json')
        
        assert response.status_code == 400
        assert 'error' in response.json
    
    @patch('main.asociaciones_controller.val_asociacion_activa')
    @patch('main.asociaciones_controller.desasociar_cliente')
    def test_deassoc_endpoint_success(self, mock_desasociar, mock_val_asociacion, client):
        """Prueba endpoint POST /deassoc (éxito)"""
        mock_val_asociacion.return_value = True
        mock_desasociar.return_value = True
        
        response = client.post('/deassoc',
                             json={'cliente_id': 1},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == True
    
    @patch('main.asociaciones_controller.val_asociacion_activa')
    def test_deassoc_endpoint_no_association(self, mock_val_asociacion, client):
        """Prueba endpoint POST /deassoc sin asociación existente"""
        mock_val_asociacion.return_value = False
        
        response = client.post('/deassoc',
                             json={'cliente_id': 1},
                             content_type='application/json')
        
        assert response.status_code == 200
        assert response.json == False