from microbit import *
import math


# Magnitud actual:
def get_mag():
    x = accelerometer.get_x()
    y = accelerometer.get_y()
    z = accelerometer.get_z()

    return int(math.sqrt(x**2 + y**2 + z**2))

# Dos btoones A+B pulsados durante 'seconds' segundos:
def check_2_long_press(seconds):

    if not (button_a.is_pressed() and button_b.is_pressed()):
        return False

    start_time = running_time()
    target_ms = seconds * 1000

    # Mientras se mantengan pulsados ambos...
    while button_a.is_pressed() and button_b.is_pressed():
        elapsed = running_time() - start_time
        
        # TRUE: Si hemos superado el tiempo
        if elapsed >= target_ms:
            return True

        # Cuenta atrás
        remaining = seconds - int(elapsed / 1000)

        sleep(30) # Pequeña pausa para estabilidad

    # Si salimos del bucle es que soltó los botones antes de tiempo
    return False

# Enviar ráfaga de mensajes por microbit mostrador (burst):
def send_brust(api, msg, burst):
    for i in range(burst):
        api.micro.write(msg.encode('utf-8'))
        time.sleep(0.05)