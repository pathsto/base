# Contestá una objeción y elegí tu hallazgo (130 min)

**Ayuda permitida: sin ayuda para ubicar, contestar y elegir.** Para entender el inglés podés usar la tabla de abajo, un diccionario o un traductor. No hace falta otra persona ni un asistente.

**Dónde cortar:** si venís de leer los tres bloques, este es un buen momento para dejar y seguir otro día. Adentro de la práctica, el mejor corte es al final de la parte 2. Si necesitás otro descanso, cortá al terminar la práctica, antes del error plantado.

Vas a contestar objeciones con la cronología del informe [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si la página no abre o cambió, usá la [copia del 22 de junio de 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si tampoco abre, usá el resumen del final y anotá que no viste la página.

| En el informe | Qué quiere decir |
|---|---|
| *outage* | Un corte del servicio. |
| *data center*, *location* | Un lugar con computadoras que atienden pedidos. |
| *deploy*, *rollout* | Poner un cambio en funcionamiento, de a un lugar por vez. |
| *MCP* | El nombre interno de los 19 *data centers* con el diseño nuevo. |
| *offline* | Fuera de línea: no se puede llegar a ese lugar. |
| *router* | Un equipo que decide por dónde va el tráfico. |
| *revert* | Deshacer un cambio. |
| *Incident closed* | Dieron el incidente por cerrado. |

## 1. Tres objeciones para empezar (45 min)

Estas tres fichas las escribimos para la clase. Hablan de lo que dice la empresa, y puede haber alguna que no aguante.

| Renglón | Ficha 1 | Ficha 2 | Ficha 3 |
|---|---|---|---|
| Afirmación | Según la empresa, el corte empezó cuando el cambio llegó a los *data centers* del diseño nuevo, a las 06:27 UTC. | Según la empresa, el corte dejó sin servicio a quienes usan Cloudflare en todo el mundo. | Según la empresa, el corte terminó a las 08:00 UTC. |
| Fuente | Informe, cronología, 06:27. | Informe, introducción y lista de ciudades. | Informe, cronología, 08:00. |
| Pasaje | «The rollout reached the MCP-enabled locations» | «affected traffic in 19 of our data centers» | «Incident closed.» |
| Veredicto | Se sostiene. | Se sostiene. | Se sostiene. |
| Por qué | A esa hora, el cambio llega a esos lugares y empieza el incidente. | Hay ciudades de América, Europa, Asia y Oceanía. | A esa hora dan el incidente por cerrado. |
| Hasta dónde llega | No muestra qué pasó dentro de los equipos. | No dice cuántas personas fueron. | No dice cuándo volvió cada lugar. |

Alguien las leyó y objetó, una por ficha. Es un personaje **ficticio**:

- **A la 1:** «El cambio ya estaba puesto a las 03:56. Es falso que llegó a las 06:27.»
- **A la 2:** «Ah, claro, “todo el mundo”. Nombrás cuatro continentes y listo, como si no hubiera nada más.»
- **A la 3:** «Cerrar un incidente puede ser un trámite. Con esa línea no sé si a las 07:59 seguía fallando.»

Hacé esto con cada una, **15 minutos por ficha** como mucho:

1. Escribí la objeción en su versión más fuerte. Si ya lo está, copiala.
2. Escribí cuál es el dato de la ficha. Anotá a qué apunta la objeción: la premisa, la prueba o el paso. Decí qué se cae si tiene razón.
3. **Antes de abrir el informe**, anotá qué esperás encontrar y qué vas a terminar haciendo: mostrar un dato, acotar o reconocer.
4. Buscá en «Incident timeline and impact». Mirá también las líneas de antes y de después de la hora que nombra la ficha. Si no alcanza, leé los dos primeros párrafos de «Introduction».
5. Copiá la hora y el pasaje que usás, en diez palabras o menos.
6. Escribí la respuesta en una o dos oraciones. Si la ficha cambia, escribila de nuevo.
7. Suponé que tu respuesta es cierta. ¿La objeción sigue igual de fuerte? Si sigue, corregí.

Compará con lo que esperabas. Si no coincide, no quiere decir que hayas pensado mal: escribí qué dabas por hecho y qué línea te hizo cambiar.

**Para retomar:** guardá las tres respuestas y lo que esperabas.

## 2. Una objeción a tu ficha (40 min)

Tomá tus tres fichas de la clase 14. Si no las tenés, usá estas, que están completas:

| Renglón | Ficha A | Ficha B | Ficha C |
|---|---|---|---|
| Afirmación | El corte empezó cerca de las 06:27 UTC. | El corte afectó al 50 % de los pedidos que atiende Cloudflare. | Según la empresa, deshacer el cambio llevó 44 minutos. |
| Fuente | [Medición de Kentik](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), otra empresa, con datos de las redes que observa. | Informe, debajo de la cronología. | Informe, cronología, 06:58 y 07:42. |
| Pasaje | «Beginning at 6:29 UTC» | «impacted 50% of total requests» | «Work begins to revert»; «last of the reverts has been completed» |
| Veredicto | Se sostiene, con dos minutos de diferencia. | No se pudo decidir. Según la empresa, fue el 50 %. | Se sostiene. |
| Por qué | Ubica el comienzo dos minutos después que el informe, y lo midió por su lado. Antes de buscar anoté que aceptaba unos minutos de diferencia. | El número lo da la empresa. No encontré la cuenta. | De 06:58 a 07:42 hay 44 minutos. |
| Hasta dónde llega | El minuto exacto lo da solo la empresa. No muestra cada *data center*. | No dice si es el peor momento o un promedio. | Las horas son de la empresa y no traen segundos. |

1. Elegí la ficha que más te gustaría contar. Escribí su premisa, su prueba y su paso, un renglón para cada uno.
2. Escribí tres objeciones, una para cada lugar. Estas preguntas ayudan:

| Lugar | Preguntas para objetarte |
|---|---|
| La premisa | ¿Alguna otra línea da otra hora o cuenta otra cosa? |
| La prueba | ¿Quién lo dice? ¿Qué midió? ¿Cómo lo supo? |
| El paso | Si el dato es cierto, ¿qué otra cosa podría haber pasado? ¿Habla de lo mismo que mi frase? ¿Dije más de lo que muestra? |

3. Quedate con la que haría caer más cosas si fuera cierta. Contestala con los siete pasos de la parte 1.
4. Para las otras dos fichas, escribí en un renglón la objeción más fuerte que se te ocurra y qué harías: mostrar, acotar, reconocer o seguir buscando.

**Si preferís que te objete otra persona**, dale la ficha y preguntale: «¿Qué no te convence?». Escuchá sin defenderte, escribí lo que dijo en su versión más fuerte y preguntale si es eso. Si no tenés con quién, no te falta nada: seguí con las tuyas.

**Si la cronología no trae nada sobre tu objeción**, volvé a la fuente de la ficha. Si a los diez minutos no apareció, escribí «no lo puedo contestar todavía», decí dónde buscaste, y acotá o cambiá el veredicto. Con eso la parte está completa.

**Para retomar:** guardá la objeción, la respuesta y la ficha como quedó.

## 3. Un caso nuevo (20 min)

Caso **ficticio**. Un grupo de ciclistas contó cuánto se usa la ciclovía de una avenida. El lunes, el municipio decide si la deja o la saca. El informe dice:

> «(A) Por la ciclovía pasan 400 bicicletas por día. (B) La mayoría la usa para ir a trabajar.»

Lo que hicieron:

- Pusieron en el piso un sensor que suma uno cada vez que lo cruza una bicicleta. Estuvo de 6 a 22, un solo miércoles, sin lluvia.
- Contó 400 cruces: 150 entre las 7 y las 9, 140 entre las 17 y las 19, y 110 en el resto del día.
- Antes de instalarlo, lo cruzaron 50 veces. Marcó 50. Al sacarlo hicieron lo mismo, y volvió a marcar 50.

Llegaron tres mensajes:

1. **El dueño de un local, que quiere recuperar el estacionamiento:** «Ustedes cuentan lo que les conviene. El que va y vuelve les suma dos. ¡Qué van a ser 400 bicicletas!»
2. **Una ingeniera, que felicita al grupo:** «¡Hermoso trabajo! Una sola cosa: esos sensores suelen contar mal. Yo no confiaría en el número.»
3. **Una vecina:** «A esas horas también se va a estudiar.»

Contestá los tres mensajes. Después elegí un hallazgo para llevarle al municipio y escribí su límite.

## 4. Elegir tu hallazgo (15 min)

Volvé a tu dossier. Podés elegir entre tus tres fichas, como quedaron después de las objeciones. Si usaste las preparadas, elegí entre las A, B y C.

1. Completá la tabla:

| Hallazgo, en una oración | ¿Está sostenido? ¿Con qué? | ¿Quién decidiría distinto al saberlo? | Límite en una frase |
|---|---|---|---|

2. Elegí uno. En «quién», pensá en una persona concreta. Por ejemplo, alguien que coordina los cambios en una red, o alguien que decide si su comercio depende de una sola empresa.
3. Escribí por qué ese y no otro. Si ninguno cumple con los tres criterios, acotá el que esté más cerca.

No hay un único hallazgo correcto. Guardalo con su fuente, el pasaje, la objeción y tu respuesta: es lo que vas a usar en Escritura.

## 5. Contrastar (10 min)

En el sitio, pegá las respuestas de la parte 1, tu objeción con su respuesta, el caso de la ciclovía y tu hallazgo. Antes de abrir la resolución, anotá de qué respuesta estás menos seguro o segura y por qué. Después compará.

## Si una página no abre

Resumen de la introducción y la cronología del informe, con palabras nuestras. Las horas son UTC.

| Hora | Qué cuenta el informe |
|---|---|
| 03:56 | Ponen el cambio en el primer lugar. No afecta a ninguno, porque ahí usan el diseño anterior. |
| 06:17 | El cambio llega a los lugares con más actividad, menos a los del diseño nuevo. |
| 06:27 | Llega a los del diseño nuevo. Empieza el incidente y esos 19 quedan fuera de línea en poco tiempo. |
| 06:32 | Declaran un incidente interno. |
| 06:51 | Hacen un primer cambio en un *router* para verificar la causa. |
| 06:58 | Encuentran y entienden la causa. Empiezan a deshacer el cambio. |
| 07:42 | Terminan de deshacer el último. Se demoró porque unas personas deshacían lo que otras habían arreglado, y el problema reaparecía por momentos. |
| 08:00 | Cierran el incidente. |

La introducción agrega que a las 06:58 volvió el primer *data center*, que a las 07:42 ya funcionaban todos y que en otros lugares Cloudflare siguió andando con normalidad.

**Kentik** ([copia](https://web.archive.org/web/20230131112123/https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/)) cuenta un corte parcial desde las 06:29, de unos 30 minutos. El volumen de tráfico hacia Cloudflare cayó un 52 % y empezó a volver a las 07:01. Cita un aviso de la página de estado de Cloudflare sobre ese incidente.

> **Fuente:** el [informe](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) es de Tom Strickx y Jeremy Hartman, Cloudflare; la [medición](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), de Doug Madory, Kentik. Ninguno tiene licencia abierta: se enlazan, se citan frases breves y se cuentan con palabras propias. Las fichas, las objeciones, el caso de la ciclovía y las consignas son propios. Ni la empresa ni Kentik recibieron estas objeciones.
