# Muchos datos del lugar equivocado (8 min)

Caso **ficticio**. Un negocio hizo 1.000 envíos el mes pasado. En 700, a barrios cercanos, la demora media fue de 25 minutos. En los otros 300, a barrios alejados, fue de 55. La media de los 1.000 es **34 minutos**: 0,7 × 25 + 0,3 × 55.

El negocio no conoce ese 34 y quiere estimarlo. Tiene dos maneras:

- **Sorteo:** elegir envíos al azar entre los 1.000 y buscar cuánto tardaron.
- **Encuesta de la app:** promediar lo que contestan los clientes. Los envíos a barrios alejados los hace otra empresa, y a esos clientes la app no les pregunta.

Para ver qué pasa, un programa sacó 1.000 muestras de cada tipo, con dos tamaños, y devolvió cada envío antes de elegir el siguiente:

| Muestra | Centro de las 1.000 medias | Error estándar | Medias a 3 minutos o menos de 34 |
|---|---|---|---|
| Sorteo, 25 envíos | 34 | 3,3 | 651 de 1.000 |
| Sorteo, 400 envíos | 34 | 0,8 | 1.000 de 1.000 |
| App, 25 envíos | 25 | 2,0 | 0 de 1.000 |
| App, 400 envíos | 25 | 0,5 | 0 de 1.000 |

Las medias y los errores estándar están redondeados. Los conteos son de esta corrida: en otra cambian un poco, y un 1.000 de 1.000 no quiere decir que sea imposible quedar más lejos.

Mirá la última fila. Las medias de la app con 400 envíos son **las que menos cambian** de toda la tabla, y todas están lejos de 34. Con más respuestas de la app, el número se vuelve más firme alrededor de 25. A la app le falta un grupo entero, y repetir la misma encuesta no lo trae.

## El error estándar no avisa

El error estándar mide una sola cosa: cuánto cambia la media por la suerte del sorteo. No sabe a quién dejaste afuera. Por eso «la media es 25, con un error estándar de 0,5» puede ser una cuenta bien hecha y una mala respuesta a «¿cuánto tardan nuestros envíos?».

Cuando una muestra deja afuera a un grupo distinto del resto y eso corre el resultado siempre para el mismo lado, se dice que tiene un **sesgo** (*bias*). Más datos sacados de la misma manera achican la variación y dejan el sesgo como estaba.

## Doscientas anotaciones pueden ser menos de doscientos datos

Hay otra forma de contar de más. Una escuela quiere saber cuánto tardan en llegar sus estudiantes y le pregunta a 10, durante 20 días seguidos. Tiene 200 anotaciones. Pero quien vive lejos tarda mucho todos los días: los 20 viajes de esa persona se parecen entre sí. Para conocer a **toda la escuela**, la muestra se acerca más a 10 datos que a 200.

La división por la raíz vale para datos independientes. Antes de usarla, preguntá qué se sorteó: ¿viajes o personas?

## Para decidir

Alguien te muestra dos estimaciones de lo mismo. Una tiene 5.000 respuestas de quienes quisieron contestar. La otra, 100 personas sorteadas, y contestaron todas. Pensá qué dato le pedirías a cada una antes de elegir. Después seguí con el chequeo.

## Para llevarte

- Las medias de muestras al azar se dispersan menos que los datos. Los datos no se juntan por tomar una muestra más grande.
- Con datos independientes y elegidos al azar, cuatro veces más datos achican la dispersión de las medias a la mitad. Con el doble de datos no alcanza.
- El error estándar es una distancia típica de la media, no un límite, y no habla de un dato suelto.
- Con una muestra sesgada, más datos sacados de la misma manera hacen más estable la respuesta, pero no corrigen el sesgo.

> **Fuente:** el negocio, la escuela y la tabla son propios; la tabla salió de un programa. Que la elección de la muestra puede dejar afuera a una parte del grupo está en la [lección 14](https://im.kendallhunt.com/MS_ES/students/2/8/14/index.html) de Illustrative Mathematics, grado 7, unidad 8, de Open Up Resources e Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
