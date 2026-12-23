# Qué rama y por qué

Casos ficticios. Las salidas salen de ejecutar cada programa con Python 3.14.3. Con 3.11.11, 3.12.8 y 3.13.12 salió lo mismo.

## 1. Predecí y corré

| Entra | `copias < 10` | `copias < 100` | `precio` | Sale |
| --- | --- | --- | --- | --- |
| 9 | `True` | no se mira | 50 | `Total: 450` |
| 10 | `False` | `True` | 40 | `Total: 400` |
| 99 | `False` | `True` | 40 | `Total: 3960` |
| 100 | `False` | `False` | 30 | `Total: 3000` |

El total de 10 es menor que el de 9. No es una falla del programa: el pedido baja el precio de todas las copias.

**El cartel:** se nota solo con 10. «Hasta 10» incluye el 10, y el programa cobra 40 cada una. La línea 2 pasa a ser `if copias <= 10:`. Con 10 sale `Total: 500`. También sirve `if copias < 11:`, porque las copias son enteras.

**Con `if` en lugar de `elif`,** cambia de 1 a 9. Con 5, por ejemplo, la primera pregunta deja `precio` en 50, la segunda también se cumple y lo pasa a 40. Sale `Total: 200` en lugar de `Total: 250`. De 10 en adelante la primera condición es falsa, así que da igual.

**Con 0** sale `Total: 0` en los dos programas, aunque `precio` termina en 40 en lugar de 50. La salida no alcanza. En Python Tutor se ve el valor.

No demuestra: que esos precios sean los que quiere el local entre borde y borde. Eso lo dice el pedido, no el programa.

## 2. Investigá una negación

| `vigente` | `multa` | original | negación correcta | `not vigente and multa` | `not vigente and not multa` |
| --- | --- | --- | --- | --- | --- |
| `True` | `True` | `False` | `True` | `False` | `False` |
| `True` | `False` | `True` | `False` | `False` | `False` |
| `False` | `True` | `False` | `True` | `True` | `False` |
| `False` | `False` | `False` | `True` | `False` | `True` |

El original presta en un solo caso: vigente y sin multa.

**La negación** se puede escribir `not (vigente and not multa)`. Con De Morgan queda `not vigente or multa`: `not multa` se da vuelta y queda `multa`. También vale `not vigente or not not multa`, que dice lo mismo de una manera más difícil de leer.

**Las propuestas.** `not vigente and multa` se equivoca en la primera fila y en la cuarta. `not vigente and not multa`, en la primera y en la tercera. En esas filas dan `False`, así que el programa prestaría cuando no corresponde. Las dos fallan con carnet vigente y multa, y ese caso solo descarta a ambas.

**La otra biblioteca:** `deuda != 0 or libros >= 3`. Con deuda 0 y 2 libros da `False`: se presta. Con deuda 0 y 3 libros da `True`: no se presta. El 3 es el borde. Escribir `libros > 3` prestaría un cuarto libro. Como los libros son enteros, `libros > 2` también sirve. En la primera parte vale `deuda > 0` si la deuda nunca es negativa. La consigna no lo dice: anotalo como supuesto.

No demuestra: que la regla sea la que quiere la biblioteca. Las cuatro filas aseguran que dos condiciones dan lo mismo, no que el pedido esté bien escrito.

## 3. Líneas mezcladas

**Juego A.** Admite un solo orden:

```python
edad = int(input("Edad: "))
if edad < 6:
    tarifa = 0
elif edad < 18:
    tarifa = 700
else:
    tarifa = 1400
print("Tarifa:", tarifa)
```

Con 5 sale `Tarifa: 0`; con 6 y con 17, `Tarifa: 700`; con 18, `Tarifa: 1400`.

Sobra `elif edad <= 18:`. Si la usás en lugar de la otra, la única edad que cobra mal es 18: paga 700. Probar con 17 y con 30 no la descubre.

**Juego B.** Admite tres. Este es uno:

```python
total = int(input("Compra: "))
envio = 300
if total >= 4000:
    total = total - 500
if total >= 5000:
    envio = 0
print("A pagar:", total + envio)
```

| Entra | `total >= 4000` | `total` después | `total >= 5000` | `envio` | Sale |
| --- | --- | --- | --- | --- | --- |
| 3999 | `False` | 3999 | `False` | 300 | `A pagar: 4299` |
| 4000 | `True` | 3500 | `False` | 300 | `A pagar: 3800` |
| 5000 | `True` | 4500 | `False` | 300 | `A pagar: 4800` |
| 5500 | `True` | 5000 | `True` | 0 | `A pagar: 5000` |

La tira que se mueve es `envio = 300`. Puede ir primera, segunda o entre los dos bloques, justo antes de `if total >= 5000:`. Nadie usa `envio` hasta ahí. Lo que no puede es ir después de esa rama, porque borraría el 0, ni meterse entre un `if` y su línea corrida.

**Con el envío antes que el descuento** cambia de 5000 a 5499. La pregunta por el envío usa el total sin descontar. Con 5000, sale `A pagar: 4500` en lugar de 4800. Con 5500 o más el envío es gratis en los dos órdenes, y con menos de 5000 no lo es en ninguno.

