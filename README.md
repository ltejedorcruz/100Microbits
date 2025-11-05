# Proyecto_ISI



## Especificaciones del producto --> 5 Micro:bit cada uno:

La placa aloja el procesador ARM Cortex-M4 con 128KB de memoria RAM. Además contiene 512KB de memoria flash (no volátil)
en la que se pueden almacenar programas y datos en ficheros.


En la placa micro:bit vienen integrados varios sensores:
• Un sensor táctil
• Un acelerómetro que permite medir la posición del micro:bit en los ejes X, Y y Z
• Un magnetómetro que permite utilizar el micro:bit como brújula y como detector de metales
• Un sensor de temperatura del procesador
• Los leds se pueden utilizar como sensores de intensidad lumínica

La radio Bluetooth (BLE 5.0) permite enviar y recibir mensajes vía radio a otros micro:bit o a otros dispositivos Bluetooth como
teléfonos móviles.

El micro:bit se puede conectar por USB a un ordenador para transferir datos y para recibir alimentación eléctrica, aunque también
puede ser alimentado mediante baterías externas.


## Requisitos del proyecto:

- Hacer interfaz gráfica (API) del mostrador para situar cada microbit en cada mesa -> Python.
Interconectar API del mostrador con la red mesh de los microbits de manera consistente con una base de datos,
donde se registre todo lo que se hace.

- Cuando un cliente realiza un pedido en el mostrador, se le asigna un microbit. Después el cliente se sentará en una mesa fija
y en ese momento, el microbit se conectará a la red mesh y en el mostrador se sabrá en que mesa/localización está.
Todo esto guardao en una base de datos, una vez se asigne un microbit, y después dicho microbit a que mesa está asociado
y que se refleje en la API del mostrador.

- Se localiza el microbit una vez este en una mesa/estación fija, interconectada con el resto de mesas 
hasta el mostrador (están conectdas a un microbit cada una para estar conectadas entre sí => red mesh).
Mostrador conectado a un microbit que recibe las señales de localización de sensores en mesa.

- Cuando este el pedido hecho, mandar ping a microbit específico del pedido para que vibre y avise al cliente de la mesa
de que está de camino el pedido. Una vez que llega el pedido, el camarero se lo lleva al mostrador.

- Una vez el pedido ya está en la mesa correspondiente, el camarero puede desasociar el microbit a ese pedido en el mostrador de vuelta,
(o con un botón de reseteo).

- Un cliente puede ponerse de primeras en una mesa en la que se asocia el micro:bit, pero después se puede cambiar a otra y asociarse a esa.
Por lo que se tendría que desasociar de la anterior.

- DTW: Dynamic Time Warping para ver en que mesa (que tiene otro micro:bit) esta el micro:bit que lleva el cliente => con vibraciones.

- Programación del microbit en microPython -> toda la funcionalidad de cada dispositivo.

## Presupuesto del proyecto:




