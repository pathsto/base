# Ordenar una carta por vez

Caso ficticio. Las cartas llegan en un **mazo** tapado, una encima de otra. Al lado se arma una **fila** destapada, que empieza vacía. Al final, todas las cartas tienen que estar en la fila, de menor a mayor. Si hay iguales, van juntas.

```
1  Mientras queden cartas en el mazo:
2      Tomá la primera del mazo: es la nueva
3      Poné el dedo al final de la fila
4      Mientras haya una carta a la izquierda del dedo y sea mayor que la nueva:
5          Pasá el dedo al otro lado de esa carta
6      Poné la nueva donde está el dedo
7  Fin
```

Esta es la **hoja de ordenar**. Hay una repetición adentro de otra: por cada carta nueva, el dedo puede moverse varias veces. La línea 4 pregunta dos cosas. Si a la izquierda del dedo no hay ninguna carta, la respuesta es no y no se compara nada.

```mermaid
flowchart TD
  accTitle: Diagrama de la hoja de ordenar
  accDescr: De Salida se pasa a la pregunta ¿Quedan cartas en el mazo? Con no se llega a Fin. Con sí se toma la nueva, se pone el dedo al final y se pregunta si hay una carta a la izquierda y es mayor. Con sí el dedo pasa al otro lado y se vuelve a esa pregunta. Con no se pone la nueva y se vuelve a la primera pregunta.
  ini([Salida]) --> p{"1. ¿Quedan cartas en el mazo?"}
  p -- no --> fin([7. Fin])
  p -- sí --> t["2 y 3. Tomá la nueva. Dedo al final"]
  t --> q{"4. ¿Hay una a la izquierda y es mayor?"}
  q -- sí --> d["5. Pasá el dedo"]
  d --> q
  q -- no --> c["6. Poné la nueva"]
  c --> p
```

## El mazo 6, 2, 9, 4

| Nueva | Qué comparo | Fila al volver a la línea 1 | Quedan en el mazo |
| --- | --- | --- | --- |
| | | vacía | 4 |
| 6 | nada | 6 | 3 |
| 2 | 6 | 2, 6 | 2 |
| 9 | 6 | 2, 6, 9 | 1 |
| 4 | 9, 6, 2 | 2, 4, 6, 9 | 0 |

Son 0 + 1 + 1 + 3 = 5 comparaciones. Con la 4 pregunto por la 9 y por la 6, que son mayores, y también por la 2. Esa última respuesta es no y frena el dedo: también se cuenta.

Si la carta de la izquierda es **igual** a la nueva, no es mayor. El dedo se frena y la nueva queda a la derecha de su igual.

## Completá la razón

El invariante de la línea 1 tiene dos partes: **la fila está ordenada** y **tiene todas las cartas que ya salieron del mazo**. Copiá y completá en papel:

- Vale al empezar porque ____.
- Se conserva porque, cuando el dedo se frena, las cartas que quedaron a su derecha son todas ____ que la nueva, y las de la izquierda, si hay, son ____.
- Cuando el mazo se vacía, las dos partes juntas dicen que ____.

Falta qué disminuye. Acá hay dos repeticiones, así que hacen falta dos cantidades. En la de afuera bajan las cartas del mazo. Buscá cuál baja en la de adentro y escribila.

Una trampa: «ordenada» no quiere decir «en su lugar definitivo». Después de la tercera vuelta la fila era 2, 6, 9. Mirá dónde terminó la 6.

En los textos técnicos este procedimiento se llama **insertion sort**. En español también vas a leer «ordenamiento por inserción».

Adaptación de colaboradores de Wikipedia, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751), introducción, y [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), «Algorithm» y «Relation to other sorting algorithms», en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, dedo y cartas en lugar de posiciones, hoja, diagrama y ejemplo propios.
