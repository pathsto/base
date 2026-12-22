# Una resolución para comparar

Tus palabras pueden ser otras. Tienen que coincidir las horas, dónde está cada una y las razones.

## La tabla

| Hora UTC | Qué pasó | Dónde lo dice | Qué no dice |
|---|---|---|---|
| 03:56 | Ponen el cambio en el primer lugar. No afecta a ninguno, porque ahí usan el diseño anterior. | Cronología | Cuántos lugares lo recibieron después, uno por uno. |
| 06:17 | El cambio llega a los lugares con más actividad, menos los MCP. | Cronología | Si alguien revisó algo antes de seguir. |
| 06:27 | El cambio llega a los *spines* de los MCP. Empieza el incidente y los 19 quedan desconectados en poco tiempo. | Cronología. La introducción también pone ahí el inicio. | Si los 19 cayeron en el mismo minuto. |
| 06:32 | Declaran un incidente interno. | Cronología | Cuándo lo notaron. |
| 06:43 | Publican el primer aviso. Dice que el incidente se declaró a las 06:34, aproximadamente. | Página de estado | Cuándo empezó el corte. |
| 06:51 | Hacen un primer cambio en un *router* para verificar la causa. | Cronología | Qué efecto tuvo. |
| 06:57 | Publican que identificaron el problema y que están aplicando un arreglo. | Página de estado | A qué hora lo identificaron. |
| 06:58 | Encuentran y entienden la causa. Empiezan a deshacer el cambio. | Cronología | Si algún centro ya había vuelto. |
| 06:58 | Vuelve el primer centro de datos. | Introducción | Cuál fue y qué lo hizo volver. |
| Sin hora | El problema reaparece por momentos, porque unas personas deshacen lo que otras ya habían arreglado. | Cronología, en la entrada de las 07:42 | Cuántas veces y dónde. Va entre las 06:58 y las 07:42. |
| 07:20 | Publican que aplicaron un arreglo y que están mirando los resultados. | Página de estado | Si el arreglo ya estaba en todos los lugares. |
| 07:42 | Terminan de deshacer el último cambio. | Cronología | Cuándo volvió cada centro. |
| 07:42, a más tardar | Todos los centros funcionan bien. | Introducción | El minuto exacto: *by 07:42* quiere decir que a esa hora ya estaba. |
| 07:51 | Publican que siguen mirando los resultados. | Página de estado | Si todavía veían fallas. |
| 08:00 | Cierran el incidente. | Cronología | Por qué a esa hora. |
| 08:06 | Publican que está resuelto. | Página de estado | Cuándo se resolvió. |

Otro hecho sin hora que podías elegir: costó más llegar a los equipos afectados y usaron procedimientos de respaldo. Va después de las 06:27.

**Sobre todas las filas.** El informe no dice si cada hora salió de un registro o si alguien la anotó. En la página de estado sabemos algo más: es la hora de cada publicación. Las dos fuentes son de la misma empresa.

**La predicción.** De las tres horas de la introducción, las tres están en la lista. Las 06:27 cuentan lo mismo. Las 07:42 cuentan hechos distintos que encajan bien: terminan el último arreglo y, a esa hora, ya anda todo. Las 06:58 cuentan hechos distintos y no se explica cómo encajan.

## Dos horas cercanas

- **06:32 y 06:34.** Hablan del mismo hecho, la declaración del incidente. La página dice «aproximadamente», así que una diferencia de dos minutos no alcanza para decir que se contradicen.
- **08:00 y 08:06.** Son dos hechos: cerrar el incidente y publicarlo. No hay nada que resolver.

