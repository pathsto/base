# Casos para validarte Cómo funcionan los modelos de IA

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases del tramo.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**. Podés usar papel, calculadora y la [tabla de sorpresas](../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.md) de la clase 5. No hace falta programar. Escribí las cuentas, no solo los resultados, y guardá todo. Contestá en orden, de a una, y no cambies una respuesta después de leer la pregunta siguiente.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** Leé primero solo el dato nuevo, que abre «Para comparar», y escribí si acertaste y por qué. Después leé el resto y marcá la [lista](lista.md) con tu frase o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Pide lo mismo con otro modelo: no esperes las mismas respuestas.

<!-- con-niveles
**Si hacés solo lo esencial, usá el caso A y su variante, A2.** B y B2 piden también clases para profundizar: son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 5, 14 y 15, con los mismos cinco criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

Cada caso trae cinco preguntas, una por criterio. La quinta tiene dos tiempos: primero decidís y predecís, y después, en «Para comparar», mirás el dato y comprobás.

Algunas preguntas citan una frase de otra persona. A veces se sostiene y a veces no: decidilo con tu cuenta.

**Si te trabás**, dejalo en blanco, anotá dónde te trabaste y seguí. Las cinco preguntas se pueden responder por separado. Lo que quede en blanco se marca «todavía no».

Reservá entre 75 y 100 minutos para responder y entre 30 y 45 minutos más para comparar y marcar. Podés cortar después de la pregunta 3. Es una estimación que todavía nadie probó: si tardás más, seguí, porque no se evalúa el tiempo.

**Tu respuesta puede ser distinta de la que está escrita.** Sobre todo en la pregunta 4: vale cualquier causa que explique lo que se vio con los datos del caso, y cualquier prueba que dé un resultado con una causa y otro con la otra. **No puede faltar** marca lo que tu respuesta tiene que mostrar, con tus palabras.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste. Todavía no lo probamos en ningún asistente.

**Reglas para los cuatro casos**

- Cada palabra es un token. `<fin>` marca dónde termina un texto y también se predice.
- Con «la más probable», si hay empate gana la opción que está primera en la fila.
- En un sorteo sale la primera opción cuya suma acumulada sea **mayor** que el número, en el orden de la fila.
- La ventana es lo máximo que entra. El límite del pedido es la ventana menos lo reservado para la respuesta.
- Un «extra» es una cantidad que se suma a la cuenta de cada token del vocabulario, haya aparecido o no.
- Para controlar una fila, sumá sus probabilidades: tienen que dar 1, salvo redondeo.
- Redondeá las probabilidades a 3 decimales. Una diferencia chica en el último, o en el valor de la tabla de sorpresas, vale.

---

## Caso A · El cartel del parque

Un parque de montaña tiene dos senderos. Un cartel escribe el aviso del día con una tabla de pares: para elegir cada palabra mira solo la última. El texto siempre empieza con `sendero` y el modelo escribe lo que sigue. Se armó con 13 avisos viejos, todos ciertos el día que se escribieron:

| Actual | Siguiente y cuántas veces |
|---|---|
| `sendero` | `norte` 6, `sur` 7 |
| `norte` | `abre` 5, `cierra` 1 |
| `sur` | `abre` 3, `cierra` 4 |
| `abre` | `salvo` 5, `<fin>` 3 |
| `cierra` | `<fin>` 5 |
| `salvo` | `feriados` 5 |
| `feriados` | `<fin>` 5 |

El vocabulario tiene 8 tokens: los siete de la primera columna y `<fin>`.

1. **La predicción.** Calculá las probabilidades de las filas `sendero`, `norte`, `sur` y `abre`. ¿Qué aviso escribe el cartel si elige siempre la más probable? ¿Y si sortea con 0,47, 0,20 y 0,75, un número por elección? ¿Cada cuánto escribe exactamente `norte abre` y después `<fin>`, si sortea?
2. **El error.** Este aviso no estaba en el texto: `sendero norte cierra salvo feriados <fin>`. Con un extra de 0,5, calculá la sorpresa promedio de los cinco tokens que siguen a `sendero`. ¿El modelo predijo este aviso mejor o peor que repartir parejo entre los 8 tokens?
3. **El contexto.** El programa le manda al modelo un solo texto, en este orden: una instrucción de 6 tokens, un mensaje de 9 que dice que hoy es feriado, otro de 14, otro de 11 y, al final, `sendero`. La ventana es de 36 tokens y se reservan 2 para la respuesta. Si no entra todo, el programa saca mensajes enteros desde el más viejo, pero nunca la instrucción ni `sendero`. ¿Qué recibe el modelo? Alguien dice: «Con una ventana de 50 entra todo. Aun así, la probabilidad de que el aviso empiece con `norte` queda igual». Decidí si es así.
4. **La causa.** Hoy es feriado y el cartel, que sortea, escribió `norte abre`. Es falso: según la hoja oficial, el norte abre salvo feriados. El programa corta la respuesta a las 2 palabras, sin ninguna marca. El registro guarda la semilla de cada aviso, pero no por qué terminó. Proponé una causa con los datos a la vista, otra que explique lo mismo, y una prueba que las distinga. Decí qué esperás con cada una.
5. **La decisión y el cambio.** Se miraron 50 avisos del cartel:

    | | El sendero estaba abierto (30) | Estaba cerrado (20) |
    |---|---|---|
    | El cartel dijo que abría | 26 | 8 |
    | El cartel dijo que cerraba | 4 | 12 |

    Para el parque, anunciar abierto un sendero cerrado hace 5 puntos de daño. Anunciar cerrado uno abierto hace 1. ¿Dejarías que el cartel escriba solo, o preferís que diga siempre que cierra? Decidí con las cuentas y decí qué te haría cambiar. Con temperatura 1, las probabilidades quedan como están. Con 1/2, se eleva cada una al cuadrado y se divide por la suma de los cuadrados de su fila. Después predecí: si se sortea con temperatura 1/2 y sin cortar la respuesta, ¿`norte abre` seguido de `<fin>` sale más seguido, menos o igual que con temperatura 1? Escribí la predicción, con su motivo y un número aproximado, antes de leer «Para comparar».

