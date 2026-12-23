# Un número para cada continuación

Lo que ya está escrito es el **contexto** (*context*). Cada palabra que podría ir después es una **continuación** (*continuation*). En la apertura ordenaste continuaciones. Ahora vas a ver cómo se les pone un número.

Un **modelo de lenguaje** (*language model*) hace eso: recibe un contexto y le da un puntaje a cada continuación posible. No lee la frase como vos. Hace una cuenta y devuelve una tabla.

## Un caso resuelto

Estos puntajes los puse yo, a ojo, de 0 a 10. Más alto quiere decir «la espero más».

**Contexto A:** «Abrí la heladera y saqué ___»

| Continuación | Puntaje |
| --- | --- |
| la | 6 |
| una | 6 |
| el | 5 |
| un | 5 |
| leche | 3 |
| queso | 2 |
| comieron | 0 |

**Contexto B:** «Y vivieron felices y comieron ___»

| Continuación | Puntaje |
| --- | --- |
| perdices | 10 |
| pizza | 1 |
| mucho | 1 |
| la | 0 |

Las leo en tres pasos:

1. **Miro la forma, no solo la primera fila.** En A hay cuatro continuaciones casi iguales: entre la primera y la cuarta hay un solo punto. En B hay una sola arriba y el resto queda lejos.
2. **Digo cuánta duda hay.** En A, varias son razonables. En B casi no hay duda.
3. **Digo qué no asegura.** Si la frase A sigue con «un», la tabla no falló: le daba 5, casi lo mismo que a la primera. Y en B alguien puede escribir «comieron pizza» en un chiste. Un puntaje alto no es una promesa.

## Qué dice el puntaje y qué no

- Compara continuaciones **del mismo contexto**. Dice cuál se espera más.
- No dice si la frase es verdadera, ni si está bien escrita, ni si conviene.
- La misma palabra cambia de puntaje con otro contexto: «la» tiene 6 en A y 0 en B.
- Dar puntajes y elegir una palabra son dos pasos distintos. La tabla no elige.

Dos tablas de dos personas pueden ser distintas y las dos razonables. Acá importa que puedas explicar la forma.

## Con probabilidades

En los modelos de lenguaje, el puntaje es una **probabilidad** (*probability*): un número entre 0 y 1. Más adelante en el tramo vas a construirla contando y dividiendo. Por ahora alcanza con esto: más alto es más esperable.

El libro de Jurafsky y Martin trae este ejemplo en inglés, para lo que sigue a «So long and thanks for»:

| Continuación | Probabilidad |
| --- | --- |
| all | 0,44 |
| the | 0,33 |
| your | 0,15 |
| that | 0,08 |

La primera es la más esperable y no llega ni a la mitad. Quien mira solo «all» se pierde que «the» estaba cerca.

> **Fuentes:** la definición de modelo de lenguaje y los cuatro números salen de Dan Jurafsky y James H. Martin, [Speech and Language Processing, sección 1.1](https://web.stanford.edu/~jurafsky/slp3/1.pdf), borrador del 19 de agosto de 2026, en inglés. No tiene licencia abierta: solo enlace y paráfrasis. Los contextos A y B y sus puntajes son propios.
