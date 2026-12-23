# El pedido decide

Casos ficticios. Corregiría **J, O, Q y R**.

## Ascensor

| Personas | Esperado | Devuelve | Con `personas <= 7` |
| --- | --- | --- | --- |
| 5 | `True` | `True` | `True` |
| 6 | `True` | `False` | `True` |
| 7 | `False` | `False` | `True` |

**J es falsa.** Una prueba habla de su caso y no de los que están al lado. Con 6 se espera `True`, porque 6 es el máximo permitido, y devuelve `False`. Firmaría: «Con 5 y con 7 devuelve lo pedido; 6 es justo donde cambia la regla y falta probarlo».

**K es correcta.** Con 6 las dos cosas dan `True`. Ese error lo muestra el 7. Un mismo caso descubre una falla y deja pasar otra.

**L es correcta.** `sube(6)` devuelve `False` y el pedido dice que sube. Veinte aciertos no borran ese caso.

## Caja

| Lista | Esperado | Devuelve |
| --- | --- | --- |
| `[]` | 0 | 0 |
| `[-30]` | -30 | 0 |
| `[100, -30]` | 70 | 100 |

**M es correcta.** Se espera 0 y devuelve 0. Era una prueba que valía la pena hacer, y no encontró nada.

**N es correcta.** Con `[-30]` se espera −30 y devuelve 0. Un contraejemplo corto es más fácil de repetir y de explicar.

**O es falsa.** 100 es lo que devuelve la función. El pedido dice que las devoluciones también se suman: 100 − 30 = 70. Firmaría: «Para `[100, -30]` lo esperado es 70, y devuelve 100: es un contraejemplo».

## Turnos

| Lista | Esperado | Devuelve | Con `return None` al final |
| --- | --- | --- | --- |
| `["Ana", "Ana"]` | `True` | `True` | `True` |
| `["Luz", "Ana", "Ana"]` | `True` | `True` | `True` |
| `["Ana", "Luz", "Ana"]` | `False` | `False` | `None` |
| `[]` | `False` | `False` | `None` |

**P es correcta.** En las dos se espera `True`. Hace falta al menos una lista en la que se espere `False`.

**Q es falsa.** El pedido dice dos veces **seguidas**. Ana aparece dos veces, con Luz en el medio, así que se espera `False` y eso devuelve. Lo que estaba mal era la prueba. Firmaría: «Con `["Ana", "Luz", "Ana"]` devuelve lo pedido». En la biblioteca de la lectura 2, una lista con esa forma sí era un contraejemplo, porque allá el pedido era otro.

**R es falsa.** Con la lista vacía el bucle no da ninguna vuelta y se cumple la última línea. Devolvería `None`, y se espera `False`. Firmaría: «Si la última línea fuera `return None`, la prueba con la lista vacía lo mostraría». La vacía no descubría nada en la caja y acá sí.

La función de los turnos no tiene ningún contraejemplo en este cuaderno. Eso no demuestra que esté bien. Para confiar más, sirve una razón: desde la segunda vuelta, `anterior` es la persona que está justo antes en la lista. Así, la comparación encuentra cualquier par seguido.

## Qué mirar

Las notas J y R se resuelven haciendo la prueba que dan por hecha. O y Q, volviendo a leer el pedido. En ninguna hizo falta saber qué línea corregir.

Los programas, tablas y notas son propios.