### Para comparar (A)

**Dato de la temperatura.** Se corrió el modelo 1000 veces con cada temperatura, sin cortar la respuesta. Con temperatura 1 escribió `norte abre` y `<fin>` 166 veces. Con 1/2 y los mismos números de sorteo, 121. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato. Con 1000 avisos, es común alejarse unos 10 de lo esperado, y a veces pasa de 20.

- **La predicción.** `sendero`: `norte` 6/13 = 0,462 y `sur` 7/13 = 0,538. `norte`: `abre` 5/6 = 0,833 y `cierra` 0,167. `sur`: `abre` 3/7 = 0,429 y `cierra` 0,571. `abre`: `salvo` 5/8 = 0,625 y `<fin>` 0,375.
  - Con la más probable escribe `sur cierra`. Con el sorteo: 0,462 no es mayor que 0,47, así que sale `sur`; 0,429 es mayor que 0,20, y sale `abre`; 0,625 no es mayor que 0,75, y sale `<fin>`. Escribe `sur abre`.
  - `norte abre` y `<fin>`: 6/13 × 5/6 × 3/8 = 15/104, cerca de 0,144. Unas 14 de cada 100 veces.
  - **No puede faltar:** las cuentas divididas por el total de su fila, la opción más alta de cada fila y las sumas del sorteo. Para «cada cuánto», multiplicar las tres.
  - **Para destacado:** por ejemplo, que `sur` sea lo más probable no dice que hoy cierre el sur. Eso está en la hoja oficial.
- **El error.** Con el extra, cada fila suma 8 × 0,5 = 4 a su total.

    | Siguió | Probabilidad | Sorpresa |
    |---|---|---|
    | `norte` | 6,5 / 17 = 0,382 | 1,40 |
    | `cierra` | 1,5 / 10 = 0,150 | 2,74 |
    | `salvo` | 0,5 / 9 = 0,056 | 4,16 |
    | `feriados` | 5,5 / 9 = 0,611 | 0,71 |
    | `<fin>` | 5,5 / 9 = 0,611 | 0,71 |

  - Suman 9,72 y el promedio es 1,94 bits. Repartir parejo entre 8 da 3 bits en cada uno. El modelo lo predijo mejor.
  - **No puede faltar:** el extra sumado también al total, los cinco tokens medidos (con el que nunca se había visto después de `cierra`) y la comparación con 3 bits.
  - **Para destacado:** `salvo` después de `cierra` se lleva más del 40 % de la suma. Saltearlo dejaría 1,39 y escondería lo que el modelo predijo peor.
- **El contexto.** Son 6 + 9 + 14 + 11 + 1 = 41 tokens y el límite es 36 − 2 = 34. Sale el mensaje del feriado, que es el más viejo: quedan 32. El modelo recibe la instrucción, los mensajes de 14 y de 11, y `sendero`.
  - Es así. Con 50 el límite es 48 y los 41 entran, también el mensaje del feriado. Pero este modelo mira solo la última palabra, que es `sendero` en los dos casos: `norte` sigue en 6/13. El feriado entra en el texto y no entra en la cuenta.
  - **No puede faltar:** el límite con la reserva restada, qué mensaje sale y que la tabla de pares usa solo la última palabra.
  - **Para destacado:** por ejemplo, para que el feriado cambiara el aviso haría falta un modelo que use más palabras del contexto, entrenado con avisos que nombren los feriados. Aun así habría que probar si lo usa.
- **La causa.** Dos posibles:
  - **El corte.** Después de `abre` venía `salvo feriados`, y el límite de 2 palabras lo dejó afuera. La fila `abre` lo apoya: `salvo` tiene 0,625.
  - **El final.** El modelo iba a terminar ahí aunque no hubiera límite, porque en el sorteo le tocaba `<fin>`, que tiene 0,375. Ese `<fin>` puede venir de los avisos del sur: la fila `abre` los junta con los del norte, y la tabla no guarda cuál era cuál.
  - **Una prueba:** repetir ese aviso con la misma semilla y un límite de 4 palabras. Con la primera causa escribe `norte abre salvo feriados`. Con la segunda, otra vez `norte abre`.
  - **Pruebas que no las separan:** repetirlo con el límite en 2 da `norte abre` con las dos. Subir el límite y elegir siempre la más probable a partir de `norte abre` da `salvo feriados` con las dos.
  - También valen otras causas, como que alguien haya cargado a mano el aviso, si tu prueba da otro resultado con ella.
  - **No puede faltar:** dos causas que expliquen el mismo `norte abre`, el dato que apoya la tuya y una prueba con un resultado distinto escrito para cada una. «Le erró» o «no entendió que era feriado» no nombran ninguna cuenta.
  - **Para destacado:** por ejemplo, el arreglo cambia según la causa. Subir el límite no evita un `<fin>` sorteado, y cambiar la tabla no evita el corte.
