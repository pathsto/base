# Más contexto y una cantidad chica

El **contexto** es lo que el programa mira antes de predecir. Hasta acá era una palabra. Con las mismas cuatro notas de la parada, probemos con dos.

Antes de la primera palabra no hay nada, así que se ponen varios `<fin>`, como si recién hubiera terminado otra nota. Así se puede predecir también el comienzo, y todos los largos de contexto predicen los mismos tokens.

| Contexto de una palabra | Siguió | Contexto de dos | Siguió |
| --- | --- | --- | --- |
| `el` | `tren` 3, `micro` 1 | `<fin> el` | `tren` 3, `micro` 1 |
| `sale` | `tarde` 1, `lleno` 1 | `tren sale` | `tarde` 1, `lleno` 1 |
| `llega` | `tarde` 1, `hoy` 1 | `tren llega` | `tarde` 1 |
| | | `micro llega` | `hoy` 1 |

Con dos palabras, la fila de `llega` se partió. Cada fila nueva tiene una sola cuenta y un solo siguiente: es un recuerdo de una nota. Y el contexto `micro sale` no tiene fila, porque nunca apareció.

## El problema del cero

Llega `el micro sale tarde`. Con una palabra, después de `micro` nunca vino `sale`: probabilidad 0. Ninguna cantidad de mitades llega a 0, así que la sorpresa no tiene un valor. Con dos palabras, `micro sale` no tiene ni fila.

La salida es sumar una cantidad chica, el **extra**, a la cuenta de **cada** palabra del vocabulario, haya aparecido o no. En inglés se llama *add-k smoothing*. Con un vocabulario de 10 y un extra de 0,1:

```text
probabilidad = (cuenta + 0,1) / (total de la fila + 0,1 × 10)
```

Se suma 0,1 diez veces, una por palabra. Por eso el total crece en 1.

| Fila `el`, total 4 | Cuenta | Probabilidad |
| --- | --- | --- |
| `tren` | 3 | 3,1 / 5 = 0,62 |
| `micro` | 1 | 1,1 / 5 = 0,22 |
| cada una de las otras 8 | 0 | 0,1 / 5 = 0,02 |

La fila suma 0,62 + 0,22 + 8 × 0,02 = 1.

¿Y `micro sale`, que no tiene fila? Todas las cuentas son 0 y el total también: 0,1 / 1 = 0,1 para cada una de las 10. También suma 1. Es un **reparto parejo**: el programa no prefiere nada.

## Cuánto sumar

El extra también se elige antes de medir. Con 1 en lugar de 0,1, `tren` pasa a 4/14, cerca de 0,29. La cuenta real decía 0,75. En una tabla con pocas cuentas, sumar 1 pesa más que lo que se contó.

## Completá la razón

Esta es la nota `el micro sale tarde`, con extra 0,1. Copiala y completá los espacios.

| Sigue | Una palabra | Sorpresa | Dos palabras | Sorpresa |
| --- | --- | --- | --- | --- |
| `el` | 4,1 / 5 | 0,29 | 4,1 / 5 | 0,29 |
| `micro` | 1,1 / 5 | 2,18 | 1,1 / 5 | 2,18 |
| `sale` | 0,1 / 2 | 4,32 | 0,1 / 2 | 4,32 |
| `tarde` | ____ / 3 | 1,45 | ____ / ____ | 3,32 |
| `<fin>` | 2,1 / 3 | 0,51 | 1,1 / 2 | 0,86 |
| Promedio | | 1,75 | | 2,19 |

- Con dos palabras, `tarde` cuesta más porque ____.
- En esta nota le fue mejor al contexto de ____.

Las sorpresas y los promedios están redondeados a dos decimales. Una diferencia en el último vale.

Sumar una cantidad a cada cuenta, y que sumar 1 se lleva demasiado de lo contado, se explica con palabras propias a partir de Dan Jurafsky y James H. Martin, [Speech and Language Processing, capítulo 3, sección 3.6](https://web.stanford.edu/~jurafsky/slp3/3.pdf), en inglés. Solo enlace. Las tablas y las cuentas son propias.
