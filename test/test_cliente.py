import pytest
import sys
import os

# Añadir al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))

class TestCliente:
    
    def test_get_mag(self, mocker):
        """Prueba de caja negra para la función get_mag"""
        # Mockear math.sqrt
        mock_sqrt = mocker.patch('cliente.math.sqrt')
        mock_sqrt.return_value = 500
        
        # Importar después de mockear
        import cliente
        
        # Mockear los métodos del acelerómetro
        cliente.accelerometer.get_x = mocker.Mock(return_value=100)
        cliente.accelerometer.get_y = mocker.Mock(return_value=200)
        cliente.accelerometer.get_z = mocker.Mock(return_value=300)
        
        result = cliente.get_mag()
        
        assert result == 500
        cliente.accelerometer.get_x.assert_called_once()
        cliente.accelerometer.get_y.assert_called_once()
        cliente.accelerometer.get_z.assert_called_once()
    
    def test_check_2_long_press_true(self, mocker):
        """Prueba de caja negra: botones presionados durante el tiempo requerido"""
        import cliente
        
        # Configurar mocks
        cliente.button_a.is_pressed = mocker.Mock(return_value=True)
        cliente.button_b.is_pressed = mocker.Mock(return_value=True)
        cliente.running_time = mocker.Mock(side_effect=[0, 1000, 4000])
        cliente.sleep = mocker.Mock()
        
        result = cliente.check_2_long_press(3)
        
        assert result is True
        # Verificar que sleep fue llamado al menos una vez
        assert cliente.sleep.call_count >= 1
        # Verificar que el argumento fue 30 (opcional)
        cliente.sleep.assert_called_with(30)
    
    def test_check_2_long_press_false(self, mocker):
        """Prueba de caja negra: botones soltados antes del tiempo"""
        import cliente
        
        # Configurar mocks - botón B se suelta en la segunda comprobación
        cliente.button_a.is_pressed = mocker.Mock(return_value=True)
        cliente.button_b.is_pressed = mocker.Mock(side_effect=[True, False])
        cliente.running_time = mocker.Mock(return_value=0)
        cliente.sleep = mocker.Mock()
        
        result = cliente.check_2_long_press(3)
        
        assert result is False
    
    def test_set_on_with_id(self):
        """Prueba de caja negra: set_on cuando ya tiene ID"""
        import cliente
        
        # El cliente ya tiene ID, debería devolverlo sin hacer nada
        result = cliente.set_on("CLIENT123")
        
        assert result == "CLIENT123"
    
    def test_set_off_success(self, mocker):
        """Prueba de caja negra: desconexión exitosa"""
        import cliente
        
        # Mockear dependencias
        cliente.radio.receive = mocker.Mock(return_value="DC:12345:CLIENT123")
        cliente.radio.send = mocker.Mock()
        cliente.display.show = mocker.Mock()
        cliente.Image.NO = "NO"
        cliente.sleep = mocker.Mock()
        
        # Mockear random.randint
        mocker.patch('cliente.random.randint', return_value=12345)
        
        cliente.set_off("CLIENT123")
        
        # Verificar que se envió el mensaje de desconexión
        assert cliente.radio.send.called
        # Verificar que se mostró la imagen NO
        cliente.display.show.assert_called_with("NO")