# Qué condición decidió

Casos ficticios. Corregiría **K, N, P y R**. Las salidas son de Python 3.14.3, y con 3.11.11 fueron las mismas.

## Cinta

| Entra | `peso >= 10` | `peso >= 20` | Sale |
| --- | --- | --- | --- |
| 9 | `False` | `False` | `chica` |
| 10 | `True` | no se mira | `mediana` |
| 25 | `True` | no se mira | `mediana` |

**J es correcta.** `10 >= 10` da `True`. Con `>`, el 10 iría a la caja chica.

**K es falsa.** Es cierto que 25 es mayor que 20, pero la línea 4 no se mira: la línea 2 ya dio `True`. Firmaría: «Con 25 sale `mediana`, porque gana la primera condición que se cumple».

**O es correcta.** A la línea 4 solo se llega con menos de 10, y ningún peso menor que 10 llega a 20. Para arreglarlo, la condición de 20 tiene que ir primero. K y O hablan de la misma rama y dicen cosas contrarias: no pueden valer las dos.

## Riego

| `seca` | `noche` | `seca and noche` | Sale | `seca or noche` | `not seca or not noche` |
| --- | --- | --- | --- | --- | --- |
| `True` | `True` | `True` | `Regar` | `True` | `False` |
| `True` | `False` | `False` | `Esperar` | `True` | `True` |
| `False` | `True` | `False` | `Esperar` | `True` | `True` |
| `False` | `False` | `False` | `Esperar` | `False` | `True` |

**L es correcta.** `and` y `or` se separan en la segunda fila y en la tercera, cuando se cumple una sola.

**N es falsa.** La segunda fila y la tercera también dan `Esperar`. El programa, tal como está escrito, es la tercera: la tierra no está seca y es de noche. Firmaría: «`Esperar` sale cuando la tierra no está seca, o no es de noche, o las dos cosas».

**Q es correcta.** `not seca or not noche` es la negación de `seca and noche`, por De Morgan. Si se niega la condición y se intercambian las ramas, cada caso termina en el mismo texto. Cambiar una sola de las dos cosas daría siempre lo contrario.

## Cupón

| Entra | `cupon == 5` | La línea 3 | `precio` | Sale |
| --- | --- | --- | --- | --- |
| 5 | `True` | se cumple | 800 | `Con descuento` y `800` |
| 8 | `False` | se cumple | 800 | `Con descuento` y `800` |
| 3 | `False` | se cumple | 800 | `Con descuento` y `800` |

**M es correcta.** Con 8 la salida es la que se pide. La falla aparece con un cupón que no tendría que descontar.

**P es falsa.** El `or` tiene a la derecha un 8 suelto, que siempre vale como verdadero. Con 3 salen `Con descuento` y `800`. Firmaría: «Con 3 descuenta igual, porque la línea 3 no compara el cupón con 8». La corrección es `if cupon == 5 or cupon == 8:`, y ahí sí sale solo `1000`. La nota cuenta lo que el programa debería hacer, no lo que hace.

**R es falsa.** Con `elif`, la línea 5 se mira solo si la 3 no se cumplió. Con 8 se cumplió, así que sale solo `800`. Firmaría: «Con `elif` desaparece `Con descuento`». Son dos preguntas que tienen que hacerse las dos: la segunda mira el precio que dejó la primera.

## Qué mirar

K y P dan una razón que suena bien. La pregunta que las descubre es la misma: ¿qué condiciones se calcularon, en qué orden y qué dio cada una? Una condición que es verdadera, pero que no se llegó a mirar, no decide nada.

Los programas, tablas y notas son propios.
