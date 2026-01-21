import pytest
from unittest.mock import patch, Mock
import asociaciones_controller

class TestAsociacionesController:
    
    @patch('asociaciones_controller.get_db')
    def test_get_asociaciones_empty(self, mock_get_db):
        """Prueba obtener asociaciones vacías"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        mock_cursor.fetchall.return_value = []
        
        # Act
        result = asociaciones_controller.get_asociaciones()
        
        # Assert
        assert result == []
        mock_cursor.execute.assert_called_once_with(
            "SELECT mesa_id, cliente_id FROM asociacion"
        )
    
    @patch('asociaciones_controller.get_db')
    def test_get_asociaciones_with_data(self, mock_get_db):
        """Prueba obtener asociaciones con datos"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        mock_cursor.fetchall.return_value = [(1, 1), (1, 2), (2, 3)]
        
        # Act
        result = asociaciones_controller.get_asociaciones()
        
        # Assert
        expected = [[1, [1, 2]], [2, [3]]]
        assert result == expected
    
    @patch('asociaciones_controller.get_db')
    def test_desasociar_cliente(self, mock_get_db):
        """Prueba desasociar cliente"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = asociaciones_controller.desasociar_cliente(1)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "DELETE FROM asociacion WHERE cliente_id = ?", [1]
        )
        mock_conn.commit.assert_called_once()
    
    @patch('asociaciones_controller.get_db')
    def test_crear_asociacion(self, mock_get_db):
        """Prueba crear asociación"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        
        # Act
        result = asociaciones_controller.crear_asociacion(1, 2)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            """INSERT INTO asociacion(cliente_id, mesa_id) VALUES (?, ?)""",
            [1, 2]
        )
        mock_conn.commit.assert_called_once()
    
    @patch('asociaciones_controller.get_db')
    def test_val_asociacion_activa_true(self, mock_get_db):
        """Prueba verificar asociación activa (true)"""
        # Arrange
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor
        mock_get_db.return_value = mock_conn
        mock_cursor.fetchone.return_value = (1,)
        
        # Act
        result = asociaciones_controller.val_asociacion_activa(1)
        
        # Assert
        assert result == True
        mock_cursor.execute.assert_called_once_with(
            "SELECT COUNT(*) FROM asociacion WHERE cliente_id = ?", [1]
        )