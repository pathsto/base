# Cuando el promedio todavía no se ve (8 min)

Caso **ficticio**. Una empresa de mudanzas rompe un vidrio en 2 de cada 100 viajes, y reponerlo cuesta 500 pesos. El valor esperado del gasto es de 10 pesos por viaje: 0,02 × 500.

Una persona de la empresa revisa sus últimos 50 viajes. No hubo ningún vidrio roto, así que el gasto promedio fue 0. ¿Está mal el 10?

## Con 50 viajes, qué promedios pueden salir

El promedio de 50 viajes no puede dar cualquier número. Cada vidrio roto suma 500 pesos, que repartidos entre 50 son 10. Entonces el promedio salta de a 10.

La tabla muestra qué tan seguido pasa cada cosa. La calculó un programa escrito para esta clase, con dos supuestos: la probabilidad es la misma en todos los viajes y que se rompa un vidrio en uno no cambia lo que pasa en otro.

| Vidrios rotos en 50 viajes | Gasto promedio por viaje | De cada 100 tandas de 50 viajes |
|---|---|---|
| 0 | 0 | 36 |
| 1 | 10 | 37 |
| 2 | 20 | 19 |
| 3 o más | 30 o más | 8 |

Los números de la última columna están redondeados al entero.

La primera fila se puede hacer con la calculadora. Un viaje sale sin roturas con probabilidad 0,98. Para que salgan bien los 50, se multiplica 0,98 por sí mismo 50 veces: da cerca de 0,36.

Más de un tercio de las tandas no tiene **ninguna** rotura. En esas tandas el gasto promedio es 0, y el valor esperado sigue siendo 10.

## Con más viajes, el promedio se acerca

El mismo programa buscó entre qué valores cae el promedio en al menos 95 de cada 100 tandas:

| Viajes por tanda | Entre qué promedios cae |
|---|---|
| 50 | 0 y 30 |
| 500 | 4 y 17 |
| 5.000 | 8,1 y 12 |

Cuando lo que puede pasar es **poco frecuente y caro**, hacen falta muchas repeticiones para que el promedio se parezca al valor esperado. En 50 viajes se espera una sola rotura. Que haya una más o una menos cambia todo el promedio.

De ahí salen dos cuidados. Una tanda corta sin fallas no muestra que el riesgo sea cero. Y una tanda corta con dos o tres no muestra que la cuenta esté mal. En los dos casos, la prueba es débil porque hay pocos casos.

## Para decidir

Otra persona revisa 50 viajes suyos y encuentra 3 vidrios rotos. Dice: «El promedio fue 30, así que el 10 está mal». Pensá qué le contestarías y con qué fila de la primera tabla. Después seguí con el chequeo.

## Para llevarte

- El valor esperado suma cada resultado por su probabilidad, con las pérdidas en negativo.
- Es el promedio de muchas repeticiones. No es lo más probable ni lo que va a pasar la próxima vez.
- Quien junta muchos casos parecidos e independientes mira el promedio. Quien tiene uno solo mira también si puede pagar la peor pérdida.
- Con fallas poco comunes, treinta o cincuenta casos pueden dar un promedio muy lejos del valor esperado sin que haya ningún error.

> **Fuente:** que el promedio se acerca al valor esperado a medida que aumentan las repeticiones está en la [Introducción a la ciencia de datos, §14.6](https://rafalab.dfci.harvard.edu/dslibro/variables-aleatorias.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace. El caso y las dos tablas son propios.
