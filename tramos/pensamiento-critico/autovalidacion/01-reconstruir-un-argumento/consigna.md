# Desafío 1 · Reconstruir un argumento y detectar una falacia

Cubre las clases 1 a 3 y se resuelve con lo visto hasta la 3.

Recibís un mensaje que quiere convencer a un grupo de tirar algo. Lo desarmás, decidís qué partes se sostienen y lo escribís de nuevo. Después validás tu trabajo con un agente o con una respuesta para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: las lecturas de las clases 1 a 3.** El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo tuyo. Si vas a usar un agente, conviene un archivo, para poder pegarlo.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre una parte y otra, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 4 o con otro tramo aunque no lo hayas terminado.

## El caso

Todo es **ficticio**: el club, las personas, el mensaje y el cuaderno.

Un club hace chapitas con una máquina manual: se pone una base de metal en el molde y se baja una palanca. Las chapitas salen torcidas. Noelia escribe en el grupo:

> (1) ¡Otra tarde perdida! (2) Las chapitas siguen saliendo torcidas. (3) La mesa nueva no empezó el problema: la trajimos el 10 de junio y las chapitas del 3 ya habían salido torcidas. (4) O era la mesa o son las bases que estrenamos en mayo. (5) Así que son las bases. (6) Además, las eligió Ramiro, que nunca llega a horario. (7) Tirémoslas antes de empezar el pedido grande, el 28.

El cuaderno del club se escribe todos los días. Tomalo como cierto:

- Hasta el 19 de mayo, todas las chapitas salieron derechas. Usaban las bases anteriores y el molde anterior.
- El 20 de mayo estrenaron dos cosas: las bases nuevas y el molde nuevo. Desde ese día usaron siempre las dos juntas, y salen chapitas torcidas todos los días.
- El 10 de junio cambiaron la mesa.
- Guardaron el molde anterior y una caja de bases anteriores. Los dos sirven. Cualquiera de las bases entra en cualquiera de los moldes.
- La máquina la usa siempre la misma persona.

## Qué tenés que lograr

1. **La ficha es fiel.** Están la conclusión final, las conclusiones intermedias y todas las razones que da el mensaje, escritas como afirmaciones y unidas con flechas. Lo que agregaste está marcado.
2. **Encontraste lo que no se dice.** Escribiste una premisa implícita del último paso y mostraste que el argumento depende de ella.
3. **Cada flecha tiene su veredicto.** Dijiste si se sostiene y por qué. Donde no, mostraste un caso posible según el cuaderno o la opción que falta.
4. **El arreglo llega justo.** Tu mensaje dice solo lo que las razones alcanzan a sostener, y tu prueba separa las explicaciones que quedan.

## Qué entregás

Un solo texto con cuatro partes:

- **A. La ficha.** Una afirmación por renglón, con P para las premisas, CI para las conclusiones intermedias y C para la final. Debajo, las flechas: `P1 + P2 → CI1`. Si dejás afuera una frase del mensaje, decí por qué.
- **B. Lo que no se dice.** Una premisa implícita de la flecha que llega a la conclusión final, marcada «[implícita]». Al lado, qué pasa con esa conclusión si la premisa es falsa y todo lo demás queda igual.
- **C. Los veredictos.** Para cada flecha: se sostiene o no se sostiene, y por qué. Si no se sostiene, el caso que la rompe o la opción que falta. El nombre de la falacia es optativo.
- **D. El arreglo.** El mensaje de Noelia escrito de nuevo, en 80 palabras como máximo, sin decir más de lo que se sabe. Debajo, una prueba que el club pueda hacer con lo que tiene: qué cambia, qué deja igual y qué concluiría con cada resultado posible.

Hacelas en ese orden. Reconstruir no es juzgar: en la parte A escribí lo que el mensaje dice, aunque te parezca flojo.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te lo pida, pegá tus cuatro partes en un solo mensaje, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con la frase tuya que lo muestra. La primera vez te nombra todo lo que falta, con pistas y sin la solución. Corregí y volvé a pegar las cuatro partes.

**El agente puede equivocarse**, también cuando suena seguro: puede leer mal un dato, inventar una frase o aprobar de más. No le creas sin mirar:

- Pedile dos cosas: **tu frase exacta** y **el dato exacto del caso** en que se apoya. Hacelo también cuando diga «logrado».
- Buscá las dos. Si una no está en tu trabajo o en esta página, esa parte de su respuesta no vale.
- **Un veredicto** lo comprobás con la prueba de la clase 3: aceptá las razones y fijate si el caso que rompe la flecha es posible según el cuaderno. Si la flecha elige de una lista, fijate si falta una opción.
- **La prueba** la comprobás contando qué cosas cambian respecto de lo que el club usa hoy.
- **Las 80 palabras** del mensaje las contás vos: el agente no lo hace.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostrale el dato y pedile que revise. Que cambie de opinión solo porque insististe no prueba nada.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae una lista para revisar tu trabajo y después una respuesta explicada. Alcanza para cerrar el desafío, sin cuenta y sin pagar. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, la frase tuya y el dato del caso que lo muestran. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés qué es premisa y qué es conclusión.** Leé dos renglones con «por lo tanto» en el medio y después al revés. Volvé a la [lectura 3 de la clase 2](../../clases/02-premisas-y-conclusion/lectura-3.md).
- **No encontrás una premisa implícita.** Preguntá qué tendría que ser cierto para que convenga hacer lo que pide Noelia, y no otra cosa. Volvé a la [lectura 2 de la clase 2](../../clases/02-premisas-y-conclusion/lectura-2.md).
- **Todas las flechas te parecen malas, o todas buenas.** Tomá una sola, aceptá sus razones y buscá un caso en el cuaderno. Volvé a la [lectura 2](../../clases/03-una-conclusion-que-no-se-sigue/lectura-2.md) y a la [lectura 3 de la clase 3](../../clases/03-una-conclusion-que-no-se-sigue/lectura-3.md).
- **Tu mensaje arreglado no dice nada.** Anotá primero qué se sabe por el cuaderno. Eso va sin rodeos.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso y las preguntas son propios. Los pasos para reconstruir y juzgar son los de las clases 2 y 3, que nombran sus fuentes.
