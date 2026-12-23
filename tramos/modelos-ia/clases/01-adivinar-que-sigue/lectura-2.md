# De dónde sale el número

Los puntajes de la heladera los escribí yo. No es la única manera. Un puntaje puede venir de dos lugares:

- **De una regla.** Una persona decide el número, o lo que se le suma o se le saca, y lo escribe.
- **De ejemplos.** Alguien junta casos y hace una cuenta. El número es el resultado.

Muchas veces están los dos en la misma tabla.

## Un caso resuelto

Caso ficticio. En un bar, una pantalla completa los pedidos que empiezan con «Una porción de ___». Hay diez pedidos anteriores: cinco siguieron con «pizza», tres con «torta» y dos con «tarta». La cuenta es sencilla: un punto por cada pedido. Además, la dueña escribió una regla: **los lunes, «tarta» suma 4**.

Un lunes, la tabla queda así:

| Continuación | De los ejemplos | De la regla | Puntaje |
| --- | --- | --- | --- |
| pizza | 5 | | 5 |
| torta | 3 | | 3 |
| tarta | 2 | +4 | 6 |
| budín | 0 | | 0 |

«Tarta» quedó primera **por la regla**. Con los ejemplos solos, la primera sería «pizza».

El 0 de «budín» no lo escribió nadie: es lo que da la cuenta, porque no aparece en esos diez pedidos. No quiere decir que nadie vaya a pedirlo.

## La prueba

¿Cómo sabés si un número depende de los ejemplos, si no te lo cuentan? **Agregá ejemplos de esa opción y repetí la misma cuenta.** Lo que se mueve sale de esos ejemplos. Lo que queda fijo no sale de ellos: puede ser una regla, o un número copiado de una cuenta anterior que nadie volvió a hacer. Para saber cuál de las dos cosas es, hay que preguntar o mirar de dónde se copió.

Llegan dos pedidos más de «tarta». La columna de los ejemplos pasa de 2 a 4. El +4 de la regla sigue siendo +4. El puntaje pasa de 6 a 8.

Los ejemplos nuevos tienen que ser **de la opción que estás probando**. Si agregás dos de «budín», el 3 de «torta» queda igual, y no por eso es una regla. Y el programa tiene que haber leído los ejemplos nuevos: si no los leyó, tampoco se mueve nada.

## Dos confusiones

- **«Lo escribió una persona, entonces es una regla».** Si contaste los pedidos a mano, el 5 de «pizza» lo escribiste vos, pero sale de los ejemplos: otra persona repite la cuenta y le da 5. Mis números de la heladera, en cambio, son a ojo: no conté nada. Aunque antes hubiera leído mil frases, no hay una cuenta que otra persona pueda repetir. En esta clase, un número puesto a ojo cuenta como decidido por una persona, haya leído ejemplos o no.
- **«Sale de ejemplos, entonces nadie decidió nada».** Alguien eligió qué pedidos juntar y decidió que cada uno sume 1. El número sale de la cuenta; la cuenta la eligió una persona.

En un modelo de lenguaje grande nadie escribe a mano el puntaje de cada frase. Los números con los que hace la cuenta se ajustan con una cantidad enorme de texto. Igual hay decisiones de personas: por ejemplo, qué textos se usan.

## Completá la razón

Caso ficticio. Un programa completa carteles que dicen «Cerramos a las ___». Usa ocho carteles y dos reglas.

| Continuación | De los ejemplos | De la regla | Puntaje |
| --- | --- | --- | --- |
| ocho | 4 | | 4 |
| nueve | 3 | +2 | 5 |
| diez | 0 | | 0 |
| once | 1 | pasa a 0 | 0 |

Copiá y completá en tu hoja:

- «Diez» y «once» terminan en 0. El de «diez» viene de ____ y el de «once», de ____.
- Agrego un cartel que dice «diez». Su puntaje pasa a ____.
- Agrego un cartel que dice «once». Su columna de ejemplos pasa a ____ y su puntaje queda en ____, porque ____.

Guardá tus respuestas para el chequeo.

> **Fuente:** que los números de un modelo grande se ajustan con mucho texto sale de Dan Jurafsky y James H. Martin, [Speech and Language Processing, sección 1.1](https://web.stanford.edu/~jurafsky/slp3/1.pdf), borrador del 19 de agosto de 2026, en inglés. Solo enlace y paráfrasis. Los casos, las tablas y la prueba son propios.
