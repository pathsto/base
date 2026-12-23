# De contar a proporciones

Un modelo de lenguaje le pone un número a cada token que puede venir después. Un token es un pedazo de texto. En los modelos que se usan hoy suele ser una parte de palabra. **En esta clase, cada palabra es un token**: es una simplificación para poder contar a mano.

¿De dónde salen esos números? La manera más simple es contar en un texto qué vino después de cada palabra. Caso ficticio, un cuaderno que dice:

> hoy llueve y hoy llueve y hoy sopla y hoy llueve

## Los pares

Anotá cada palabra con la que la sigue: `hoy` → `llueve`, `llueve` → `y`, `y` → `hoy`… Cada anotación es un **par**. En otros textos se llama bigrama (*bigram*).

La última palabra no tiene ninguna detrás. Para no perderla, al final del texto se agrega un token propio, `<fin>`. Los signos `<` y `>` evitan confundirlo con la palabra «fin». Así el último par es `llueve` → `<fin>`, y la tabla también guarda dónde se termina.

Son 11 palabras y 11 pares: cada palabra tiene exactamente un token después.

## Las cuentas

Una fila por token. En la fila de `hoy` va lo que vino después de `hoy`:

| Actual | Siguientes, con sus cuentas | Total de la fila |
| --- | --- | --- |
| `hoy` | `llueve` 3, `sopla` 1 | 4 |
| `llueve` | `y` 2, `<fin>` 1 | 3 |
| `y` | `hoy` 3 | 3 |
| `sopla` | `y` 1 | 1 |
| `<fin>` | ninguno | 0 |

Los totales suman 11, uno por par. Si no dan, falta o sobra algo.

## Las proporciones

Después de `hoy` vino `llueve` 3 veces **de las 4** en que hubo algo después de `hoy`. Eso es una **proporción**: 3 ÷ 4 = 0,75. Se divide por el total de la fila, no por las 11 palabras, porque la pregunta es «si ya salió `hoy`, ¿qué sigue?». Las otras filas no hablan de eso.

| Actual | Siguientes, con sus proporciones | Suma |
| --- | --- | --- |
| `hoy` | `llueve` 3/4 = 0,75, `sopla` 1/4 = 0,25 | 1 |
| `llueve` | `y` 2/3 ≈ 0,67, `<fin>` 1/3 ≈ 0,33 | 1 |
| `y` | `hoy` 3/3 = 1 | 1 |
| `sopla` | `y` 1/1 = 1 | 1 |

En esta clase se redondea a dos decimales. Si te da 0,66 en lugar de 0,67, vale igual.

La suma da 1 porque las partes juntas son el total: 2/3 + 1/3 = 3/3. Hacela con las fracciones. Con números ya redondeados puede dar un poco menos o un poco más: tres veces 0,33 es 0,99, y no hay ningún error de conteo.

Cuando usás una de estas proporciones para un texto que todavía no viste, la llamás **probabilidad** (*probability*). El número es el mismo. Lo que cambia es para qué lo usás.

## La fila de `<fin>`

Falta una fila en la segunda tabla. Después de `<fin>` no viene nada, así que su total es 0. Para que una fila sume 1 tiene que haber un total que repartir, y acá no hay ninguno. No es que cada proporción valga 0: la cuenta «0 de 0» no tiene respuesta. Esa fila se deja sin proporciones, y se dice.

## Qué hace y qué no hace esta tabla

Esta tabla ya es un modelo de lenguaje, muy chico. Le das un token y devuelve un número para cada continuación.

- Mira **un solo token** hacia atrás. Después de `y` da lo mismo cómo haya empezado la frase.
- Lo que no apareció en ese lugar recibe 0. Eso dice que en este texto no pasó, no que sea imposible.
- No busca qué significa «llueve»: solo guarda cuántas veces vino cada token después de otro.

> **Fuentes.** Contar pares y dividir por el total de los que empiezan igual, y agregar un símbolo de final, se explica con palabras propias a partir de Dan Jurafsky y James H. Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), borrador del 19 de agosto de 2026, §3.1.2, en inglés. Solo enlace. El nombre «bigrama» sale de colaboradores de Wikipedia, [N-grama](https://es.wikipedia.org/w/index.php?title=N-grama&oldid=171474785), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un token puede ser una palabra o una parte, de Google for Developers, [Introduction to Large Language Models](https://developers.google.com/machine-learning/crash-course/llm), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen, texto, tablas y ejemplos propios.
