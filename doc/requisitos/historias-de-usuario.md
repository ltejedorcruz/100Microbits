#### [HU-01] Ver estado de ocupación de las mesas en tiempo real

**Como un** camarero de sala
**Para que** pueda saber rápidamente qué mesas están libres, ocupadas o esperando atención sin tener que recorrer el salón
**Quiero** que la aplicación de mostrador muestre un plano con las mesas y su estado actualizado a partir de los mensajes de las balizas micro:bit

**Criterios de aceptación:**

1. **Dado** que los micro:bit de las mesas están encendidos y asociados a su mesa, **cuando** una mesa pasa de “libre” a “ocupada” (por ejemplo al pulsar el botón A en el micro:bit de esa mesa), **entonces** el estado de esa mesa en la aplicación de mostrador se actualiza en **≤ 3 segundos**.
2. **Dado** que un micro:bit pierde alimentación o se reinicia, **cuando** transcurren **≤ 10 segundos sin recibir mensajes** de esa mesa, **entonces** la aplicación marca la mesa con un estado de “desconectada” o similar.
3. **Dado** que todos los micro:bit emiten en el grupo de radio configurado para el restaurante, **cuando** se reciben mensajes de mesas distintas, **entonces** la aplicación muestra correctamente cada mesa con su identificador y evita confusiones (no se mezcla el estado de dos mesas diferentes).
---

#### [HU-02] Asociar una baliza micro:bit a una mesa del restaurante

**Como un** técnico o responsable del restaurante
**Para que** pueda instalar o sustituir balizas micro:bit sin reconfigurar todo el sistema
**Quiero** poder asociar cada micro:bit a una mesa concreta mediante un identificador simple (p.ej. un código enviado por radio o serie) y que esta asociación quede registrada en el servidor

**Criterios de aceptación:**

1. **Dado** un micro:bit nuevo o reseteado, **cuando** el técnico pulsa una combinación definida (por ejemplo botón A+B durante 3 segundos), **entonces** el micro:bit entra en modo “asociación” y muestra un icono específico en el display (por ejemplo una llave).
2. **Dado** que el micro:bit está en modo “asociación”, **cuando** el técnico introduce el número de mesa en la aplicación de mostrador y confirma, **entonces** el servidor guarda el vínculo “ID micro:bit ↔ número de mesa” y lo devuelve al micro:bit (por radio o serie), que muestra el número de mesa en el display en ≤ 5 segundos.
3. **Dado** que un micro:bit ya está asociado a una mesa, **cuando** se repite el proceso de asociación, **entonces** la nueva asociación sustituye a la anterior y el histórico registra el cambio (fecha/hora de reasignación).

---

#### [HU-03] Avisar al camarero desde la mesa con el botón del micro:bit

**Como un** cliente sentado en una mesa
**Para que** pueda pedir atención del camarero sin tener que levantar la mano ni llamar a gritos
**Quiero** poder pulsar un botón en el micro:bit de mi mesa para enviar una llamada al mostrador y que el camarero reciba una notificación clara

**Criterios de aceptación:**

1. **Dado** que la baliza micro:bit de una mesa está asociada y en funcionamiento, **cuando** el cliente pulsa el botón B, **entonces** el micro:bit envía un mensaje por radio con su identificador y cambia el patrón de LEDs a un icono de “campana” hasta que llegue confirmación del servidor.
2. **Dado** que el mensaje se ha recibido correctamente en el mostrador, **cuando** se procese la llamada, **entonces** la aplicación muestra en una lista o mapa: número de mesa, hora de la llamada y estado “pendiente”, con un tiempo de llegada del mensaje **≤ 3 segundos** desde la pulsación.
3. **Dado** que el camarero marca la llamada como “atendida” en el mostrador, **cuando** el servidor envía la confirmación al micro:bit, **entonces** en **≤ 3 segundos** el micro:bit vuelve a su icono normal (p.ej. cara feliz) y, opcionalmente, parpadea una vez indicando que la llamada ha sido aceptada.

---

#### [HU-04] Registrar histórico de ocupación de mesas en la base de datos

**Como un** gerente del restaurante
**Para que** pueda analizar qué mesas se usan más, en qué franjas horarias y cuánto tiempo están ocupadas
**Quiero** que el sistema guarde en la base de datos los intervalos de ocupación de cada mesa a partir de los eventos enviados por las balizas micro:bit

**Criterios de aceptación:**

1. **Dado** que una mesa pasa de libre a ocupada (evento enviado desde el micro:bit o desde la app de mostrador), **cuando** se registra el cambio de estado, **entonces** se crea un registro en la base de datos con: mesa, hora de inicio, origen del evento (micro:bit/app) y estado “abierto”.
2. **Dado** que la misma mesa pasa de ocupada a libre, **cuando** se registra este nuevo evento, **entonces** el sistema completa el registro anterior con la hora de fin y calcula la duración de la ocupación (en minutos) sin errores mayores de 1 segundo en la marca de tiempo.
3. **Dado** que han pasado 24 horas, **cuando** el gerente consulta el informe de ocupación del día anterior, **entonces** puede ver para cada mesa: número de usos, tiempo total ocupado y porcentaje de tiempo respecto al horario de apertura.

---
