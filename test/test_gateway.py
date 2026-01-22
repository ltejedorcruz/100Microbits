import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src/microbits'))

class TestGateway:
    
    def test_receive_with_message(self, mocker):
        """Prueba de caja negra: recibir mensaje por radio"""
        # Primero configurar el mock de print
        mock_print = mocker.patch('builtins.print')
        
        # Luego importar el módulo
        import gateway
        
        # Configurar radio para recibir mensaje
        gateway.radio.receive = mocker.Mock(return_value="Hello World")
        gateway.display.show = mocker.Mock()
        gateway.sleep = mocker.Mock()
        
        gateway.receive()
        
        # Verificar que se imprimió el mensaje
        mock_print.assert_called_with("Hello World")
        # Verificar que se mostró "R"
        gateway.display.show.assert_called_with("R")
        gateway.sleep.assert_called_with(100)
    
    def test_send_with_uart_data(self, mocker):
        """Prueba de caja negra: enviar mensaje desde UART a radio"""
        import gateway
        
        # Configurar UART con datos
        gateway.uart.any = mocker.Mock(return_value=True)
        gateway.uart.readline = mocker.Mock(return_value=b"Test Message\n")
        gateway.radio.send = mocker.Mock()
        gateway.display.show = mocker.Mock()
        gateway.sleep = mocker.Mock()
        
        gateway.send()
        
        # Verificar que se envió por radio
        gateway.radio.send.assert_called_with("Test Message")
        # Verificar que se mostró "S"
        gateway.display.show.assert_called_with("S")
        gateway.sleep.assert_called_with(100)
    
    def test_send_no_uart_data(self, mocker):
        """Prueba de caja negra: UART sin datos"""
        import gateway
        
        gateway.uart.any = mocker.Mock(return_value=False)
        gateway.radio.send = mocker.Mock()
        gateway.display.show = mocker.Mock()
        
        gateway.send()
        
        # No debería enviar nada
        gateway.radio.send.assert_not_called()
        gateway.display.show.assert_not_called()