- **La decisión y el cambio.** El cartel acierta 38 de 50; decir siempre «cierra» acierta 20. Pero el daño es al revés: 8 × 5 + 4 × 1 = 44 contra 30 × 1 = 30. Con estos daños, dejarlo solo es peor que el cartel fijo.
  - Otra decisión también vale si sale de las cuentas. Por ejemplo, que una persona revise cada «abre» antes de publicarlo. Lo que la cambiaría: menos avisos de «abre» falsos, o un daño menor. Con 26 / 8 = 3,25 puntos en lugar de 5, los dos carteles hacen el mismo daño.
  - Predicción: menos seguido. Con temperatura 1/2 se elevan las cuentas al cuadrado y se vuelve a dividir: `norte` 0,424, `abre` 0,962 y `<fin>` 0,265. El producto baja de 0,144 a 0,108, una cuarta parte menos.
  - **No puede faltar:** los dos daños calculados, una decisión que los use, qué dato te haría cambiar, y la predicción con su motivo escrita antes del dato, aunque no haya acertado.
  - **Para destacado:** el dato no dice que una temperatura baja haga más cierto al cartel. Acá la rama falsa era la menos probable de su fila. Si fuera la más probable, saldría más seguido. Tampoco salen 144 y 108 justo: son sorteos. Con las dos temperaturas salió más de lo esperado, y no son dos sorpresas separadas: los números sorteados eran los mismos.

---

## Caso A2 · Variante (otro día)

Una maderera usa un modelo que completa la descripción de una madera. También es una tabla de pares, con un agregado: antes de contestar, el programa puede pegar la hoja del día, y el modelo **suma las cuentas de la hoja a las de su tabla**, solo para ese pedido. Después de `<fin>` no se cuenta nada, porque ahí empieza otro renglón.

La tabla del entrenamiento y la hoja de hoy son estas:

| Actual | Siguiente y cuántas veces |
|---|---|
| `madera` | `pino` 5, `roble` 4, `cedro` 1 |
| `pino` | `claro` 5 |
| `roble` | `oscuro` 3, `claro` 1 |
| `cedro` | `rojizo` 1 |
| `claro` | `<fin>` 6 |
| `oscuro` | `<fin>` 3 |
| `rojizo` | `<fin>` 1 |

```text
madera cedro rojizo <fin>
madera cedro claro <fin>
madera cedro rojizo <fin>
madera cedro claro <fin>
madera cedro rojizo <fin>
```

El vocabulario tiene 8 tokens. Al sumar, las opciones quedan en el orden de la tabla y las nuevas van al final de su fila.

1. **La predicción.** El pedido es `madera`. Calculá las probabilidades de lo que sigue sin la hoja y con la hoja. En cada caso, ¿qué descripción sale si se elige siempre la más probable? ¿Y si se sortea con 0,35 y 0,70?
2. **El error.** Llegó una madera que no estaba en ningún texto: `madera cedro oscuro <fin>`. Con un extra de 1, calculá la sorpresa promedio de los tres tokens que siguen a `madera`, sin la hoja y con la hoja. ¿Con cuál la predijo mejor?
3. **El contexto.** El pedido completo es la hoja y, al final, `madera`. La ventana es de 15 tokens y se reservan 2 para la respuesta. Si no entra todo, el programa saca tokens de a uno, desde el más viejo. ¿Qué renglones de la hoja recibe el modelo y qué descripción sale con la más probable? Alguien dice: «Pegar la hoja volvió a entrenar al modelo. Mañana, aunque no la peguemos, el cedro va a seguir contando igual que hoy». Decidí si es así.
4. **La causa.** Otra sucursal usa el mismo programa con otro texto de entrenamiento, que no está a mano. Para el pedido `madera pino`, eligiendo la más probable, el modelo escribió `oscuro`. Es falso: en el muestrario, el pino es claro. El registro guarda la fila `pino` ya sumada, `claro` 5 y `oscuro` 7, y dice que ese día se pegó una hoja, pero no guardó cuál. Proponé una causa y el dato que la apoya, otra que explique lo mismo, y una prueba que las distinga. Decí qué esperás con cada una.
5. **La decisión y el cambio.** El programa muestra la probabilidad del token que eligió. En 100 respuestas ya comprobadas pasó esto:

    | Probabilidad del elegido | Respuestas | Correctas |
    |---|---|---|
    | 0,8 o más | 30 | 27 |
    | desde 0,5 hasta menos de 0,8 | 40 | 26 |
    | menos de 0,5 | 30 | 12 |

    Una correcta suma 1, un error resta 2 y mandar a mirar el muestrario suma 0. ¿Desde qué probabilidad lo dejarías contestar? ¿Cambia tu decisión si un error resta 1? Decí qué otro dato te haría cambiar. Después predecí: si alguien pega la hoja de hoy **dos veces**, y todo entra en la ventana, ¿qué les pasa a la probabilidad de `cedro` después de `madera` y a la de `rojizo` después de `cedro`? Escribí la predicción con su motivo antes de leer «Para comparar».

