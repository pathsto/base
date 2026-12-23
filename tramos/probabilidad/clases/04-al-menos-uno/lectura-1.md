# Lo que se contó dos veces

Caso **ficticio**. Una florería anotó cómo llegaron sus últimos 200 pedidos:

- 40 llegaron tarde.
- 30 llegaron dañados.
- 12 de esos llegaron tarde **y** dañados. Ya están contados en los 40 y también en los 30.

La dueña quiere saber cuántos pedidos tuvieron **al menos un problema**: tarde, dañado o las dos cosas.

## Un caso resuelto

Si sumás 40 + 30, te da 70. Pero los 12 que tuvieron los dos problemas entraron dos veces, una en cada lista. Son 12 pedidos, no 24. Hay que restarlos una vez:

40 + 30 − 12 = **58 pedidos**

El dibujo muestra cada pedido en un solo lugar. A son los que llegaron tarde y B, los dañados.

![Diagrama con dos círculos que se superponen dentro de un rectángulo. Solo en A hay 28 pedidos. En la parte común, 12. Solo en B, 18. Fuera de los dos círculos, 142.](img/dos-conjuntos.svg)

- Solo tarde: 40 − 12 = 28.
- Solo dañado: 30 − 12 = 18.
- Las dos cosas: 12.
- Ninguna: 200 − 58 = 142.

Al sumar las tres partes de adentro, 28 + 12 + 18 = 58. Da lo mismo que antes, y es una buena forma de comprobarlo.

## Con probabilidades

Si elegís al azar uno de esos 200 pedidos, todos con la misma chance de salir, la probabilidad de cada cosa es su parte del total:

| Qué | Cuántos | Se escribe | Vale |
|---|---|---|---|
| Llegó tarde | 40 de 200 | P(A) | 0,20 |
| Llegó dañado | 30 de 200 | P(B) | 0,15 |
| Las dos cosas | 12 de 200 | P(A y B) | 0,06 |
| Al menos una | 58 de 200 | P(A o B) | 0,29 |

La cuenta es la misma que con los pedidos:

**P(A o B) = P(A) + P(B) − P(A y B)**

0,20 + 0,15 − 0,06 = 0,29. En 29 de cada 100 pedidos hubo al menos un problema.

Se llama **regla de la adición** (*addition rule*). Dos cosas para mirar:

- **La «o» incluye las dos cosas.** P(A o B) cuenta los pedidos con un problema y también los que tuvieron los dos. Por eso se lee «al menos una». Si preguntaran por los que tuvieron **exactamente un** problema, serían 28 + 18 = 46 pedidos.
- **A veces no hay nada que restar.** Un pedido no puede llegar antes de las 10 y también después de las 12. Si dos cosas no pueden pasar a la vez, P(A y B) = 0 y alcanza con sumar. Se llaman **excluyentes** (*mutually exclusive*).

## Qué supone esta cuenta

Los números salen de un registro. La cuenta supone que se anotaron todos los pedidos y que las dos listas usan los mismos 200. No supone nada sobre si un problema tiene que ver con el otro: los 12 se contaron.

Que sirva para los pedidos **que vienen** es otra suposición: que las cosas van a seguir más o menos igual.

> **Fuente:** la regla de la adición y la idea de restar lo que se contó dos veces están en Rafael A. Irizarry, [Introducción a la ciencia de datos, §13.5.3](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html#regla-de-la-adici%C3%B3n), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es): solo se enlaza y se cuenta con palabras propias. La florería, sus números y el diagrama son propios.
