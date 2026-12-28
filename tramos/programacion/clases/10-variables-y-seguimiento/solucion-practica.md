# Qué cambió en cada línea

Casos ficticios. Las salidas y los mensajes salen de ejecutar cada programa con Python 3.14.3. Con 3.11.11, 3.12.8 y 3.13.12 salió lo mismo. Con una versión más vieja puede cambiar el texto de los errores.

## 1. Predecí y corré

| Línea | `hojas` | `usadas` | `quedan` | Sale |
| --- | --- | --- | --- | --- |
| 1 | 120 | — | — | |
| 2 | 120 | 35 | — | |
| 3 | 120 | 35 | 85 | |
| 4 | 120 | 35 | 85 | `Quedan 85` |
| 5 | 120 | 85 | 85 | |
| 6 | 120 | 85 | 85 | `Quedan 85` |
| 7 | 120 | 85 | 35 | |
| 8 | 120 | 85 | 35 | `Quedan 35` |

En las filas 5 y 6, `usadas` y `quedan` valen 85 las dos. Es una coincidencia: 35 + 50 y 120 − 35. Python Tutor puede dibujar las dos flechas hacia un mismo 85: Python puede volver a usar un número que ya tiene. Eso no ata los nombres. En la línea 7 se mueve solo `quedan`.

**Lo que creyó:** que al cambiar `usadas` también cambia `quedan`. La línea 3 ya se cumplió. Para ver 85, 35 y 35, la línea 7 tiene que ir antes de la 6. Decir que la 6 va después de la 7 es el mismo programa. También sirve llevar la línea 4 abajo de la 7: la primera salida pasa a ser la de la 6.

**Sin comillas,** Python busca un nombre `Quedan`, con mayúscula, que no existe. Se detiene en la línea 4 y no llega a salir nada:

```text
NameError: name 'Quedan' is not defined. Did you mean: 'quedan'?
```

No demuestra: que el programa sirva con otras cantidades. Con 100 hojas usadas en la línea 2, por ejemplo, la última salida sería `Quedan -30`.

## 2. Investigá qué cambia

| Después de la línea | `inicio` se refiere a | `fin` se refiere a |
| --- | --- | --- |
| 1 | un 8 | — |
| 2 | ese 8 | ese mismo 8 |
| 3 | un 12 | el 8 de antes |
| 4 | ese 12 | un 20 |
| 5 | el string `"cerrado"` | ese 20 |

Sale `cerrado 20`.

**Cuántos 8:** en Python, uno, con dos flechas. En la máquina habría dos, uno en cada casillero.

**Con las líneas 2 y 3 intercambiadas** sale `cerrado 24`. `inicio` ya vale 12 cuando `fin` lo toma, y 12 + 12 es 24.

**Para que `fin` termine en 30** va un 13. Si la línea 1 da *n*, `inicio` pasa a *n* + 4 y `fin` termina en *n* + *n* + 4. Con 30, dos veces *n* es 26.

**Con `inicio = "8"`** se detiene en la línea 3, la primera que mezcla ese string con un número. No sale nada:

```text
TypeError: can only concatenate str (not "int") to str
```

La línea 2 se cumple sin problemas: un nombre puede referirse a un string.

**La frase corregida:** «La línea 5 mueve solo `inicio`. `fin` se refiere al 20 que calculó la línea 4, y nadie volvió a hacer esa cuenta».

No demuestra: que dos nombres se refieran siempre al mismo objeto cuando valen lo mismo. Acá lo asegura `fin = inicio`, no que los dos valgan 8.

## 3. Líneas mezcladas

**Juego A.** Admite un solo orden:

```python
texto = input("Minutos: ")
minutos = int(texto)
minutos = minutos + 10
segundos = minutos * 60
print(segundos)
```

| Línea | `texto` | `minutos` | `segundos` | Entra o sale |
| --- | --- | --- | --- | --- |
| 1 | `"5"` | — | — | entra `5` |
| 2 | `"5"` | 5 | — | |
| 3 | `"5"` | 15 | — | |
| 4 | `"5"` | 15 | 900 | |
| 5 | `"5"` | 15 | 900 | sale `900` |

Sobra `minutos = texto + 10`. En lugar de la que tiene `int`, se detiene con `TypeError: can only concatenate str (not "int") to str`, porque `texto` es un string.

Es el único que muestra `900`. Si la línea 4 va antes de la 3, el programa corre sin errores y sale `300`: multiplica antes de agregar la espera. Lo mismo pasa si `minutos = minutos + 10` queda al final de todo. Cualquier otro orden usa un nombre que todavía no existe y se detiene. Que un orden corra no quiere decir que cumpla.

**Juego B.** Admite dos:

```python
precio = 200
cantidad = 3
total = precio * cantidad
precio = 250
print("Antes", total, "ahora", precio * cantidad)
```

| Línea | `precio` | `cantidad` | `total` | Sale |
| --- | --- | --- | --- | --- |
| 1 | 200 | — | — | |
| 2 | 200 | 3 | — | |
| 3 | 200 | 3 | 600 | |
| 4 | 250 | 3 | 600 | |
| 5 | 250 | 3 | 600 | `Antes 600 ahora 750` |

El otro empieza con `cantidad = 3` y sigue con `precio = 200`. Ninguna de esas dos usa lo que deja la otra. `total` necesita a las dos, y tiene que calcularse antes de que `precio` pase a 250.

No demuestra: que el juego A cumpla con cualquier entrada. Con `5 min` se detiene con un `ValueError`.

## 4. Dibujá, modificá y creá

**Dibujá y achicá.**

| Mesas | 1 | 2 | 3 | 4 | 25 |
| --- | --- | --- | --- | --- | --- |
| Personas | 4 | 6 | 8 | 10 | 52 |