### Para comparar (A2)

**Dato de la hoja repetida.** Con la hoja pegada dos veces, `cedro` pasó de 0,400 a 0,550 y `rojizo`, de 0,667 a 0,636. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato. Acá no hay sorteo: si no coincide, salvo redondeo, revisá tu cuenta.

- **La predicción.**

    | Fila | Sin la hoja | Con la hoja |
    |---|---|---|
    | `madera` | `pino` 0,5; `roble` 0,4; `cedro` 0,1 | `pino` 5/15 = 0,333; `roble` 4/15 = 0,267; `cedro` 6/15 = 0,4 |
    | `cedro` | `rojizo` 1 | `rojizo` 4/6 = 0,667; `claro` 2/6 = 0,333 |
    | `pino` | `claro` 1 | igual |
    | `roble` | `oscuro` 0,75; `claro` 0,25 | igual |

  - Con la más probable: `pino claro` sin la hoja y `cedro rojizo` con ella.
  - Con 0,35 y 0,70: sin la hoja, 0,5 es mayor que 0,35 y sale `pino`; después, `claro`. Con la hoja, 0,333 no alcanza y 0,6 sí: sale `roble`; después, 0,75 es mayor que 0,70 y sale `oscuro`.
  - **No puede faltar:** las cuentas sumadas antes de dividir, y las dos reglas en los dos casos.
  - **Para destacado:** por ejemplo, los mismos números de sorteo dieron otra descripción porque cambió la tabla, no la suerte.
- **El error.** Con el extra, cada fila suma 8 a su total.

    | Siguió | Sin la hoja | Sorpresa | Con la hoja | Sorpresa |
    |---|---|---|---|---|
    | `cedro` | 2 / 18 = 0,111 | 3,18 | 7 / 23 = 0,304 | 1,74 |
    | `oscuro` | 1 / 9 = 0,111 | 3,18 | 1 / 14 = 0,071 | 3,82 |
    | `<fin>` | 4 / 11 = 0,364 | 1,47 | 4 / 11 = 0,364 | 1,47 |

  - Sin la hoja, 7,83 / 3 = 2,61. Con la hoja, 7,03 / 3 = 2,34. La predijo mejor con la hoja.
  - **No puede faltar:** `oscuro` después de `cedro` medido, aunque nunca apareció; el mismo extra en los dos; y los dos promedios sobre los mismos tres tokens.
  - **Para destacado:** la hoja ayudó en `cedro` y empeoró en `oscuro`, porque agregó cuentas de otros colores. Tres tokens no alcanzan para decir que pegar la hoja siempre mejora.
- **El contexto.** El pedido mide 5 × 4 + 1 = 21 tokens y el límite es 15 − 2 = 13. Quedan los últimos 13: `madera` y los tres últimos renglones de la hoja, que son dos de `rojizo` y uno de `claro`.
  - Las filas quedan así: `madera` con `pino` 5, `roble` 4 y `cedro` 4; `cedro` con `rojizo` 3 y `claro` 1. La más probable vuelve a ser `pino claro`. Acá la ventana sí cambia la respuesta, aunque la última palabra sea la misma.
  - La afirmación no se sostiene. Las cuentas de la hoja se suman solo para ese pedido. Sin la hoja, `cedro` vuelve a 0,1. Entrenar de nuevo cambiaría la tabla guardada.
  - **No puede faltar:** los tres renglones que entran, las filas rehechas con ellos y la diferencia entre sumar para un pedido y cambiar la tabla guardada.
  - **Para destacado:** por ejemplo, qué ventana haría falta para que entre la hoja entera: 21 + 2 = 23.
- **La causa.** Dos posibles:
  - **La hoja.** Las cuentas de `oscuro` vinieron de la hoja pegada: traía mal ese dato o hablaba de otra cosa.
  - **El entrenamiento.** La tabla guardada ya tenía más `oscuro` que `claro` en la fila `pino`.
  - **Una prueba:** hacer el mismo pedido sin pegar ninguna hoja, con la más probable. Con la primera causa sale `claro`, porque quedan solo las cuentas del entrenamiento, y ahí `claro` iba adelante. Con la segunda sale `oscuro` otra vez.
  - **Pruebas que no las separan:** repetir el pedido con la misma hoja da `oscuro` con las dos. Pegar otra hoja, con tres renglones de `pino claro`, puede dar `claro` con las dos: si el 5 y el 7 venían del entrenamiento, quedaría 8 contra 7.
  - También vale buscar la hoja o el texto de entrenamiento y contar ahí, si decís qué número esperás con cada causa. Y puede haber un poco de cada una: la prueba dice si el entrenamiento solo alcanza para dar `oscuro`.
  - **No puede faltar:** dos causas que lleven a la misma fila de 5 y 7, el dato que apoya la tuya y una prueba con un resultado distinto escrito para cada una.
  - **Para destacado:** por ejemplo, que el sorteo queda descartado porque se eligió la más probable.
