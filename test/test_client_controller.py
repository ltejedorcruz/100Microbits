import pytest
from unittest.mock import patch, Mock
import clientes_controller

class TestClientesController:
    
    @patch('clientes_controller.get_db')
    def test_get_clients_names(self, mock_get_db):
        """Prueba obtener nombres de clientes"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        expected_result = [(1, 'CA', 0), (2, 'CB', 1)]
        mock_cursor.fetchall.return_value = expected_result
        
        # Act
        result = clientes_controller.get_clients_names()
        
        # Assert
        assert result == expected_result
        mock_cursor.execute.assert_called_once_with(
            "SELECT id, nombre, activo FROM cliente"
        )
    
    @patch('clientes_controller.get_db')
    def test_set_activo_status_true(self, mock_get_db):
        """Prueba activar cliente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = clientes_controller.set_activo_status(1, True)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "UPDATE cliente SET activo = ? WHERE id = ?", [1, 1]
        )
        mock_conn.commit.assert_called_once()
    
    @patch('clientes_controller.get_db')
    def test_set_activo_status_false(self, mock_get_db):
        """Prueba desactivar cliente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = clientes_controller.set_activo_status(2, False)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "UPDATE cliente SET activo = ? WHERE id = ?", [0, 2]
        )
        mock_conn.commit.assert_called_once()
    
    @patch('clientes_controller.get_db')
    def test_get_available_client_found(self, mock_get_db):
        """Prueba obtener cliente disponible"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        expected_result = (1, 'CA')
        mock_cursor.fetchone.return_value = expected_result
        
        # Act
        result = clientes_controller.get_available_client()
        
        # Assert
        assert result == expected_result
        mock_cursor.execute.assert_called_once_with(
            "SELECT id, nombre FROM cliente WHERE activo = 0 LIMIT 1"
        )
    
    @patch('clientes_controller.get_db')
    def test_get_available_client_not_found(self, mock_get_db):
        """Prueba cuando no hay clientes disponibles"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        mock_cursor.fetchone.return_value = None
        
        # Act
        result = clientes_controller.get_available_client()
        
        # Assert
        assert result is None
    
    @patch('clientes_controller.get_db')
    def test_insert_client(self, mock_get_db):
        """Prueba insertar cliente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = clientes_controller.insert_client('CC')
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO cliente(nombre) VALUES (?)", ['CC']
        )
        mock_conn.commit.assert_called_once()
    
    @patch('clientes_controller.get_db')
    def test_delete_by_id_success(self, mock_get_db):
        """Prueba eliminar cliente exitosamente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = clientes_controller.delete_by_id(1)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "DELETE FROM cliente WHERE id = ?", [1]
        )
        mock_conn.commit.assert_called_once()
    
    @patch('clientes_controller.get_db')
    def test_delete_by_id_failure(self, mock_get_db):
        """Prueba error al eliminar cliente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_cursor.execute.side_effect = Exception("Error de base de datos")
        mock_get_db.return_value = mock_conn
        
        # Act
        result = clientes_controller.delete_by_id(1)
        
        # Assert
        assert result == False
    
    @patch('clientes_controller.get_db')
    def test_get_by_id(self, mock_get_db):
        """Prueba obtener cliente por ID"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        expected_result = (1, 'CA', 0)
        mock_cursor.fetchone.return_value = expected_result
        
        # Act
        result = clientes_controller.get_by_id(1)
        
        # Assert
        assert result == expected_result
        mock_cursor.execute.assert_called_once_with(
            "SELECT id, nombre, activo FROM cliente WHERE id = ?", [1]
        )