**Con `elif`**, si la compra llega a 4000 se cumple la primera rama y la segunda ni se mira. El envío no sería gratis nunca: con 5500 saldría `A pagar: 5300`. Son dos decisiones que pueden pasar juntas, y por eso van con dos `if`.

No demuestra: qué pasa con una compra negativa o con centavos. El pedido no lo dice.

## 4. Modificá y creá

**Con «No sube» primero:**

```python
altura = int(input("Altura: "))
if altura < 100 or altura > 140:
    print("No sube")
else:
    print("Sube")
```

Con 99, `No sube`. Con 100 y con 140, `Sube`. Con 141, `No sube`. El `and` pasó a `or`, `>=` a `<` y `<=` a `>`.

**Con `and`** no lo dice nunca. Ningún número es menor que 100 y mayor que 140 a la vez. Con 90 y con 150 sale `Sube`.

**Con un adulto:**

```python
altura = int(input("Altura: "))
adulto = input("¿Con adulto? (si/no): ")
if (altura >= 100 or adulto == "si") and altura <= 140:
    print("Sube")
else:
    print("No sube")
```

| `altura` | `adulto` | Sale | Sin los paréntesis |
| --- | --- | --- | --- |
| 90 | `si` | `Sube` | `Sube` |
| 90 | `no` | `No sube` | `No sube` |
| 120 | `no` | `Sube` | `Sube` |
| 150 | `si` | `No sube` | `Sube` |
| 150 | `no` | `No sube` | `Sube` |

La fila de 120 descarta `adulto == "si" and altura <= 140`, que acierta en las otras cuatro.

Sin los paréntesis, Python une primero el `and`: `altura >= 100 or (adulto == "si" and altura <= 140)`. Entonces 150 entra por el lado izquierdo. También sirve escribirla repitiendo el máximo: `altura >= 100 and altura <= 140 or adulto == "si" and altura <= 140`.

**Una variante posible para el parque:**

```python
viento = int(input("Viento: "))
lluvia = input("¿Llueve? (si/no): ")
if viento >= 60:
    print("Cerrado")
elif viento >= 40 or lluvia == "si":
    print("Con cuidado")
else:
    print("Abierto")
```

| Viento | Lluvia | Sale |
| --- | --- | --- |
| 39 | `no` | `Abierto` |
| 39 | `si` | `Con cuidado` |
| 40 | `no` | `Con cuidado` |
| 59 | `no` | `Con cuidado` |
| 60 | `no` | `Cerrado` |
| 60 | `si` | `Cerrado` |

Las dos filas de 39 muestran lo que cambia la lluvia: sin la segunda, un programa que no la mire parecería correcto. La fila de 60 con lluvia también importa. Si preguntaras primero por «con cuidado», saldría ese aviso y el parque quedaría abierto. Con `elif`, el orden forma parte de la respuesta.

También cumple un programa que pregunte en otro orden, si cada condición dice todo lo que hace falta. Por ejemplo, empezar con `viento < 40 and lluvia == "no"` para `Abierto`, seguir con `elif viento < 60` para `Con cuidado` y dejar `Cerrado` en el `else`. Comparalo con la tabla, no con el texto de esta solución.

**Un solo aviso:** de una cadena `if`, `elif`, `else` se cumple una sola rama, y el `else` recibe todo lo que quedó. Con tres `if` separados habría que asegurar las dos cosas aparte.

No demuestra: qué hacer si alguien contesta `Si` o `sí`. Para Python son strings distintos de `"si"`, y este programa los trata como si no lloviera.

## 5. La mesa reservada

No firmaría el informe como está. Un martes, con 1 persona:

| Condición | Con 1 persona y día 2 |
| --- | --- |
| `personas < 2` | `True` |
| `personas > 8` | `False` |
| `personas < 2 and personas > 8` | `False` |
| `dia == 1` | `False` |
| la condición completa | `False` |

Sale `Reserva`, y con 1 persona no se toman reservas. Un martes con 9 pasa lo mismo. Ningún número es menor que 2 y mayor que 8 a la vez, así que la primera parte no se cumple nunca. El programa solo rechaza los lunes.

**Qué tenían en común las pruebas:** todos los grupos eran de 2 a 8. El 2 y el 8 están bien elegidos, pero son la mitad de cada borde. Faltaban sus vecinos de afuera, 1 y 9. Pasar por las dos ramas tampoco alcanzaba: a «Sin reserva» se llegó solo por el lunes.

Se puede firmar cualquiera de estas tres, u otra que diga lo mismo:

- «Rechazado. Un martes con 1 persona da `Reserva`».
- «Autorizado solo si alguien controla antes que el grupo sea de 2 a 8».
- «Autorizado cuando la línea 3 diga `personas < 2 or personas > 8 or dia == 1` y se pruebe con 1 y con 9 un día que no sea lunes». El programa entregado sigue sin autorización.

No se sostiene rechazarlo porque faltan paréntesis. Python une primero el `and`, y con paréntesis alrededor de esa parte falla igual. Tampoco por los lunes: ese lado funciona.

No demuestra: qué pasa con un día 0 u 8. El encargo dice que no se escriben, y el programa no lo controla.

Los programas, tablas y dictámenes son propios.