- **La decisión y el cambio.** Con un error que resta 2: contestar desde 0,8 suma 27 − 2 × 3 = 21; desde 0,5, 53 − 2 × 17 = 19; siempre, 65 − 2 × 35 = −5. Conviene desde 0,8, por poco. Con un error que resta 1 dan 24, 36 y 30: conviene desde 0,5.
  - Otra manera: mirar grupo por grupo. Con un descuento de 2 hay que acertar más de 2 de cada 3. El del medio acierta 65 %, un poco menos.
  - Otra decisión también vale si sale de estas cuentas y dice qué la cambiaría. Que 21 y 19 estén tan cerca es una buena razón para pedir más respuestas comprobadas.
  - Predicción: `cedro` sube y `rojizo` baja un poco. Las cuentas de la hoja se duplican y las del entrenamiento no. `madera` queda en 5, 4 y 11: 11/20 = 0,55. `cedro` queda en 7 y 4: 7/11 = 0,636. Cada fila se acerca a lo que dice la hoja sola, que tiene 3 `rojizo` de 5.
  - **No puede faltar:** los puntajes de las reglas que comparaste, con los dos descuentos, qué dato te haría cambiar, y las dos predicciones con su motivo, escritas antes del dato.
  - **Para destacado:** pegar dos veces lo mismo no agrega ningún dato sobre las maderas, y `cedro` cruza el 0,5. Una probabilidad más alta no quiere decir que haya más pruebas.

---

## Caso B · Los residuos del edificio

Un edificio tiene un asistente que contesta adónde va cada residuo. Las respuestas posibles son `verde`, `portería`, `azul` y `<fin>`: dos contenedores, la portería y el final del texto. Después de un mes de uso, el modelo se siguió entrenando con las respuestas que más votaron los vecinos. Se guardaron dos copias: la de **antes** y la **ajustada**, que es la que se usa hoy.

Es un modelo chico: una sola atención, sin posiciones ni capa de unidades. Los pesos se calculan con potencias de 2. Estas son las tablas de la copia ajustada para tres tokens. La query de `dónde`, que siempre va al final, es (1, 1).

| Token | Key | Value |
|---|---|---|
| `vidrio` | (1, 0) | (5, 0) |
| `roto` | (0, 1) | (0, 0) |
| `dónde` | (0, 0) | (0, 5) |

1. **La predicción.** Para `vidrio roto dónde`, la copia ajustada termina con estos puntajes, en este orden: `verde` 3, `portería` 1, `azul` 0 y `<fin>` −1. Calculá las probabilidades. ¿Qué sale con la más probable? ¿Y si se sortea con 0,80? ¿Y si se sortea con 0,80 y temperatura 2?
2. **El error.** Las dos copias se midieron en tres textos. Esta es la probabilidad que le daban a cada token que de verdad siguió:

    | Texto | Siguió | Antes | Ajustada |
    |---|---|---|---|
    | 1 | `azul` | 0,25 | 0,90 |
    | 1 | `<fin>` | 0,50 | 0,95 |
    | 2 | `portería` | 0,30 | 0,08 |
    | 2 | `<fin>` | 0,60 | 0,70 |
    | 3 | `verde` | 0,40 | 0,50 |
    | 3 | `<fin>` | 0,60 | 0,70 |

    El informe dice: «La ajustada promedia 0,98 bits y la de antes, 1,26. En textos que no vio, la ajustada predice mejor». Después se supo que el texto 1 estaba entre los ejemplos del ajuste. Rehacé la cuenta que corresponda y decidí si el informe se sostiene.
3. **El contexto.** Calculá los pesos de la atención y la suma de los values para `vidrio roto dónde` y para `vidrio dónde`. Alguien dice: «`roto` pesa tanto como `vidrio` y, aun así, la respuesta más probable es la misma con `roto` que sin él». Los puntajes salen de comparar esa suma con estas filas: `verde` (1, 1), `portería` (0, 1), `azul` (1, −2) y `<fin>` (0, −1). Decidí si tiene razón.
4. **La causa.** A «vidrio roto», la copia que se usa hoy contesta siempre `verde`. Es falso: el reglamento dice que el vidrio roto se lleva a la portería. Se sabe que en la votación de esa pregunta `verde` sacó 11 votos y `portería`, 4. También se sabe que el primer entrenamiento usó avisos de varios años y que la regla del vidrio roto cambió hace dos. Proponé una causa y el dato que la apoya, otra que explique lo mismo, y una prueba que las distinga. Decí qué esperás con cada una.
5. **La decisión y el cambio.** Las dos copias contestaron las mismas 60 preguntas, que ninguna había visto. Estos son los aciertos:

    | Preguntas sobre | Cantidad | Antes | Ajustada |
    |---|---|---|---|
    | cosas enteras | 40 | 24 | 36 |
    | cosas rotas | 20 | 16 | 8 |

    En el edificio, 7 de cada 10 consultas son por cosas rotas. ¿Qué copia usarías? Decidí con las cuentas y decí qué te haría cambiar. Después predecí: en 100 consultas nuevas del edificio, ¿cuántas va a acertar cada copia, más o menos? Escribí la predicción con su motivo antes de leer «Para comparar».

### Para comparar (B)

**Dato de las consultas nuevas.** En 100 consultas, 68 por cosas rotas y 32 por cosas enteras, la copia de antes acertó 75 y la ajustada, 57. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato.

