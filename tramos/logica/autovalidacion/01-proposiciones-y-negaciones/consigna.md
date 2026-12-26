# Desafío 1 · Comprobar una proposición y negar un enunciado cuantificado

Cubre las clases 1 a 3 y se resuelve con lo visto hasta ahí.

**Usa clases para profundizar en todo el desafío:** la 2 y la 3. De la clase 1, que es esencial, sale solo la tabla para comparar. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Recibís una regla con dos versiones y un informe sobre varias salidas de una lancha. Comprobás si las versiones dicen lo mismo, negás el informe y lo ponés a prueba con planillas. Validás tu trabajo con un agente o con las soluciones para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hay que instalar nada ni crear una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 4 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Una cooperativa cruza un río con una lancha.

### La regla del muelle

> La lancha sale solo si se cumplen las dos cosas: hay piloto y no hay bandera roja.

Dos personas la reescribieron para un cartel:

- **Nota 1:** «Si falta el piloto o hay bandera roja, la lancha no sale».
- **Nota 2:** «Cuando no hay bandera roja, la lancha sale solo si hay piloto».

Usá estas letras: **S**, la lancha sale; **P**, hay piloto; **B**, hay bandera roja. Las tres hablan de la misma lancha en el mismo momento.

### El informe de la semana

> Si alguna salida fue de noche, entonces todas las salidas con pasajeros tuvieron chalecos para todos.

El dominio son las salidas de la semana. Usá **N(x)**, x fue de noche; **L(x)**, x llevó pasajeros; **C(x)**, x tuvo chalecos para todos. Esta es la planilla:

| Salida | N(x) | L(x) | C(x) |
|---|---|---|---|
| 1 | F | V | V |
| 2 | F | V | F |
| 3 | F | F | F |
| 4 | F | F | V |

Un compañero propone esta negación del informe: «Alguna salida de noche con pasajeros no tuvo chalecos para todos».

## Qué tenés que hacer

1. **Las notas.** Escribí con letras la regla y las dos notas. Para cada nota, decidí si dice lo mismo que la regla. Si dice lo mismo, mostralo de una manera que cubra todos los casos. Si no, nombrá todos los casos en los que difieren, con el valor de cada una.
2. **La negación.** Escribí el informe con cuantificadores. Después escribí su negación en palabras y en símbolos, con el ¬ pegado a los predicados: ninguno delante de un cuantificador ni de un paréntesis.
3. **La planilla.** Decidí si el informe es verdadero o falso en la planilla y qué salidas lo muestran. Hacé lo mismo con tu negación.
4. **Una celda.** Cambiá una sola celda de la planilla para que el informe cambie de valor. Decí cuál y qué salidas lo deciden ahora.
5. **La propuesta.** Escribí con símbolos la negación del compañero y decidí si dice lo mismo que la tuya. Si dice lo mismo, justificalo. Si no, inventá la planilla con menos salidas en la que tengan distinto valor y explicá por qué con menos no se puede.

## Qué tenés que lograr

1. **Las reglas están comprobadas.** Las tres fórmulas dicen lo que dicen las frases, y cada decisión sobre las notas tiene una evidencia que cubre todos los casos (punto 1).
2. **La negación es exacta.** Es verdadera cuando el informe es falso, y falsa cuando es verdadero, en cualquier planilla. Está en palabras y en símbolos (punto 2).
3. **Las planillas deciden.** Cada valor de los puntos 3, 4 y 5 es correcto y nombra las salidas que lo muestran.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus respuestas a los cinco puntos, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar el trabajo entero.

Si escribiste en papel, pasalo a texto. No hacen falta los símbolos: podés escribir «no», «y», «o», «si… entonces…», «para todo x» y «existe x», con paréntesis.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, leer mal lo que escribiste o aprobar de más. No le creas sin mirar:

- **Una fila de la tabla:** poné los tres valores en la fórmula y calculá de adentro hacia afuera.
- **Una negación:** si el agente dice que la tuya está mal, pedile una planilla en la que tu negación y el informe tengan el mismo valor. Calculá los dos. Si dan distinto, esa planilla no muestra ningún error.
- **Un «logrado»:** pedile qué fila o qué salida miró, y revisala en tu hoja.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si cambia el caso, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae la tabla completa, la negación, las planillas y los errores más comunes. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste, para cada uno, el dato que lo muestra. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés para qué lado va la flecha.** «A solo si B» pide B cada vez que pasa A. Volvé a la [lectura 2 de la clase 2](../../clases/02-implicaciones/lectura-2.md).
- **Una nota parece igual y no estás seguro o segura.** Buscá primero cuándo falla cada una y compará esas filas. Volvé a la [lectura 3 de la clase 1](../../clases/01-proposiciones/lectura-3.md).
- **La negación te queda con otra flecha.** Fijate qué manda en el informe y qué tiene que pasar para que eso falle. Volvé a la [lectura 2 de la clase 3](../../clases/03-cuantificadores/lectura-2.md).
- **El informe te da un valor que no esperabas.** Calculá por separado lo que está antes y después de «entonces». Volvé a la [lectura 3 de la clase 3](../../clases/03-cuantificadores/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte 1.

> **Fuente:** el caso y las preguntas son propios. Usa las definiciones de las clases 1 a 3.
