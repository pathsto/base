# Un promedio con pesos distintos (9 min)

Una acción puede salir bien muchas veces y mal unas pocas. Para resumirla en un número hay que tener en cuenta cuánto se gana o se pierde cada vez y también qué tan seguido pasa.

## Un caso resuelto

Caso **ficticio**. Un puesto de empanadas trabaja los sábados en una plaza. En su cuaderno están anotados los últimos 100 sábados:

| Cómo estuvo el sábado | Cuántos de los 100 | Qué dejó cada uno |
|---|---|---|
| Seco | 60 | ganó 500 pesos |
| Llovizna | 30 | ganó 100 pesos |
| Tormenta | 10 | perdió 800 pesos |

**Primero, con sábados contados.** Sumamos lo que dejaron los 100. Lo que se pierde va con signo menos.

- 60 sábados secos: 60 × 500 = 30.000
- 30 con llovizna: 30 × 100 = 3.000
- 10 con tormenta: 10 × (−800) = −8.000

En total, 30.000 + 3.000 − 8.000 = 25.000 pesos. Repartidos entre 100 sábados, dan **250 pesos por sábado**.

**Después, con probabilidades.** Si los próximos sábados se parecen a los del cuaderno, podemos usar esas proporciones como probabilidades. P(seco) se lee «probabilidad de que el sábado sea seco» y vale 60 de cada 100, o sea 0,60. Cada resultado se multiplica por su probabilidad y se suma todo:

0,60 × 500 + 0,30 × 100 + 0,10 × (−800) = 300 + 30 − 80 = **250**

Es la misma cuenta: dividir por 100 al final o al principio da igual. Ese número se llama **valor esperado** (*expected value*).

## Tres controles antes de creerle a la cuenta

1. **Están todos los resultados.** Las probabilidades suman 1: 0,60 + 0,30 + 0,10. Si suman menos, falta un caso. Si suman más, hay alguno contado dos veces.
2. **Cada pérdida lleva su signo.** Si anotás 800 en vez de −800, la tormenta aparece como el mejor día.
3. **Cada resultado pesa lo que le toca.** Promediar 500, 100 y −800 como si fueran igual de frecuentes da cerca de −67. Haría creer que el puesto pierde plata.

## Qué dice y qué no dice el 250

El nombre confunde. Ningún sábado del cuaderno dejó 250 pesos: dejaron 500, 100 o −800. El valor esperado **no es lo que va a pasar el próximo sábado, ni lo más frecuente**. Es el promedio al que se acerca una cantidad grande de sábados.

También depende de lo que supusimos. Los 100 sábados son pasados. Si el puesto se muda, cambia los precios o entra en una época de más tormentas, hay que rehacer la cuenta con otros números.

> **Fuente:** que el valor esperado es el promedio al que se acercan muchas repeticiones, y que puede no coincidir con ningún resultado posible, está contado con palabras propias a partir de la [Introducción a la ciencia de datos, §14.6](https://rafalab.dfci.harvard.edu/dslibro/variables-aleatorias.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace. El puesto y sus números son propios.