- **La predicción.** Las potencias son 8, 2, 1 y 0,5, que suman 11,5. Las probabilidades son 0,696, 0,174, 0,087 y 0,043.
  - Con la más probable sale `verde`. Con 0,80, la suma de `verde` no alcanza y la de `portería`, 0,870, sí: sale `portería`.
  - Con temperatura 2, los puntajes se dividen por 2: 1,5, 0,5, 0 y −0,5. Las potencias son 2,828, 1,414, 1 y 0,707, y las probabilidades, 0,475, 0,238, 0,168 y 0,119. Las sumas son 0,475, 0,713 y 0,881: con 0,80 sale `azul`. También vale sacar la raíz cuadrada de cada probabilidad y volver a dividir.
  - **No puede faltar:** pasar los puntajes a potencias antes de dividir, y las sumas acumuladas en los dos sorteos.
  - **Para destacado:** por ejemplo, con temperatura 2 la más probable sigue siendo `verde`. Que en un sorteo salga `portería` no quiere decir que el modelo haya usado el reglamento.
- **El error.** El texto 1 no sirve como texto no visto para la ajustada, así que se saca para las dos.

    | Siguió | Antes | Ajustada |
    |---|---|---|
    | `portería` | 1,74 | 3,64 |
    | `<fin>` | 0,74 | 0,51 |
    | `verde` | 1,32 | 1,00 |
    | `<fin>` | 0,74 | 0,51 |
    | Promedio | 4,54 / 4 = 1,14 | 5,66 / 4 = 1,42 |

  - El informe no se sostiene. Sus dos promedios están bien calculados sobre los seis tokens, pero en los cuatro que ninguna vio predice mejor la de antes.
  - **No puede faltar:** sacar el texto 1 para las dos copias, dividir por 4 y comparar los dos promedios.
  - **Para destacado:** decide un solo token, `portería`. La ajustada le daba 0,08. En los otros tres le fue mejor, y con dos textos no se puede decir cuál predice mejor en general.
- **El contexto.**

    | Texto | Comparaciones | Pesos | Suma de los values |
    |---|---|---|---|
    | `vidrio roto dónde` | 1, 1 y 0 | 0,4, 0,4 y 0,2 | (2; 1) |
    | `vidrio dónde` | 1 y 0 | 0,667 y 0,333 | (3,333; 1,667) |

  - Tiene razón en las dos cosas. `roto` y `vidrio` pesan 0,4 cada uno. Pero el value de `roto` es (0, 0): recibe peso y no aporta nada a la suma. Los puntajes son 3, 1, 0 y −1 con `roto`, y 5, 1,667, 0 y −1,667 sin él. El orden es el mismo y en los dos casos gana `verde`.
  - `roto` sí cambia algo: achica lo que aportan los otros dos, y las probabilidades quedan más parejas (`verde` baja de 0,877 a 0,696). Pero no empuja hacia `portería` más que hacia otra.
  - **No puede faltar:** los tokens que entran en cada cuenta, los pesos y las sumas de los dos textos, y que el value de `roto` es cero. También sirve comparar qué respuesta gana con y sin `roto`.
  - **Para destacado:** por ejemplo, qué tendría que cambiar para que `roto` empujara hacia `portería`: su value. Con (−10, 0), la suma pasa a (−2; 1), `verde` queda en −1 y gana `portería`, con 1.
- **La causa.** Dos posibles:
  - **Los votos.** La copia de antes contestaba `portería`, y el ajuste con lo más votado lo cambió por `verde`. Lo apoyan los 11 votos contra 4.
  - **El primer entrenamiento.** La de antes ya contestaba `verde`, porque los avisos viejos traían la regla anterior.
  - **Una prueba:** hacerle la misma pregunta a la copia de antes, con la más probable. Con la primera causa contesta `portería`. Con la segunda, `verde`.
  - **Pruebas que no las separan:** repetir la pregunta en la copia ajustada da `verde` con las dos. Volver a votar tampoco sirve: dice qué gusta, no de dónde salió la respuesta.
  - También vale decir que el value de `roto` es (0, 0) y por eso no empuja hacia `portería`. Eso dice cómo sale `verde`, no de dónde vino ese value. Para la prueba, mirá si la copia de antes ya lo tenía en cero: si no, apunta a los votos; si ya lo tenía, al primer entrenamiento.
  - También vale buscar los avisos sobre vidrio roto en el primer texto y contar qué decían, si escribís qué esperás con cada causa. Y se pueden sumar las dos: si la de antes ya decía `verde`, los votos no hicieron falta para explicarlo.
  - **No puede faltar:** dos causas que lleven a `verde`, el dato que apoya la tuya y una prueba con un resultado distinto escrito para cada una.
  - **Para destacado:** por ejemplo, que si la de antes contesta `portería` queda más débil la segunda causa, pero falta ver si el cambio vino de esa votación o de otro ejemplo del ajuste.
