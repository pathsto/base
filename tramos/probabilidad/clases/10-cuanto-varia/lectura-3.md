# Doscientas tandas no calcan la cuenta (11 min)

Un programa sorteó 200 tandas de Vera, el caso **ficticio**, con 70 de cada 100 en cada tiro. Es la primera vez que se corrió:

| Aciertos | Esperado en 200 | Salió | Desvío del conteo |
|---|---|---|---|
| 0 | 1,6 | 4 | 1,3 |
| 1 | 15,1 | 21 | 3,7 |
| 2 | 52,9 | 54 | 6,2 |
| 3 | 82,3 | 72 | 7,0 |
| 4 | 48,0 | 49 | 6,0 |

Ninguna fila coincide justo. En la de 3 faltan diez. ¿Hay un error?

## Cuánto apartarse es normal

Cada tanda termina con 3 aciertos o no. Entonces, contar cuántas de las 200 terminaron así es otra vez contar aciertos: 200 intentos, cada uno con probabilidad 0,4116.

Un árbol de 200 intentos no entra en ninguna hoja. Para estos casos hay un atajo:

**desvío del conteo = √(intentos × probabilidad × (1 − probabilidad))**

Probalo donde ya sabés la respuesta: √(4 × 0,7 × 0,3) = √0,84, lo mismo que dio la tabla larga. Sirve solo para contar cuántas veces pasa algo que pasa o no pasa, en una cantidad fija de intentos. Pide los mismos dos supuestos: igual probabilidad e intentos independientes. Para otros datos, como las personas del taller, hacen falta los cuatro pasos.

Para la fila de 3: √(200 × 0,4116 × 0,5884) = 7,0. Faltaron 10, que son **un desvío y medio**. Un programa calculó qué tan seguido pasa cada cosa en hojas como esta:

- Apartarse **hasta un desvío o dos** es común.
- Que una fila elegida de antemano pase de dos desvíos ocurre en 2 a 5 de cada 100 hojas. Pero mirás cinco filas: alguna pasa de dos en unas 17 de cada 100.
- Que alguna pase de tres ocurre en unas 2 de cada 100. No es imposible. Alcanza para revisar la cuenta, la hoja y los supuestos.

Así que la tabla de arriba no muestra ningún error. Tampoco prueba que todo esté bien: un error chico podría esconderse en esa variación.

## Un caso real donde un supuesto falla

En la NBA, muchas faltas dan dos tiros libres seguidos, desde el mismo lugar y sin defensa. Un estudio revisó 27.765 de esas series, de la temporada 2005/06, **con todos los jugadores juntos**:

| | Entró |
|---|---|
| Primer tiro | 71,91 % |
| Segundo tiro | 76,95 % |

¿Puede ser azar? Si los dos tiros tuvieran la misma probabilidad, 74,43 %, se esperarían unos 20.665 aciertos en cada uno, con un desvío de unos 73. El primero tuvo unos 700 menos y el segundo, unos 700 más: **más de nueve desvíos**. En las otras cuatro temporadas que miraron también entró más el segundo.

La cuenta es aproximada: 74,43 % es el porcentaje de todos juntos, y algunos jugadores embocan mucho más que otros. Con esa mezcla el desvío real es algo menor que 73, así que la conclusión no cambia. El estudio también miró a cada jugador por separado: en promedio, pasan de 68,21 % en el primero a 74,83 % en el segundo.

Los dos tiros no tienen la misma probabilidad. La tabla no dice por qué. Quienes hicieron el estudio proponen que el primer tiro sirve para ajustar la mano y que la pausa ayuda a descansar y concentrarse, pero esos números solos no lo demuestran.

Fijate en la cantidad: con 200 series, una diferencia de cinco puntos se podría confundir con el azar. Con casi 28.000, no.

## Decidí sin ayuda

Vera, ficticia, tiró en la cancha otras 200 tandas. Terminaron con 0, 1, 2, 3 y 4 aciertos: 3, 10, 60, 78 y 49. Su entrenador dice: «Con un acierto se esperaban 15 y hubo 10, un tercio menos. Algo cambió en su tiro». Escribí qué le contestás, con una cuenta. Guardala para el chequeo.

## Para llevarte

- La probabilidad de una cantidad de aciertos es el peso de un camino por la cantidad de caminos que llegan a ella.
- El desvío estándar dice cuánto suele apartarse un resultado del promedio. No es un límite, y cuántos casos quedan adentro depende de la forma de los datos.
- Una simulación no tiene que calcar la cuenta. Medí la diferencia en desvíos del conteo: hasta uno o dos es común. Entre dos y tres es raro en una fila sola, pero no tanto si mirás varias. Más de tres pide revisar.
- La cuenta supone igual probabilidad e intentos independientes. Que un resultado sea compatible con ella no prueba esos supuestos.

> **Fuente:** las series y los porcentajes son de Gur Yaari y Shmuel Eisenmann (2011), [The Hot (Invisible?) Hand](https://doi.org/10.1371/journal.pone.0024532), *PLoS ONE* 6(10), tabla 2, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: se tomaron las series de dos tiros de una temporada, y la cuenta de los desvíos es propia. El atajo del conteo está en la [Introducción a la ciencia de datos, §14.6](https://rafalab.dfci.harvard.edu/dslibro/variables-aleatorias.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0, solo enlace. Las hojas de 200 tandas son propias.
