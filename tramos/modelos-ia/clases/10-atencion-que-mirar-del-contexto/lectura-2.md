# Solo hacia atrás

`duerme` se comparó con todos porque es el último. ¿Y `gata`, que está en el medio? Se compara con `la` y consigo misma. Con `duerme`, no.

## La regla

Cada token se compara consigo mismo y con los anteriores, nunca con los que siguen:

| Resultado de | mira `la` | mira `gata` | mira `duerme` |
| --- | --- | --- | --- |
| `la` | sí | no | no |
| `gata` | sí | sí | no |
| `duerme` | sí | sí | sí |

Es la regla de los modelos que escriben de a un token. En los textos en inglés se llama *causal mask*. Hay otros, hechos para otras tareas, que miran hacia los dos lados.

## Por qué

**Al escribir, lo que sigue no existe.** Cuando el modelo tiene que elegir qué va después de `gata`, todavía no hay ningún `duerme` para comparar.

**Al entrenar sí existe, y ese es el problema.** El modelo recibe el texto completo y practica en cada lugar: con el resultado de `gata` tiene que predecir `duerme`. Si ese resultado se calculó mirando `duerme`, lleva adentro la respuesta.

Se puede ver con números. Rompamos la regla y dejemos que `gata` mire también `duerme`. Después cambiemos el último token por `la`, que tiene el vector (0, 1):

| Texto | Resultado de `gata`, sin la regla | Resultado de `gata`, con la regla |
| --- | --- | --- |
| `la gata duerme` | (0.8, 0.6) | igual en los dos textos |
| `la gata la` | (0.5, 0.5) | igual en los dos textos |

Sin la regla, el resultado de `gata` depende de lo que viene después. Alcanza con leerlo para saber cuál de los dos textos es. Un modelo entrenado así podría acertar por copiar, y fallaría al escribir, cuando no hay nada adelante para copiar.

Los puntajes con lo que sigue se dejan afuera **antes** de repartir. Así, los pesos de los que quedan vuelven a sumar 1.

## El resultado de gata: completá

Copiá en tu hoja y completá. Los vectores son `la` (0, 1) y `gata` (1, 0).

- Los puntajes de `gata` son ____ con `la` y ____ consigo misma.
- Las potencias son ____ y ____, y el total, ____.
- Los pesos son ____ y ____.
- El resultado de `gata` es (____, ____).
- `duerme` no aparece en la cuenta porque ____.

Guardá tus respuestas para el chequeo.

## El primero

`la` no tiene nada antes. Se compara solo consigo mismo, su peso es 1 y su resultado es su propio vector, (0, 1). Eso pasa con el primer token de cualquier texto en esta cuenta, sea cual sea su puntaje: un número dividido por sí mismo da 1.

> **Fuente:** la regla de mirar solo hasta el lugar propio adapta [Dive into Deep Learning, §10.2.2](https://d2l.ai/chapter_attention/attention-scoring.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y ejemplo propio. Que hay modelos que miran hacia los dos lados se explica con palabras propias a partir de [Speech and Language Processing, §7.1.1](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin. Solo enlace.