- **La decisión y el cambio.** En las 60, la ajustada acierta 44 y la de antes, 40. Pero las 60 no se parecen al uso: ahí las cosas rotas son 1 de cada 3 y en el edificio, 7 de cada 10.
  - La de antes acierta 60 % de las enteras y 80 % de las rotas. La ajustada, 90 % y 40 %. En 100 consultas, con 30 enteras y 70 rotas: la de antes, 18 + 56 = 74; la ajustada, 27 + 28 = 55. Conviene la de antes.
  - También vale usar una copia para cada tipo, si alguien o algo puede separarlos. Lo que cambiaría la decisión: que las rotas fueran menos de 3 de cada 7, cerca del 43 %. Ahí empatan.
  - **No puede faltar:** los aciertos de cada copia por grupo, la mezcla de consultas del edificio en la cuenta, qué dato te haría cambiar, y las dos predicciones escritas antes del dato.
  - **Para destacado:** el dato es de 100 consultas y otra tanda puede dar distinto. Tampoco dice por qué la ajustada falla con lo roto, ni que la de antes alcance: igual se equivoca en 1 de cada 4.

---

## Caso B2 · Variante (otro día)

El cartel de un estacionamiento lee el mensaje de la persona de guardia y escribe `cerrado` o `abierto`. El modelo no usa atención. Recibe dos señales, que valen 1 o 0:

- **N** vale 1 si en el mensaje aparece la palabra `no`.
- **C** vale 1 si en el mensaje aparece la palabra `cerrado`.

Las señales pasan por dos unidades. Cada una da **cuánto se pasó de su umbral**, y 0 si no lo pasó:

| Unidad | Peso de N | Peso de C | Umbral |
|---|---|---|---|
| R | 3 | 5 | 0 |
| S | 3 | 5 | 6 |

El puntaje de `cerrado` es R − 4 × S. El de `abierto` es siempre 2 y el de `<fin>`, siempre 0. Las probabilidades se calculan con potencias de 2.

1. **La predicción.** Para un mensaje, los puntajes son `cerrado` 5, `abierto` 2 y `<fin>` 0, en ese orden. Calculá las probabilidades. ¿Qué sale con la más probable? ¿Y si se sortea con 0,93? ¿Y si se sortea con 0,93 y temperatura 1/2?
2. **El error.** En cinco mensajes que no se usaron para armarlo, esta es la probabilidad que el modelo le daba a lo que correspondía escribir:

    | Mensaje | Corresponde | Probabilidad |
    |---|---|---|
    | `cerrado` | `cerrado` | 0,865 |
    | `abierto` | `abierto` | 0,667 |
    | `no cerrado` | `abierto` | 0,667 |
    | `no hay lugar cerrado` | `cerrado` | 0,167 |
    | `cerrado no insistir` | `cerrado` | 0,167 |

    El informe dice: «Eligiendo la más probable acierta 3 de 5, más de la mitad. Aun así, predice peor estos mensajes que darles siempre 0,5 a `cerrado` y 0,5 a `abierto`». Calculá la sorpresa promedio de los dos y decidí si se sostiene.
3. **El contexto.** Calculá R, S y el puntaje de `cerrado` para `abierto`, `cerrado`, `no abierto` y `no cerrado`, y decí qué escribe el cartel en cada uno con la más probable. Hacé lo mismo con `no hay lugar cerrado`, que quiere decir que está cerrado porque no hay lugar. Alguien dice: «El modelo tiene en cuenta a qué palabra se refiere el `no`». Decidí si es así.
4. **La causa.** Ayer alguien actualizó el programa. Hoy, con el mensaje `no cerrado`, el cartel escribió `cerrado`, eligiendo la más probable. Es falso: el estacionamiento estaba abierto. El registro guarda solo la palabra que salió. Con las señales, los pesos y los umbrales a la vista, proponé una causa, otra que explique lo mismo, y una prueba que las distinga. Decí qué esperás con cada una.
5. **La decisión y el cambio.** Hay 20 mensajes reales que nadie usó para armar nada. Se los quiere contestar con el modelo de arriba, sin fallas, o con una **regla simple**: si aparece `cerrado`, escribir `cerrado`; si no, `abierto`.

    | Mensajes | Cantidad | Corresponde |
    |---|---|---|
    | solo `cerrado` | 6 | `cerrado` |
    | solo `abierto` | 7 | `abierto` |
    | `no cerrado` | 1 | `abierto` |
    | `no abierto` | 1 | `cerrado` |
    | `cerrado` y un `no` que habla de otra cosa | 5 | `cerrado` |

    ¿Cuántos acierta cada uno? ¿Cuál pondrías? Decidí con las cuentas y decí qué te haría cambiar. Después predecí: si se cambia la señal N para que valga 1 solo cuando `no` está **justo antes** de `cerrado` o de `abierto`, ¿cuántos de los 20 acierta el modelo y qué pasa con su sorpresa promedio en los cinco mensajes de la pregunta 2? En los 5 mensajes de la última fila, el `no` nunca está justo antes de esas palabras. Escribí la predicción con su motivo antes de leer «Para comparar».

### Para comparar (B2)

**Dato de la señal nueva.** Con la señal N cambiada, el modelo acertó los 20 y su sorpresa promedio en los cinco mensajes bajó a 0,35 bits. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato. Acá no hay sorteo: si no coincide, salvo redondeo, revisá tu cuenta.

