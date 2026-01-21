import pytest
from unittest.mock import patch, Mock
import db

class TestDatabase:
    
    def test_get_db_connection(self):
        """Prueba la conexión a la base de datos"""
        with patch('db.sqlite3.connect') as mock_connect:
            mock_conn = Mock()
            mock_connect.return_value = mock_conn
            
            conn = db.get_db()
            
            mock_connect.assert_called_once_with(db.DATABASE_NAME)
            mock_conn.execute.assert_called_once_with("PRAGMA foreign_keys = ON;")
            assert conn == mock_conn
    
    def test_database_exists_true(self):
        """Prueba que verifica si la base de datos existe"""
        with patch('os.path.exists') as mock_exists:
            mock_exists.return_value = True
            assert db.database_exists() == True
    
    def test_database_exists_false(self):
        """Prueba cuando la base de datos no existe"""
        with patch('os.path.exists') as mock_exists:
            mock_exists.return_value = False
            assert db.database_exists() == False