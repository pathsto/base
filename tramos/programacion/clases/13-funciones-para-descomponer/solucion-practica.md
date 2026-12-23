# Qué entra, qué vuelve y qué depende de qué

Casos ficticios. Las salidas y los mensajes salen de ejecutar cada programa con Python 3.14.3. Con 3.11.11, 3.12.8 y 3.13.12 salió lo mismo.

## 1. Predecí y corré

| Paso | Línea | Adentro de qué función | Qué pasa | Sale |
| --- | --- | --- | --- | --- |
| 1 | 1 | ninguna | existe `precio` | |
| 2 | 5 | ninguna | existe `total` | |
| 3 | 8 | ninguna | `envio` se refiere a 500 | |
| 4 | 9 | ninguna | llama a `total`: `cantidad` es 9 y `envio` es 500 | |
| 5 | 6 | `total` | llama a `precio`: `cantidad` es 9 | |
| 6 | 2 | `precio` | `9 >= 10` da `False` | |
| 7 | 4 | `precio` | devuelve 900 | |
| 8 | 6 | `total` | `monto` es 900 | |
| 9 | 7 | `total` | devuelve 1400 | |
| 10 | 9 | ninguna | `print` recibe el 1400 | `A: 1400` |

Python Tutor puede mostrar más pasos, porque marca también la entrada y la salida de cada llamada. Importa que el orden de las líneas sea el mismo.

Salen `A: 1400`, `B: 800` y `500`.

**En la línea 10,** el `envio` de adentro vale 0, que es el segundo argumento. El de afuera sigue en 500. Son dos nombres que se escriben igual.

**Con `print(monto)` al final** salen las tres líneas de antes y el programa se detiene con un `NameError`: `monto` existía solo adentro de `total`.

**Con `print` en lugar de `return`** en la línea 7 salen cinco líneas:

```text
1400
A: None
800
B: None
500
```

La función muestra la cuenta y devuelve `None`. Primero sale el `1400`, porque Python tiene que terminar la llamada antes de cumplir el `print` de afuera.

**Con `total(10)`** sale `A: 1400` y se detiene en la línea 10:

```text
TypeError: total() missing 1 required positional argument: 'envio'
```

Que afuera exista un `envio` no alcanza: el parámetro se llena con un argumento.

No demuestra: qué pasa con cantidades negativas. El pedido no lo dice.

## 2. Investigá qué cambia afuera

Salen `300` y `[100, 200, 50]`.

| Momento | Flechas |
| --- | --- |
| Apenas empieza `anotar(pedidos)` | `pedidos` y `lista` van a la misma lista |
| Apenas termina la línea 2, en la llamada de la línea 8 | `cuenta` sigue en el 300; `monto` pasó a un 350 |

Al empezar cada llamada, el parámetro se refiere al mismo objeto que el argumento. La clase 10 lo mostró con dos nombres: `copia = reserva` no hace otro 40. La clase 12 lo mostró con una lista. Lo que sigue es distinto:

- La línea 2 **mueve un nombre**. Calcula un 350 y la flecha de `monto` pasa a ese número. El 300 no cambia y `cuenta` sigue ahí.
- La línea 5 no mueve ninguna flecha: **cambia el objeto**. La lista cambia por dentro. Como `pedidos` se refiere a esa misma lista, el cambio se ve desde afuera.

**Para que salga `350`:** la línea 8 pasa a ser `cuenta = recargo(cuenta)`. También sirve cambiar la línea 10 por `print(recargo(cuenta))`.

**Con `pedidos = anotar(pedidos)`** la última salida es `None`. `anotar` no tiene `return`. La lista cambió, pero `pedidos` ya no se refiere a ella.

**Con `lista = lista + [50]`** la última salida es `[100, 200]`. `+` arma otra lista y la asignación mueve solo `lista`. Es lo mismo que pasó con `monto`.