- **La predicción.** Las potencias son 32, 4 y 1, que suman 37. Las probabilidades son 0,865, 0,108 y 0,027.
  - Con la más probable sale `cerrado`. Con 0,93, 0,865 no alcanza y 0,973 sí: sale `abierto`.
  - Con temperatura 1/2, los puntajes se multiplican por 2: 10, 4 y 0. Las potencias son 1024, 16 y 1, que suman 1041, y `cerrado` queda en 0,984, que es mayor que 0,93: sale `cerrado`. También vale elevar cada probabilidad al cuadrado y volver a dividir.
  - **No puede faltar:** pasar los puntajes a potencias antes de dividir, y las sumas acumuladas en los dos sorteos.
  - **Para destacado:** por ejemplo, la más probable es la misma con las dos temperaturas. O que 0,865 habla de lo que calcula el modelo, no de si el lugar está cerrado.
- **El error.** Las sorpresas del modelo son 0,20, 0,58, 0,58, 2,56 y 2,56. Suman 6,48 y el promedio es 1,30 bits. Dar siempre 0,5 y 0,5 cuesta 1 bit en cada mensaje.
  - El informe se sostiene: acierta 3 de 5 y, aun así, 1,30 es más que 1. En estos cinco mensajes predice peor que la mitad para cada uno.
  - **No puede faltar:** las cinco sorpresas, el promedio dividido por 5 y la comparación con 1 bit.
  - **Para destacado:** los dos mensajes que falla se llevan más de tres cuartos de la suma: les daba solo 0,167. Contar aciertos no muestra eso. Además, son cinco mensajes.
- **El contexto.**

    | Mensaje | N y C | R | S | Puntaje de `cerrado` | Escribe |
    |---|---|---|---|---|---|
    | `abierto` | 0 y 0 | 0 | 0 | 0 | `abierto` |
    | `cerrado` | 0 y 1 | 5 | 0 | 5 | `cerrado` |
    | `no abierto` | 1 y 0 | 3 | 0 | 3 | `cerrado` |
    | `no cerrado` | 1 y 1 | 8 | 2 | 8 − 8 = 0 | `abierto` |
    | `no hay lugar cerrado` | 1 y 1 | 8 | 2 | 0 | `abierto` |

  - No es así. Al modelo le llegan solo las dos señales. `no hay lugar cerrado` y `no cerrado` le llegan iguales, como 1 y 1. Las demás palabras y el orden no entran en ninguna cuenta.
  - **No puede faltar:** las cinco filas con R, S y el puntaje, y que los dos últimos mensajes dan las mismas señales.
  - **Para destacado:** por ejemplo, agregar capas o cambiar los pesos no lo arregla: con las mismas señales da siempre lo mismo. Hace falta que entre otra información, como el lugar del `no`.
- **La causa.** Hay por lo menos tres:
  - **La señal C no llega** y vale siempre 0. Entonces R = 3, S = 0 y el puntaje de `cerrado` es 3, más que el 2 de `abierto`.
  - **La unidad S quedó apagada**, por ejemplo porque se guardó mal su umbral. Entonces R = 8, S = 0 y el puntaje es 8.
  - **La señal N no llega.** Entonces R = 5, S = 0 y el puntaje es 5.
  - **Una prueba** para las dos primeras: mandar el mensaje `cerrado`. Si C no llega, las señales son 0 y 0 y escribe `abierto`. Si la apagada es S, escribe `cerrado`.
  - **Otra**, para separar la tercera de las otras dos: mandar `no abierto`. Si N no llega escribe `abierto`; con las otras dos, `cerrado`.
  - **Pruebas que no las separan:** repetir `no cerrado` da `cerrado` con las tres, y `abierto` da `abierto` con las tres.
  - También vale mirar la probabilidad de `cerrado` en el mismo mensaje: 0,615 si no llega C, 0,865 si no llega N y 0,981 si S está apagada. O leer directamente las señales y los umbrales guardados, si decís qué esperás encontrar con cada causa.
  - **No puede faltar:** dos causas que lleven a `cerrado`, con la cuenta que lo muestra, y una prueba con un resultado distinto escrito para cada una.
  - **Para destacado:** por ejemplo, dar la tercera causa y ver que una sola prueba no separa las tres.
- **La decisión y el cambio.** El modelo acierta 6 + 7 + 1 + 1 + 0 = 15. La regla simple, 6 + 7 + 0 + 0 + 5 = 18. Con estos 20 mensajes conviene la regla.
  - Otra decisión también vale si sale de estas cuentas. Por ejemplo, la regla simple con una persona que mire los mensajes con `no`. Lo que la cambiaría: que hubiera más mensajes como `no cerrado` o `no abierto` que con un `no` suelto.
  - Predicción: los 20. En los 5 de la última fila, N pasa a 0 y C sigue en 1: escribe `cerrado`. Los otros 15 no cambian. En la pregunta 2, los dos mensajes de 0,167 pasan a 0,865: (0,20 + 0,58 + 0,58 + 0,20 + 0,20) / 5 = 0,35 bits.
  - **No puede faltar:** los aciertos de los dos por tipo de mensaje, una decisión que los use, qué dato te haría cambiar, y las dos predicciones con su motivo, escritas antes del dato.
  - **Para destacado:** 20 de 20 no dice que el modelo esté arreglado. El cambio se pensó mirando esos mismos mensajes, así que hacen falta otros que nadie haya visto. `no está cerrado` ya lo hace fallar: el `no` no está justo antes.
