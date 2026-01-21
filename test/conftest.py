import pytest
from unittest.mock import Mock

# Fixture para mock de base de datos
@pytest.fixture
def mock_db():
    """Fixture para mockear la conexión a la base de datos"""
    mock_conn = Mock()
    mock_cursor = Mock()
    mock_conn.cursor.return_value = mock_cursor
    return mock_conn, mock_cursor

# Fixture para la app Flask
@pytest.fixture
def client():
    """Fixture para cliente de prueba de Flask"""
    from main import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