**La frase corregida:** «En los dos casos, el parámetro se refiere al mismo objeto que el argumento. Hacer que el nombre de adentro se refiera a otra cosa no cambia nada afuera. Cambiar el objeto por dentro, con `append` o con `cuenta[clave] = valor`, sí. Un número no se puede cambiar por dentro».

No demuestra: que siempre convenga evitar `append` adentro de una función. Muestra que hay que saber si la función cambia lo que recibe.

## 3. Reconstruí funciones ajenas

**Juego A.** Admite dos órdenes. Este es uno:

```python
def multa(dias):
    if dias <= 7:
        return 0
    extra = dias - 7
    return extra * 20
print(multa(7), multa(10))
```

En el otro, `extra = dias - 7` va antes del `if`. La cuenta se hace siempre, aunque a veces no se use, y el resultado es el mismo. La línea de la llamada va siempre al final, porque antes `multa` no existe.

Sobra `    print(extra * 20)`. En lugar del `return`, salen `60` y después `0 None`.

Hay un orden que muestra `0 60` y no cumple: poner `return extra * 20` antes del `if`. Con 7 y con 10 coincide, pero con 5 días devuelve −40.

**Juego B.** Admite tres. Este es uno:

```python
def sumar(minutos):
    total = 0
    for m in minutos:
        total = total + m
    return total
def aviso(total):
    if total > 60:
        return "Largo"
    return "Corto"
total = sumar([20, 30, 25])
print(aviso(total))
```

La suma es 75 y sale `Largo`. Las flechas:

```text
total = sumar(...)  →  sumar
print(aviso(total)) →  aviso
print(aviso(total)) →  total = sumar(...)
```

Cada punto va después de los que necesita. Eso deja tres órdenes: `sumar`, `aviso` y las dos líneas; `aviso`, `sumar` y las dos líneas; o `sumar`, la línea de la suma, `aviso` y el `print`. Entre las dos funciones no hay flecha, y por eso se pueden cambiar de lugar.

Adentro de cada función hay un solo orden que cumple. Otros también muestran `Largo` con esta lista. Por ejemplo, si `return "Corto"` queda al final de `sumar`, no se cumple nunca, y `aviso` devuelve `None` cuando la suma es 60 o menos.

`aviso(60)` devuelve `"Corto"` y `aviso(61)`, `"Largo"`. «Pasan de 60» deja afuera el 60.

No demuestra: que la suma esté bien con cualquier lista. Para eso hay que leer la función, no solo su salida.

## 4. Modificá y dividí tu plan

**La modificación:**

```python
def aviso(total, limite):
    if total > limite:
        return "Largo"
    return "Corto"
```

La última línea pasa a ser `print(aviso(total, 60))`. Las tres pruebas devuelven `"Corto"`, `"Largo"` y `"Corto"`.

**Una división posible de la rifa:**

```python
def sumar(ventas):
    total = 0
    for v in ventas:
        total = total + v
    return total
def contar_grandes(ventas):
    cuantas = 0
    for v in ventas:
        if v >= 1000:
            cuantas = cuantas + 1
    return cuantas
def premio(total, grandes):
    if total < 5000:
        return 0
    return grandes * 500
ventas = [1000, 3001, 999]
total = sumar(ventas)
grandes = contar_grandes(ventas)
print(total)
print(grandes)
print(premio(total, grandes))
```

Ninguna función llama a otra: no hay flechas entre ellas. Las líneas del final son las que necesitan a las tres.

| Llamada | Devuelve |
| --- | --- |
| `sumar([1000, 3001, 999])` | 5000 |
| `sumar([])` | 0 |
| `contar_grandes([999, 1000])` | 1 |
| `contar_grandes([])` | 0 |
| `premio(4999, 3)` | 0 |
| `premio(5000, 3)` | 1500 |

