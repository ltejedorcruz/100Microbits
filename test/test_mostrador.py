import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))

class TestMostrador:
    
    def test_rec_new_client(self, mocker):
        """Prueba de caja negra: recibir nuevo cliente"""
        import mostrador
        
        mock_api = mocker.Mock()
        mock_serial = mocker.Mock()
        mock_api.micro = mock_serial
        mock_api.client_on = mocker.Mock(return_value="CA")
        
        # Mockear random.randint
        mocker.patch('mostrador.random.randint', return_value=12345)
        
        mostrador.rec_new_client(mock_api, ["NC", "12345"])
        
        # Verificar llamadas
        mock_api.client_on.assert_called_with("12345")
        
        # Verificar que se escribió en el serial
        expected_msg = "NC:12345:CA\n"
        # Llamada 3 veces (burst=3)
        assert mock_serial.write.call_count == 3
        
        # Verificar que al menos una llamada contiene el mensaje esperado
        calls = [call[0][0] for call in mock_serial.write.call_args_list]
        assert expected_msg.encode('utf-8') in calls
    
    def test_rec_del_client(self, mocker):
        """Prueba de caja negra: recibir desconexión de cliente"""
        import mostrador
        
        # Mockear la lista global ids_msgs
        mocker.patch.object(mostrador, 'ids_msgs', [])
        
        mock_api = mocker.Mock()
        mock_api.client_off = mocker.Mock(return_value="OK")
        
        # Mockear client_in_table para que devuelva None (cliente no en mesa)
        mocker.patch('mostrador.client_in_table', return_value=None)
        
        # Mockear send_mesh_del
        mock_send_mesh_del = mocker.patch('mostrador.send_mesh_del')
        
        # Mockear send_brust
        mock_send_brust = mocker.patch('mostrador.send_brust')
        
        # Ejecutar la función
        mostrador.rec_del_client(mock_api, ["DC", "12345", "CA"])
        
        # Verificar llamadas
        mock_api.client_off.assert_called_with("CA")
        
        # Verificar que send_brust fue llamado
        # El mensaje debe ser "DC:12345:CA\n" con burst=3
        mock_send_brust.assert_called_once_with(mock_api, "DC:12345:CA\n", 3)
        
        # Verificar que send_mesh_del NO fue llamado (porque client_in_table devolvió None)
        mock_send_mesh_del.assert_not_called()