También podías elegir 06:57 y 06:58. Una es la hora de publicar que ya sabían cuál era el problema. La otra es la hora en que dieron por entendida la causa. Los [datos de la página](https://www.cloudflarestatus.com/api/v2/incidents/xvs51y9qs9dj.json) guardan los segundos: el aviso salió a las 06:57:57. Vista así, la diferencia puede ser de pocos segundos.

## Las 06:58

**Qué dice cada una.** La introducción dice que volvió el primer centro. La cronología dice que encontraron la causa y empezaron a deshacer el cambio. El aviso de las 06:57 está más cerca de la cronología y no menciona ningún centro.

**Cómo podrían ser ciertas las dos.**

- Empezaron a deshacer el cambio y el primer centro volvió en ese mismo minuto. Sin segundos, las dos cosas entran en las 06:58.
- El cambio de las 06:51, hecho para verificar la causa, ayudó a que un centro volviera, y recién después empezaron con los demás. El informe no lo dice.

También puede ser que una de las dos horas esté redondeada o mal puesta. **Con lo que hay no se puede elegir**, y no alcanza para decir que el informe tiene un error.

**Qué lo resolvería.** El tráfico de cada centro, minuto a minuto, entre las 06:50 y las 07:05, junto con el registro de qué se deshizo en cada equipo.

**El gráfico.** Los pedidos totales caen poco después de las 06:27, quedan bajos y empiezan a subir cerca de las 07:00. No contradice ninguna de las dos frases. Tampoco decide, porque suma todos los centros: no se ve cuál volvió ni por qué. Además, la hora se lee a ojo.

## Las seis frases

1. **La contradice.** A las 03:56 el cambio no afectó a nadie. El incidente empezó a las 06:27.
2. **La sostiene.** De 06:27 a 07:42 hay 75 minutos.
3. **No alcanza.** A las 06:32 declararon el incidente. Pudieron notarlo antes y tardar un poco en declararlo. Si las 06:27 y las 06:32 están bien, tardaron unos cinco minutos como mucho. Sin segundos, no se puede ser más exacto.
4. **La contradice.** Es el hecho sin hora: el problema reapareció por momentos. Si lo dejaste afuera de la tabla, esta frase te habrá parecido cierta o dudosa.
5. **No alcanza.** El aviso de las 07:20 dice que aplicaron un arreglo, sin decir en cuántos lugares. A las 07:42 terminaron de deshacer el último cambio, y la introducción dice que, como muy tarde a esa hora, todos funcionaban. Ninguna fila dice cuándo volvió cada uno, así que no se sabe si a las 07:20 faltaba alguno. Si pusiste «la contradice» porque a las 07:20 todavía faltaba deshacer algo, probá este caso: a esa hora andaban los 19, después alguien deshizo un arreglo, un centro volvió a fallar y lo resolvieron a las 07:42. Ninguna fila cambia.
6. **No alcanza.** El orden es el que tendría que haber si el cambio fue la causa. Para sostenerla, el informe explica aparte cómo el cambio dejó sin conexión a esos lugares. Esa explicación hace el trabajo que la hora sola no puede hacer.

## La pileta Los Ceibos (caso ficticio)

| Hora corregida | Hecho | Fuente |
|---|---|---|
| 08:58 | Se detiene la bomba. | Tablero: 09:10 menos 12 minutos |
| «A eso de las 9» | El agua se pone turbia. | Cuaderno, escrito al final del turno |
| 09:05 | El encargado avisa que la bomba está parada. | Mensaje, teléfono en hora |

- **«Avisamos antes de que la bomba se detuviera».** La cronología la contradice. El aviso salió siete minutos después. Sin mirar el papel pegado, las 09:05 parecen anteriores a las 09:10. El propio mensaje también da una pista: dice que la bomba ya está parada.
- **«El agua turbia fue la causa».** No alcanza. Para ser la causa tendría que haber venido antes, y no lo sabemos. El cuaderno dice que fue antes, pero se escribió horas después y con una hora aproximada. «A eso de las 9» puede ser antes o después de las 08:58. Aunque hubiera sido antes, faltaría mostrar cómo detuvo la bomba.

Ayudaría una foto del agua con su hora, y revisar la bomba.

> **Fuente:** los datos del corte salen de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, y de los [avisos de Cloudflare Status](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). Ninguno tiene licencia abierta. Se cuentan con palabras propias. Las maneras de hacer encajar las 06:58 son de esta clase, no del informe.
