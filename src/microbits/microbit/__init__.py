# Stub para el módulo micro:bit
import types

# Crear stubs para los componentes del micro:bit
accelerometer = types.SimpleNamespace()
accelerometer.get_x = lambda: 0
accelerometer.get_y = lambda: 0
accelerometer.get_z = lambda: 0

display = types.SimpleNamespace()
display.show = lambda x: None
display.clear = lambda: None
display.scroll = lambda x, delay=150: None

button_a = types.SimpleNamespace()
button_a.is_pressed = lambda: False
button_a.was_pressed = lambda: False

button_b = types.SimpleNamespace()
button_b.is_pressed = lambda: False
button_b.was_pressed = lambda: False

sleep = lambda ms: None
running_time = lambda: 0

Image = types.SimpleNamespace()
Image.YES = 'YES'
Image.NO = 'NO'
Image.HEART = 'HEART'
Image.HAPPY = 'HAPPY'
Image.SAD = 'SAD'
Image.CONFUSED = 'CONFUSED'

uart = types.SimpleNamespace()
uart.init = lambda baudrate: None
uart.any = lambda: False
uart.readline = lambda: b''

# Para compatibilidad
pin0 = types.SimpleNamespace()
pin0.read_analog = lambda: 0