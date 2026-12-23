# Qué contó cada vuelta

Casos ficticios. Las salidas y los mensajes salen de ejecutar cada programa con Python 3.14.3. Con 3.11.11, 3.12.8 y 3.13.12 salió lo mismo.

## 1. Predecí y corré

| Vuelta | `cantidad` | `dias` | `libros` |
| --- | --- | --- | --- |
| antes del bucle | — | 0 | 0 |
| 1 | 4 | 1 | 4 |
| 2 | 0 | 2 | 4 |
| 3 | 7 | 3 | 11 |
| 4 | 2 | 4 | 13 |
| 5 | 0 | 5 | 13 |

Salen `Días: 5` y `Libros: 13`. `dias` es el contador: suma 1 por vuelta. `libros` junta el total de libros.

**Con la línea 3 adentro** salen `Días: 5` y `Libros: 0`. En cada vuelta `libros` vuelve a 0 y después suma la cantidad de ese día. Al final queda la del último, que fue 0. `dias` no cambia, porque sigue empezando afuera.

**Una lista que esconde la falla:** cualquiera con los cuatro primeros días en 0, como `[0, 0, 0, 0, 6]`. Ahí la suma y el último número coinciden.

**Con las líneas 7 y 8 en el cuerpo** salen diez renglones, dos por vuelta. Los dos últimos son `Días: 5` y `Libros: 13`, los correctos. Mirar solo el final no muestra el problema. Si le agregás espacios nada más que a la línea 8, no corre: `IndentationError: unexpected indent`.

**Con la lista vacía,** el original muestra `Días: 0` y `Libros: 0`. Con la línea 3 adentro sale `Días: 0` y después el programa se detiene con un `NameError`, porque `libros` no existe. El cuerpo no se cumplió nunca, así que nadie lo creó.

No demuestra: que los datos estén bien anotados. Un día cargado dos veces se cuenta dos veces.

## 2. Investigá por qué funciona

| Ya recorridas | Quedan | `altas` |
| --- | --- | --- |
| ninguna | 4 | 0 |
| 12 | 3 | 0 |
| 12, 25 | 2 | 1 |
| 12, 25, 20 | 1 | 2 |
| 12, 25, 20, 9 | 0 | 2 |

Sale `Altas: 2`. El 20 cuenta, porque se pide «20 o más».

**El invariante:** «`altas` es la cantidad de plantas de 20 centímetros o más entre las ya recorridas». Al empezar no se recorrió ninguna y hay 0. En cada vuelta se suma 1 solo si la nueva llega a 20, así que la frase vuelve a valer. Al salir, las recorridas son todas.

**La frase 1** falla en la segunda fila: se dio una vuelta y `altas` es 0. No es un invariante.

**La frase 2** vale en todas las filas, así que es un invariante. Pero no alcanza. Al salir dice que `altas` no pasa de 4, y eso también lo cumpliría un programa que muestra siempre 0. Que una frase sea cierta en cada vuelta no asegura que sirva.

**Lo que disminuye:** las plantas que quedan. No la baja ninguna línea del cuerpo. Lo hace el `for`, que toma la siguiente en cada vuelta.

**El tanque:**

| Vuelta | `litros` desde 6 | `litros` desde 5 |
| --- | --- | --- |
| antes del bucle | 6 | 5 |
| 1 | 4 | 3 |
| 2 | 2 | 1 |
| 3 | 0, sale | −1 |
| 4 | | −3 |

Con 6 termina y sale `Vacío`. Con 5 pasa de 1 a −1 sin valer 0. Desde ahí se aleja y no termina.

Bajar no alcanza: hace falta un piso donde el bucle se detenga. `litros != 0` se detiene en un solo número, y bajando de a 2 se lo puede saltear.

**Termina** con 0 y con los pares positivos: 0, 2, 4, 6… Con 0 no da ninguna vuelta. Con los impares y con los negativos no termina.

**La condición corregida:** `while litros > 0:`. Con 5 da tres vueltas, termina con `litros` en −1 y sale `Vacío`. Termina con cualquier número entero, aunque todavía no evita sacar más litros de los que hay. También vale cualquier otra que pida que `litros` sea mayor que un número fijo, como `litros >= 1`.

No demuestra: que el programa represente bien un tanque. Que termine y que haga lo pedido son dos cosas distintas.

## 3. Líneas mezcladas

**Juego A.** Uno de los órdenes:

```python
ventas = [300, 1500, 1000, 40]
grandes = 0
total = 0
for monto in ventas:
    total = total + 1
    if monto >= 1000:
        grandes = grandes + 1
print("Grandes:", grandes, "de", total)
```

| Vuelta | `monto` | `total` | `grandes` |
| --- | --- | --- | --- |
| antes del bucle | — | 0 | 0 |
| 1 | 300 | 1 | 0 |
| 2 | 1500 | 2 | 1 |
| 3 | 1000 | 3 | 2 |
| 4 | 40 | 4 | 2 |

Sobra `    grandes = 0`, la que tiene espacios. Si la usás como primera línea del cuerpo, sale `Grandes: 0 de 4`: la última venta no llega a 1000 y borra lo anterior.

**Son 12 órdenes.** Las tres tiras que van antes del `for` se pueden poner de 6 maneras, porque ninguna usa lo que dejan las otras. Y `    total = total + 1` puede ir antes del `if` o después de `        grandes = grandes + 1`: son 2 maneras más. 6 × 2 = 12. Entre el `if` y su línea no puede ir: el `if` quedaría sin cuerpo.

**Juego B:**

```python
pedidos = ["té", "café", "té"]
cuenta = {}
for pedido in pedidos:
    if pedido in cuenta:
        cuenta[pedido] = cuenta[pedido] + 1
    else:
        cuenta[pedido] = 1
print(cuenta)
```

| Vuelta | `pedido` | ¿Está? | `cuenta` |
| --- | --- | --- | --- |
| antes del bucle | — | | `{}` |
| 1 | `"té"` | no | `{'té': 1}` |
| 2 | `"café"` | no | `{'té': 1, 'café': 1}` |
| 3 | `"té"` | sí | `{'té': 2, 'café': 1}` |

**Con las dos tiras intercambiadas** se detiene en la primera vuelta con `KeyError: 'té'`. La clave no está, así que va al `else` y ahí intenta sumarle 1 a algo que no existe.

**Admite 2 órdenes:** las dos primeras tiras se pueden intercambiar. Las demás tienen un solo lugar.

No demuestra: que `Té` y `té` se cuenten juntos. Son dos strings distintos y serían dos claves.

## 4. Modificá y creá

**Primer cambio:**

```python
votos = ["plaza", "río", "plaza", "museo", "plaza"]
total = 0
for voto in votos:
    if voto == "plaza":
        total = total + 1
print("Votos:", total)
```

Sale `Votos: 3`. Si nadie vota la plaza, sale `Votos: 0`. Conviene cambiar también el texto del `print`: ahora no son todos los votos.

**Segundo cambio:**

```python
votos = ["plaza", "río", "plaza", "museo", "plaza"]
cuenta = {}
for voto in votos:
    if voto in cuenta:
        cuenta[voto] = cuenta[voto] + 1
    else:
        cuenta[voto] = 1
print(cuenta)
```

| Vuelta | `voto` | ¿Está? | `cuenta` |
| --- | --- | --- | --- |
| antes del bucle | — | | `{}` |
| 1 | `"plaza"` | no | `{'plaza': 1}` |
| 2 | `"río"` | no | `{'plaza': 1, 'río': 1}` |
| 3 | `"plaza"` | sí | `{'plaza': 2, 'río': 1}` |
| 4 | `"museo"` | no | `{'plaza': 2, 'río': 1, 'museo': 1}` |
| 5 | `"plaza"` | sí | `{'plaza': 3, 'río': 1, 'museo': 1}` |

**El invariante:** el valor de cada clave es la cantidad de votos de ese lugar entre los ya recorridos, y un lugar que no es clave todavía no tuvo votos. Al empezar no hay claves ni votos recorridos. En cada vuelta se suma 1 a la clave del voto o se la crea con 1. Al salir, los recorridos son todos.

Con la lista vacía sale `{}`.

**Con la línea del club,** sale primero el diccionario y después el programa se detiene con `KeyError: 'club'`. Nadie lo votó, así que la clave no existe.

**Para ver también los lugares sin votos,** la línea 2 pasa a ser `cuenta = {"plaza": 0, "río": 0, "museo": 0, "club": 0}`. Sale `{'plaza': 3, 'río': 1, 'museo': 1, 'club': 0}`. Un voto para `"bar"` depende de lo demás. Si dejaste el `if` y el `else`, se agrega la clave con 1. Si los sacaste y dejaste solo la suma, el programa se detiene con un `KeyError`. Las dos cumplen el pedido. Cuál conviene depende de si un voto inesperado se acepta o tiene que hacerse notar.