**El dibujo que lo contradice** es el de 3 mesas: entran 8, no 9. El de 1 también: entran 4, no 3. Con 2 mesas coincide por casualidad.

**La regla:** 2 personas por mesa, más 2. Cada mesa tiene un lugar de cada lado largo de la fila, y las dos puntas suman uno cada una. Multiplicar 4 por 25 da 100 y cuenta lados donde las mesas se tocan.

```python
mesas = int(input("Mesas: "))
personas = mesas * 2 + 2
print("Personas:", personas)
```

Con 3 muestra `Personas: 8` y con 25, `Personas: 52`. Con 0 muestra `Personas: 2`, y está mal: sin mesas no hay puntas. La regla vale desde 1 mesa.

No demuestra: qué pasa si las mesas se juntan de otra forma, por ejemplo en dos filas.

| Línea | `precio` | `personas` | `total` | `descuento` | Entra o sale |
| --- | --- | --- | --- | --- | --- |
| 1 | 1200 | — | — | — | |
| 2 | 1200 | 3 | — | — | entra `3` |
| 3 | 1200 | 3 | 3600 | — | |
| 4 | 1200 | 3 | 3600 | 500 | |
| 5 | 1200 | 3 | 3100 | 500 | |
| 6 | 1200 | 3 | 3100 | 500 | sale `A pagar: 3100` |

**La modificación:** la línea 4 pasa a ser `descuento = 300 * personas`. Con 3 sale `A pagar: 2700` y con 1, `A pagar: 900`. También sirve cambiar solo la línea 5 por `total = total - 300 * personas`, aunque `descuento` queda sin usar.

**Con 0 personas** el original muestra `A pagar: -500` y la versión nueva, `A pagar: 0`. El problema es el primero: le debería plata a quien no compró nada. Una sola prueba con 3 no lo muestra.

**El total de antes:** `print("Sin descuento:", total)` puede ir entre la 3 y la 4, o entre la 4 y la 5. Antes de la 3, `total` no existe. Después de la 5, `total` ya es otro. También sirve volver a calcularlo: `total + descuento` después de la 5, o `precio * personas` en cualquier lugar después de la 2.

**Una variante posible:**

```python
total = 0
ronda = int(input("Ronda 1: "))
total = total + ronda
print("Total:", total)
ronda = int(input("Ronda 2: "))
total = total + ronda
print("Total:", total)
```

| Línea | `total` | `ronda` | Entra o sale | Con letras: `total` | Con letras: `ronda` |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | — | | 0 | — |
| 2 | 0 | 12 | entra `12` | 0 | *a* |
| 3 | 12 | 12 | | *a* | *a* |
| 4 | 12 | 12 | sale `Total: 12` | *a* | *a* |
| 5 | 12 | 7 | entra `7` | *a* | *b* |
| 6 | 19 | 7 | | *a* + *b* | *b* |
| 7 | 19 | 7 | sale `Total: 19` | *a* + *b* | *b* |

Con 0 y 5 salen `Total: 0` y `Total: 5`. También vale empezar sin el 0 y escribir `total = ronda` después de la primera entrada. No vale sumar la segunda ronda sin haber guardado antes la primera: cuando `ronda` pasa a 7, ya no hay cómo recuperar el 12.

Después de la línea 3, `total` y `ronda` valen 12 y las dos flechas pueden llegar al mismo objeto. La línea 5 mueve solo `ronda`.

La tabla con letras lo asegura para cualquier par de números enteros escritos con cifras. Las tres pruebas solas no.

No demuestra: qué hacer si alguien escribe otra cosa. `doce` detiene el programa con un `ValueError`.

## 5. La recaudación

No firmaría el informe como está. Con 10 vendidas y 2 devueltas:

| Línea | `entradas` | `precio` | `recaudado` | `devueltas` | Entra o sale |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | — | — | — | entra `10` |
| 2 | 10 | 800 | — | — | |
| 3 | 10 | 800 | 8000 | — | |
| 4 | 10 | 800 | 8000 | 2 | entra `2` |
| 5 | 8 | 800 | 8000 | 2 | |
| 6 | 8 | 800 | 8000 | 2 | sale `Entradas: 8` |
| 7 | 8 | 800 | 8000 | 2 | sale `Recaudado: 8000` |

Quedaron 8 entradas, que son 6400. La línea 3 calculó con las 10 de ese momento y no se vuelve a hacer cuando `entradas` cambia. Las conversiones con `int` están bien: el problema es el orden.

**Qué tenían en común las pruebas:** cero devoluciones. Con 0, la línea 5 deja `entradas` como estaba y la falla no se nota.

Se puede firmar cualquiera de estas tres, u otra que diga lo mismo:

- «Rechazado. Con 10 y 2 muestra 8000 y quedaron 6400».
- «Autorizado solo para funciones con entradas a 800 y sin devoluciones».
- «Autorizado cuando la línea 3 pase a ir después de la 5 y se vuelva a probar con devoluciones, y solo con entradas a 800». Con ese cambio, 10 y 2 dan `Entradas: 8` y `Recaudado: 6400`. También sirve restar `devueltas * precio`. El programa entregado sigue sin autorización.

El precio está fijo en la línea 2. También vale objetar «cualquier función» por eso, pero esa objeción sola no encuentra la falla de las devoluciones.

No se sostiene aprobarlo porque la cantidad de entradas sale bien: el pedido tiene dos partes. Tampoco rechazarlo por las conversiones.

No demuestra: qué pasa si las devueltas son más que las vendidas. El programa no lo controla y mostraría un número negativo.

Los programas, tablas y dictámenes son propios.
