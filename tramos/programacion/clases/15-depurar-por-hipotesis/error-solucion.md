# Qué dice cada valor

Casos ficticios. Corregiría **K, N, Q y R**.

## Canoas

| Llamada | Esperado | Devuelve | Con `- 300` al final de la línea 4 |
| --- | --- | --- | --- |
| `canoas(1, 0)` | 800 | 800 | 500 |
| `canoas(2, 3)` | 1600 | 1900 | 1600 |
| `canoas(4, 1)` | 2400 | 3300 | 3000 |

**J es correcta.** 2 × 500 = 1000 es lo que corresponde en ese punto. Lo que falla en este caso nace después.

**K es falsa.** Arregla `canoas(2, 3)`, rompe `canoas(1, 0)`, que andaba, y no arregla `canoas(4, 1)`. Compensa el síntoma de un caso. Firmaría: «Con `- 300`, `canoas(2, 3)` da 1600, pero `canoas(1, 0)` da 500 y se espera 800. El bug es que la línea 4 cobra el seguro por hora».

**L es correcta.** El seguro se suma una sola vez, al final o al principio. Las dos dan 800, 1600 y 2400.

## Pasos

| Al terminar la vuelta | `dia` | `veces` esperado | `veces` que se ve |
| --- | --- | --- | --- |
| 1 | 300 | 0 | 1 |
| 2 | 200 | 0 | 1 |
| 3 | 400 | 1 | 2 |

**M es correcta.** Hay un solo día y no tiene anterior. Se espera 0 y devuelve 1. Un caso con una sola vuelta deja muy poco para buscar.

**N es falsa.** Los dos valores son ciertos. Lo que no se sostiene es la conclusión: que no coincida en la vuelta 2 dice que nace en la 2 **o antes**. En la 1 ya se veía 1 y se esperaba 0. En la 2, 200 no supera a 300 y no se suma nada, como corresponde. Firmaría: «Al terminar la vuelta 1 se ve 1 y se esperaba 0. La falla nace en la vuelta 1, porque `anterior` empieza en 0 y el primer día lo supera».

**O es correcta.** En la primera vuelta `0 > 0` da `False` y el bug no llega a notarse.

Restar 1 al final tampoco corrige: `[300, 200, 400]` daría 1, pero `[]` daría −1 y `[0, 500]`, 0. Una corrección posible es empezar con `anterior = None` y comparar solo si `anterior != None`.

## Reparto

| Llamada | Esperado | Devuelve |
| --- | --- | --- |
| `aceptados([20, 5, 30])` | `[20, 5]` | `[5]` |
| `kilos([20, 5])` | 25 | 25 |
| `kilos([5])` | 5 | 5 |
| `cobro([20, 5, 30])` | 250 | 50 |
| `cobro([10, 5, 30])` | 150 | 150 |

**P es correcta.** `kilos` sola da bien con la lista que tendría que recibir. Falta ver cuál recibe.

**Q es falsa.** El 5 se ve en `kilos`, pero nació antes: `aceptados` le pasó `[5]` y la suma de esa lista es 5. Firmaría: «`total` está en 5 porque `kilos` recibe `[5]` en lugar de `[20, 5]`. La falla nace en la línea 4».

**R es falsa.** En `[10, 5, 30]` no hay ningún paquete de 20 kilos justos, y es el único peso que la línea 4 trata mal. Que salga bien era lo esperado con el bug y sin él. Una prueba así no descarta nada. Firmaría: «`cobro([10, 5, 30])` da lo esperado. Para poner a prueba `aceptados` hace falta un paquete de 20».

La corrección es `peso <= 20`. Con ella, `cobro([20, 5, 30])` da 250.

## Qué mirar

Los valores que citan N, Q y R son ciertos. Falla lo que se saca de ellos. Antes de escribir «nace acá» o «queda descartado», preguntate qué se vería si la falla naciera en otro lado.

Los programas, tablas y notas son propios.
