import pytest
from unittest.mock import Mock, MagicMock
import sys
import os

# Añadir directorios al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/backend'))

# Mockear módulos del micro:bit GLOBALMENTE antes de que se importen
import builtins
real_import = builtins.__import__

def mock_import(name, *args, **kwargs):
    if name == 'microbit':
        # Crear mock para microbit
        mock_microbit = MagicMock()
        mock_microbit.accelerometer = Mock()
        mock_microbit.accelerometer.get_x = Mock(return_value=0)
        mock_microbit.accelerometer.get_y = Mock(return_value=0)
        mock_microbit.accelerometer.get_z = Mock(return_value=0)
        mock_microbit.display = Mock()
        mock_microbit.button_a = Mock()
        mock_microbit.button_b = Mock()
        mock_microbit.sleep = Mock()
        mock_microbit.running_time = Mock(return_value=0)
        mock_microbit.Image = Mock()
        mock_microbit.uart = Mock()
        return mock_microbit
    elif name == 'radio':
        mock_radio = MagicMock()
        mock_radio.on = Mock()
        mock_radio.off = Mock()
        mock_radio.config = Mock()
        mock_radio.send = Mock()
        mock_radio.receive = Mock(return_value=None)
        mock_radio.receive_full = Mock(return_value=None)
        return mock_radio
    return real_import(name, *args, **kwargs)

# Aplicar el mock de importación
builtins.__import__ = mock_import

# Fixture para mock de base de datos
@pytest.fixture
def mock_db():
    mock_conn = Mock()
    mock_cursor = Mock()
    mock_conn.cursor.return_value = mock_cursor
    return mock_conn, mock_cursor

# Fixture para la app Flask
@pytest.fixture
def client():
    from main import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# Restaurar import original después de los tests
@pytest.fixture(autouse=True)
def restore_import():
    original_import = builtins.__import__
    yield
    builtins.__import__ = original_import