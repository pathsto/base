# Cuándo frena

En el bloque anterior, p frenó en 0,7 y la proporción contada era 0,667. Frenar no quiere decir haber llegado justo. Este bloque fija las reglas para frenar y dice qué asegura cada una.

## Regla 1: moverse solo si mejora

p se muda solo si un vecino da **menos** sorpresa promedio. Si ninguno da menos, frena. Si uno da lo mismo, también se queda: un empate no es una mejora.

¿Qué se sabe al frenar? Mirá la misma fila, 2 «frío» y 1 «calor», con todos los valores de la tabla:

| p | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa promedio | 2,265 | 1,655 | 1,330 | 1,127 | 1,000 | 0,932 | 0,922 | 0,989 | 1,209 |

Baja, llega a un fondo y sube. Con esta medida y un solo número hay **un solo valle**, y el fondo está en la proporción contada. Por eso los dos vecinos nunca pueden mejorar a la vez. Y por eso, si ninguno mejora, el fondo quedó en algún lugar entre los dos: **a no más de un paso de p**.

Eso es todo lo que se sabe. El fondo puede estar en p, un poco antes o un poco después. Con paso 0,1, los números entre 0,6 y 0,7 no se miraron nunca.

Que haya un solo valle vale para este caso. No lo des por hecho en cualquier modelo.

## Regla 2: no salirse

Un vecino se prueba solo si es **mayor que 0 y menor que 1**. Más allá no hay probabilidades. Y los bordes tampoco sirven: con p = 1, a «calor» le tocaría 0, y ninguna cantidad de mitades llega de 1 a 0. No habría sorpresa para calcular.

Caso ficticio: después de «muy» vino «bien» las 4 veces. Con p = 0,8 y paso 0,1:

- 0,9 da 0,152, menos que los 0,322 de 0,8. p se muda.
- Desde 0,9, el vecino de arriba es 1 y no se prueba. El de abajo da más. Frena en **0,9**.

La proporción contada es 1. El método no llega nunca: se queda en el último lugar permitido.

## Un caso para completar

Caso ficticio. Después de «llueve» vino «mucho» 1 vez y «poco» 2 veces. p es la probabilidad de «mucho», empieza en 0,5 y el paso es 0,15.

| Probabilidad | 0,20 | 0,35 | 0,50 | 0,65 | 0,80 |
| --- | --- | --- | --- | --- | --- |
| Sorpresa | 2,322 | 1,515 | 1,000 | 0,621 | 0,322 |

Copiá y completá en tu hoja, con tres decimales:

- En 0,50 la sorpresa promedio es 1,000. En 0,65 es ____ y en 0,35 es ____. p va a ____.
- Desde ahí falta medir solo ____, porque ____. Da ____.
- p frena en ____, porque ____.
- Sin contar, sé que el fondo está entre ____ y ____.

Guardá la hoja para el chequeo.

La idea de repetir hasta que el error deja de bajar es de [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), de Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: reglas para un solo número entre 0 y 1, tablas y ejemplos propios. Que la *cross-entropy* no baja de la que dan las proporciones reales está en Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §3.7, solo enlace.
