# Un número para todo el texto

Caso ficticio. Dos modelos leen «el perro come pan». El final del texto también se predice: se marca con un token propio, `<fin>`. Esta es la probabilidad que cada uno le daba a lo que siguió.

| Siguió | Modelo A | Sorpresa de A | Modelo B | Sorpresa de B |
| --- | --- | --- | --- | --- |
| perro | 1/2 | 1 | 1 | 0 |
| come | 1/4 | 2 | 1 | 0 |
| pan | 1/2 | 1 | 1/64 | 6 |
| `<fin>` | 1/2 | 1 | 1 | 0 |
| **Suma** | | **5** | | **6** |

«El» no está en la tabla. Estos modelos predicen a partir del token anterior, y el primero no tiene ninguno.

## El promedio

La **sorpresa promedio** es la suma dividida por la cantidad de tokens medidos. A tiene 5/4 = 1,25 bits por token. B tiene 6/4 = 1,5. **Con menos sorpresa promedio, el modelo predijo mejor ese texto.** Acá, A.

En otros textos vas a ver este promedio con el nombre de *loss* o *cross-entropy*. Muchas veces está en otra unidad: no compares esos números con los tuyos sin mirar en qué se miden.

## Por qué no contar aciertos

B estuvo seguro y acertó tres veces de cuatro. A no estuvo seguro nunca. ¿Por qué gana A?

Mirá qué probabilidad le daba cada uno al texto entero. Si algo pasa 1 de cada 2 veces y, de esas, otra cosa pasa 1 de cada 4, las dos juntas pasan 1 de cada 8. Se multiplica:

- A: 1/2 × 1/4 × 1/2 × 1/2 = 1/32. Son 5 mitades.
- B: 1 × 1 × 1/64 × 1 = 1/64. Son 6 mitades.

La suma de las sorpresas cuenta las mitades del texto entero. Contar aciertos pierde ese dato: trata igual a un modelo que falló por poco y a uno que daba lo que pasó por casi imposible.

## Los mismos tokens

La comparación vale si los dos promedios salen de **los mismos tokens**. Un texto previsible da menos sorpresa que uno raro, con cualquier modelo. Si a uno le sacás un token difícil, ya no sabés si es mejor o si tuvo una prueba más fácil.

Con varias frases, sumá la sorpresa de todas y dividí por el total de tokens. Promediar los promedios de cada frase les da demasiado peso a los de las frases cortas.

El texto de la prueba tampoco puede ser uno que se usó para armar el modelo. Una tabla que solo repite lo que ya contó saldría bien ahí y mal con un texto nuevo. Se aparta antes de empezar y no se usa para nada más, ni para hacer la lista de tokens.

## Una vara: repartir parejo

¿1,25 bits es poco? Compará con un modelo que no sabe nada y reparte en partes iguales. Con una lista de 8 tokens, cada uno recibe 1/8: siempre 3 bits. Un modelo que promedie más de 3 bits en ese texto predijo peor que repartir parejo.

## Completá la razón

Copiá en tu hoja y completá. A otro texto, dos modelos con una lista de 4 tokens le dieron:

- Modelo C: 1/4, 1/2, 1/8. Suma ____ y promedia ____ bits.
- Modelo D: 1/2, 1/2, 1/32. Suma ____ y promedia ____ bits.
- Predijo mejor ____, porque ____.
- Repartir parejo da ____ bits. Comparado con eso, el modelo D ____.

Vas a usar tus respuestas en el chequeo.

> **Fuente:** el promedio de la sorpresa está adaptado de [Information Theory, §25.1.2.3](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), y el nombre *cross-entropy loss*, de §25.1.3, en *Dive into Deep Learning*, de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, promedio en bits, y casos y cuentas propios. Para comparar por la probabilidad del texto entero, mirá §3.3 de [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, en inglés. Solo enlace.
