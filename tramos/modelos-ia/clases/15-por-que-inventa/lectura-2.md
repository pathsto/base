# Un examen que premia adivinar

A un modelo se lo mide con preguntas y se lo ajusta para que saque buenos puntajes. Entonces importa qué premia el puntaje. En esta lectura hacemos la cuenta con un examen común.

## Sin descuento

Una respuesta correcta suma 1. Una incorrecta suma 0. «No sé» también suma 0.

Te toca una pregunta con cuatro opciones y no tenés ninguna pista. Si elegís al azar, acertás una de cada cuatro, en promedio. Pensalo con 100 preguntas así:

| Qué hacés | Aciertos | Errores | Puntaje |
| --- | --- | --- | --- |
| Adivinar | 25 | 75 | 25 |
| Decir «no sé» | 0 | 0 | 0 |

Adivinar gana. Y gana siempre que tengas alguna posibilidad de acertar, por chica que sea, porque el error no cuesta nada. El puntaje tampoco muestra las 75 respuestas falsas.

Ese 25 es el **puntaje esperado**: lo que se junta en promedio. En un examen suelto podés sacar más o menos.

## Con descuento

Ahora cada error **resta** 1. «No sé» sigue en 0.

```text
puntaje de adivinar = aciertos − descuento × errores
```

Con las mismas 100 preguntas: 25 − 1 × 75 = −50. Conviene «no sé».

Con un descuento de 1/3: 25 − 75/3 = 25 − 25 = 0. **Da lo mismo.** Con cuatro opciones y ninguna pista, ese descuento justo compensa lo que se gana por azar.

## En qué punto da lo mismo

Con un descuento de 3, un error se lleva lo que suman tres aciertos. Para quedar en 0 hacen falta 3 aciertos por cada error: **3 de cada 4**, el 75 %. Si acertás más seguido que eso, conviene contestar. Si acertás menos, conviene «no sé».

| Descuento por error | Da lo mismo si acertás | En porcentaje |
| --- | --- | --- |
| 0 | 0 de cada 100 | 0 % |
| 1/3 | 1 de cada 4 | 25 % |
| 1 | 1 de cada 2 | 50 % |
| 3 | 3 de cada 4 | 75 % |
| 9 | 9 de cada 10 | 90 % |

En general, es el descuento dividido por el descuento más 1. Con 3: 3 / (3 + 1) = 0,75.

## Qué tiene que ver con un modelo

En 2025, Kalai y otros revisaron diez evaluaciones muy usadas. En nueve, «no sé» no recibía ningún punto. Su argumento es que, si se eligen y se ajustan modelos para subir en esas tablas, se premia al que contesta siempre. Proponen avisar en cada pregunta cuánto descuenta un error.

Es un argumento sobre qué se premia. No prueba que cada respuesta falsa venga de ahí. Y cambiar el puntaje, por sí solo, no cambia ningún número del modelo. Si el descuento se avisa en la pregunta, cambia el texto que recibe y puede cambiar la respuesta. Si conviene o no, hay que medirlo.

## Completá

Un error descuenta 4 y «no sé» suma 0. En un tipo de pregunta, un asistente acierta 75 de cada 100.

1. ¿Cuántos aciertos de cada 100 hacen falta para que dé lo mismo?
2. ¿Qué puntaje saca en 100 preguntas si contesta todas? ¿Qué le conviene?

Guardá tus dos respuestas para el chequeo.

> **Fuente:** la comparación con un examen, la revisión de las evaluaciones (tabla 2) y el descuento avisado adaptan [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664), de Kalai, Nachum, Vempala y Zhang, §§1.2, 4.1 y 4.2, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias y otros ejemplos. El artículo escribe el descuento con otra letra y otra forma, pero el punto es el mismo. Las tablas son propias.
