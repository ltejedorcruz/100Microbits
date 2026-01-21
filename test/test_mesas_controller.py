import pytest
from unittest.mock import patch, Mock
import mesas_controller

class TestMesasController:
    
    @patch('mesas_controller.get_db')
    def test_get_mesas_names(self, mock_get_db):
        """Prueba obtener nombres de mesas"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        expected_result = [(1, 'A'), (2, 'B')]
        mock_cursor.fetchall.return_value = expected_result
        
        # Act
        result = mesas_controller.get_mesas_names()
        
        # Assert
        assert result == expected_result
        mock_cursor.execute.assert_called_once_with(
            "SELECT mesa.id, mesa.nombre FROM mesa"
        )
    
    @patch('mesas_controller.get_db')
    def test_insert_mesa(self, mock_get_db):
        """Prueba insertar mesa"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = mesas_controller.insert_mesa('C')
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO mesa(nombre) VALUES (?)", ['C']
        )
        mock_conn.commit.assert_called_once()
    
    @patch('mesas_controller.get_db')
    def test_get_by_id(self, mock_get_db):
        """Prueba obtener mesa por ID"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        expected_result = (1, 'A')
        mock_cursor.fetchone.return_value = expected_result
        
        # Act
        result = mesas_controller.get_by_id(1)
        
        # Assert
        assert result == expected_result
        mock_cursor.execute.assert_called_once_with(
            "SELECT id, nombre FROM mesa WHERE id = ?", [1]
        )