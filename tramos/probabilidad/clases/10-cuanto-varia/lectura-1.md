# Contar los caminos (9 min)

Caso **ficticio**. Vera juega al básquet. En los entrenamientos embocó 140 de sus últimos 200 tiros libres: 70 de cada 100. Hoy tira una tanda de cuatro. ¿Cuántos va a embocar?

No hay una sola respuesta. Pueden ser 0, 1, 2, 3 o 4. Lo que sí se puede calcular es qué tan seguido pasa cada cosa si repite la tanda muchas veces.

## Qué suponemos

1. **La misma probabilidad en los cuatro tiros:** 0,70. Sale de su registro.
2. **Tiros independientes:** haber embocado o errado no cambia la probabilidad del siguiente.

Son supuestos, no datos. En la lectura 3 vas a ver un caso real donde uno no se cumple.

## Dieciséis caminos

El árbol abre cada tiro en dos: A si acierta, F si falla. Cada camino, de izquierda a derecha, es una tanda posible.

![Árbol de cuatro tiros con dieciséis caminos. Cada tiro se abre en A, acierto, o F, falla. Al final de cada camino está la cantidad de aciertos: un camino termina con 4, cuatro con 3, seis con 2, cuatro con 1 y uno con 0.](img/arbol-cuatro-tiros.svg)

Contá los finales. Con exactamente dos aciertos hay seis: AAFF, AFAF, AFFA, FAAF, FAFA y FFAA. Son seis maneras distintas de llegar al mismo resultado.

## Cuánto pesa cada camino

Pensá en 10.000 tandas en las que todo sale justo como el promedio, y seguí AAFF. En 7.000 emboca el primero. De esas, en 4.900 emboca también el segundo. De esas, en 1.470 falla el tercero. De esas, en **441** falla el cuarto.

Con probabilidades, 0,7 × 0,7 × 0,3 × 0,3 = 0,0441.

AFAF tiene los mismos cuatro números en otro orden, así que pesa lo mismo. Todos los caminos con dos aciertos pesan 441. Los que tienen otra cantidad de aciertos pesan distinto.

| Aciertos | Caminos | Tandas por camino | Tandas de 10.000 |
|---|---|---|---|
| 0 | 1 | 81 | 81 |
| 1 | 4 | 189 | 756 |
| 2 | 6 | 441 | 2.646 |
| 3 | 4 | 1.029 | 4.116 |
| 4 | 1 | 2.401 | 2.401 |

La última columna suma 10.000: están todas las tandas. Así, P(exactamente 3 aciertos), la probabilidad de que emboque justo tres, es 0,4116: unas 41 de cada 100 tandas.

## Dos cosas para mirar

- **El camino que más pesa no da el resultado más frecuente.** AAAA es el camino con más tandas, 2.401. Pero a tres aciertos se llega por cuatro caminos, y juntos suman más.
- **Si olvidás contar los caminos, la suma lo muestra.** Con un solo camino por fila, las cinco filas suman 4.141 en vez de 10.000.

Esta tabla, que dice cuánto le toca a cada cantidad de aciertos cuando se repite un intento con la misma probabilidad y de forma independiente, se llama **distribución binomial** (*binomial distribution*).

> **Fuente:** repetir un intento con dos resultados, la misma probabilidad y sin que uno influya en el otro, y sumar los caminos del árbol, está contado con palabras propias a partir de [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), §3.2, páginas 96 y 97, de Charles M. Grinstead y J. Laurie Snell, versión del 4 de julio de 2006, GFDL. En inglés, solo enlace. Vera, sus números y el dibujo son propios.