| Lista | Se juntó | Ventas de 1000 o más | Premio |
| --- | --- | --- | --- |
| `[1000, 3001, 999]` | 5000 | 2 | 1000 |
| `[1000, 3000, 999]` | 4999 | 2 | 0 |
| `[]` | 0 | 0 | 0 |

La venta de 999 está a propósito. Sin ella, un programa que cuenta todas las ventas, o que suma solo las grandes, parecería correcto.

**Con lápiz:** esta división recorre la lista dos veces. Con 4 ventas son 8 visitas y con 8, 16. Si la lista se duplica, las visitas también. Una sola función que sume y cuente en la misma vuelta haría 4 y 8.

**Tu división puede ser otra.** Por ejemplo, `premio(ventas)` puede llamar a `sumar` y a `contar_grandes`. Es válida, tiene dos flechas y recorre la lista cuatro veces si afuera también se piden los otros dos datos. Para comprobar la tuya:

1. Da las nueve salidas de la tabla.
2. Cada función se puede describir en una frase que diga qué recibe y qué devuelve.
3. Las que otras necesitan devuelven su resultado con `return`. No alcanza con que lo muestren.
4. Cada función usa solo sus parámetros, lo que crea adentro y las funciones a las que llama. Se prueba sola, o después de las que necesita.
5. Tus pruebas de cada función incluyen los bordes que le tocan: 999 y 1000 para la que cuenta, y 4999 y 5000 para la del premio. La que suma se prueba con alguna venta chica.
6. El número de recorridos que anotaste coincide con los `for` que se cumplen.

Un programa con una sola función o con ninguna también puede dar las nueve salidas. En ese caso pasa estas pruebas, pero no cumple la consigna de probar cada parte sola.

**La función propuesta:** `es_grande(venta)` se puede defender o descartar. A favor: el borde de 1000 queda en un lugar y se prueba con dos números, sin armar listas. En contra: es una comparación que ya se lee bien en el `if`, y se usa una sola vez. Cuenta la razón que des.

No demuestra: que tu división sea la mejor. Demuestra que cumple y que se puede comprobar por partes.

## 5. La cabaña

No firmaría el informe como está. `a_pagar` recibe primero las personas y se las pasa a `estadia` en el lugar de las noches. Con 2 personas y 7 noches:

| | Calcula | Tenía que calcular |
| --- | --- | --- |
| `estadia` | 2 × 1000 + 7 × 200 = 3400 | 7 × 1000 + 2 × 200 = 7400 |
| `descuento` | 500 | 500 |
| `a_pagar(2, 7)` | 2900 | 6900 |

**Por qué no se notó:** la prueba del programa entero usó 3 y 3. Con los dos números iguales, cambiarlos de lugar no cambia nada. Con cualquier otro par da mal. Los argumentos se reparten por posición, no por cómo se llaman afuera.

Lo que dice el informe sobre `estadia` y `descuento` es cierto: solas, dan bien. Lo que falla es la unión, y la única prueba de la unión no podía mostrarlo.

Se puede firmar cualquiera de estas tres, u otra que diga lo mismo:

- «Rechazado. Con 2 personas y 7 noches da 2900 y corresponde 6900».
- «Autorizado solo cuando hay tantas personas como noches».
- «Autorizado cuando la línea 8 diga `estadia(noches, personas) - descuento(noches)` y se pruebe con dos números distintos». El programa entregado sigue sin autorización.

No se sostiene rechazarlo porque `a_pagar` recibe los datos en otro orden que `estadia`. Es incómodo, pero no es la falla: con la línea 8 corregida, funciona. Tampoco por el borde de 7, que está probado.

No demuestra: qué pasa con 0 personas o 0 noches. El encargo no lo dice.

Que dos nombres pueden referirse a la misma lista se explica con palabras propias a partir de [Preguntas frecuentes de programación](https://docs.python.org/es/3.14/faq/programming.html), de la Python Software Foundation. Solo enlace. Los programas, tablas y dictámenes son propios.
