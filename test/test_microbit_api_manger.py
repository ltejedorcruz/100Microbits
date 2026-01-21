import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))

class TestApiManager:
    
    def test_load_data_success(self, mocker):
        """Prueba de caja negra: carga exitosa de datos"""
        from microbit_api_manager import ApiManager
        
        # Mockear requests
        mock_response_clients = mocker.Mock()
        mock_response_clients.status_code = 200
        mock_response_clients.json.return_value = [
            [1, "CA", True],
            [2, "CB", False]
        ]
        
        mock_response_mesas = mocker.Mock()
        mock_response_mesas.status_code = 200
        mock_response_mesas.json.return_value = [
            [1, "A"],
            [2, "B"]
        ]
        
        mock_response_assocs = mocker.Mock()
        mock_response_assocs.status_code = 200
        mock_response_assocs.json.return_value = [
            [1, [1]],  # Mesa A tiene cliente CA
            [2, []]    # Mesa B no tiene clientes
        ]
        
        # Mockear requests.get
        mock_get = mocker.patch('microbit_api_manager.requests.get')
        mock_get.side_effect = [
            mock_response_clients,
            mock_response_mesas,
            mock_response_assocs
        ]
        
        # Crear instancia con mock serial
        mock_serial = mocker.Mock()
        api = ApiManager(mock_serial)
        
        # Verificar que los datos se cargaron correctamente
        assert api.map_id_clientes == {"CA": 1, "CB": 2}
        assert api.map_active_clientes == {"CA": True, "CB": False}
        assert api.map_id_mesas == {"A": 1, "B": 2}
        assert api.map_id_mesas_clientes == {"A": ["CA"], "B": []}