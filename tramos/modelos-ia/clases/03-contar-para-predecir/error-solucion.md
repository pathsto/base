# Qué dice la tabla de sopa y pan

Caso ficticio. Corregiría **K, N, O y R**. Las salidas son de Python 3.14.3.

| Actual | Cuentas | Total | Proporciones |
| --- | --- | --- | --- |
| `hoy` | `hay` 2 | 2 | 1 |
| `hay` | `sopa` 2, `pan` 1 | 3 | 2/3 ≈ 0,67 y 1/3 ≈ 0,33 |
| `sopa` | `y` 1, `<fin>` 1 | 2 | 1/2 = 0,5 cada una |
| `y` | `hoy` 1, `mañana` 1 | 2 | 1/2 = 0,5 cada una |
| `pan` | `y` 1 | 1 | 1 |
| `mañana` | `hay` 1 | 1 | 1 |
| `<fin>` | ninguna | 0 | no hay |

**J es correcta.** 2 + 3 + 2 + 2 + 1 + 1 = 11. Con `<fin>`, cada palabra tiene exactamente un token detrás.

**K es falsa.** `hay` salió 3 veces y en una le siguió `pan`: la proporción es 1/3, cerca de 0,33. El 11 es el total de la tabla entera. Con 11, la fila de `hay` sumaría 3/11. Firmaría: «Después de `hay`, la proporción de `pan` es 1 de 3».

**L es correcta.** La tabla tiene seis palabras distintas más `<fin>`: siete filas. Con `Hoy` se suma una, y esa fila tiene una cuenta. L y Q hablan del mismo cambio y las dos valen.

**M es correcta.** Sin `<fin>`, la última `sopa` no tiene nada detrás. Queda `y` 1, y la proporción de `y` pasa de 0,5 a 1. La fila suma 1 en los dos casos, y así se pierde el dato de que una vez el texto terminó ahí sin que ningún control avise.

**N es falsa.** `<fin>` participa de un solo par, `sopa` → `<fin>`. La fila de `hay` no lo tiene, así que `pan` sigue en 1/3. M y N hablan del mismo cambio, y solo cambia la fila del token que quedaba último. Firmaría: «Si `<fin>` no se agregara, la fila de `hay` sería la misma».

**O es falsa.** La fila de `<fin>` no tiene cuentas, así que `total` vale 0. La función llega a `return 0 / total` y se detiene con `ZeroDivisionError: division by zero`. Devuelve `0.0` si el par no apareció y la fila **sí** tiene cuentas, por ejemplo con `"hay"` y `"mañana"`. Firmaría: «Se detiene con un `ZeroDivisionError`, porque no hay ningún par que empiece con `<fin>`».

**P es correcta.** `proporciones` divide adentro del bucle, y con una fila vacía el bucle no da ninguna vuelta. O y P usan la misma fila y difieren en si la división llega a hacerse.

**Q es correcta.** `Hoy` y `hoy` son dos strings distintos. Cada uno queda con una cuenta, `hay`, y 1/1 = 1.

**R es falsa.** La suma puede descubrir una falla al dividir, pero no dice si los pares están bien contados. En esta tabla lo están, y eso no sale de la suma: si alguien guarda por error lo que viene antes en lugar de lo que sigue, cada fila dividida por su total también suma 1. Alcanza con ese caso para refutar el «así que». Firmaría: «Las filas suman 1, así que pasan ese control. Los pares y las proporciones los comprobé haciendo a mano la fila de `hay`».

## Qué mirar

K usa un número verdadero, 11, para el grupo equivocado. N supone que un cambio en el final toca todas las filas. O junta «no apareció» con «no hubo ninguna oportunidad». R toma un control que hay que hacer y le pide más de lo que da.

El texto, las tablas y las notas son propios.