**Con `borrador`** sale `{'plaza': 3, 'río': 2, 'museo': 1}`. Hay una sola lista y dos flechas que llegan a ella. `append` la cambia por dentro, así que el bucle recorre seis votos. No es modificar una lista mientras se recorre: el `append` se cumple antes de que empiece el bucle.

**Una variante posible:**

```python
talles = ["M", "S", "XL", "M", "S", "M"]
cuenta = {"S": 0, "M": 0, "L": 0}
otras = 0
for talle in talles:
    if talle in cuenta:
        cuenta[talle] = cuenta[talle] + 1
    else:
        otras = otras + 1
print(cuenta)
print("Otras:", otras)
```

| Vuelta | `talle` | ¿Está? | `cuenta` | `otras` |
| --- | --- | --- | --- | --- |
| antes del bucle | — | | `{'S': 0, 'M': 0, 'L': 0}` | 0 |
| 1 | `"M"` | sí | `{'S': 0, 'M': 1, 'L': 0}` | 0 |
| 2 | `"S"` | sí | `{'S': 1, 'M': 1, 'L': 0}` | 0 |
| 3 | `"XL"` | no | `{'S': 1, 'M': 1, 'L': 0}` | 1 |
| 4 | `"M"` | sí | `{'S': 1, 'M': 2, 'L': 0}` | 1 |
| 5 | `"S"` | sí | `{'S': 2, 'M': 2, 'L': 0}` | 1 |
| 6 | `"M"` | sí | `{'S': 2, 'M': 3, 'L': 0}` | 1 |

Con la lista vacía salen `{'S': 0, 'M': 0, 'L': 0}` y `Otras: 0`.

Con `["L", "XS", "XL", "L"]` salen `{'S': 0, 'M': 0, 'L': 2}` y `Otras: 2`. Esta lista descubre un programa que reconoce solo la XL como otro talle o que se olvida de la L. Con la lista de la consigna, los dos parecen correctos.

No cumple dejar el `else` con `cuenta[talle] = 1`: aparece `'XL': 1` en el diccionario y no hay un número para las otras. Tampoco empezar con `{}`: falta `'L': 0`.

**El invariante:** la suma de los tres valores más `otras` es la cantidad de prendas ya recorridas. En la fila 4, 1 + 2 + 0 + 1 = 4. Sirve para descubrir prendas perdidas. No dice si cada una fue a su talle: para eso hace falta la otra frase, la del valor de cada clave.

No demuestra: que los talles estén bien escritos. `"m"` va a parar a `otras`.

## 5. El cierre del almacén

No firmaría el informe como está. Con las tres ventas, el programa muestra:

```text
Al abrir: {'pan': 7, 'leche': 3}
Al cerrar: {'pan': 7, 'leche': 3}
```

Al abrir había 9 panes y 4 leches. La línea 2 no guardó una copia: `apertura` y `stock` se refieren al mismo diccionario. Cada venta lo cambia por dentro y se ve por los dos nombres.

**Qué dejó afuera el informe:** con las ventas cargadas cuenta solo el cierre. Los dos renglones los miró juntos con la lista vacía, y sin ventas la apertura y el cierre son iguales.

Lo que dice del bucle es cierto: la lista de ventas no cambia y termina. Lo del `KeyError` vale para esos dos productos, no para cualquier día.

Se puede firmar cualquiera de estas tres, u otra que diga lo mismo:

- «Rechazado. Con tres ventas muestra 7 y 3 al abrir, y había 9 y 4».
- «Autorizado solo para días sin ventas».
- «Autorizado cuando el renglón de la apertura se muestre antes del bucle, se vuelva a probar con ventas, y solo si todos los productos vendidos están en el diccionario». Con ese cambio salen `{'pan': 9, 'leche': 4}` y `{'pan': 7, 'leche': 3}`. El programa entregado sigue sin autorización.

Para corregirlo también sirve escribir otro diccionario en la línea 2, con los mismos números: `apertura = {"pan": 9, "leche": 4}`.

También es cierto que el programa se detiene si se vende algo que no está, y que puede dar un número negativo si se vende más de lo que había. Son objeciones válidas a «cualquier día». Solas, no encuentran la falla de la apertura.

No demuestra: que el stock anotado sea el que había en los estantes.

Los programas, tablas y dictámenes son propios.
