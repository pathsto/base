# Qué descubre cada caso

Casos ficticios. Las salidas y los mensajes salen de ejecutar cada programa con Python 3.14.3. Con 3.9.6, 3.11.11, 3.12.8 y 3.13.12 salió lo mismo.

## 1. El límite y a cada lado

Las tres pruebas del mensaje pasan: `300 300`, `500 500` y `None None`. Los seis casos:

| Kilos | Frase del pedido que decide | Esperado | Predicción | Devuelve |
| --- | --- | --- | --- | --- |
| 1 | hasta 2 | 300 | 300 | 300 |
| 2 | hasta 2 | 300 | 300 | 300 |
| 3 | de 3 a 10 | 500 | 500 | 500 |
| 9 | de 3 a 10 | 500 | 500 | 500 |
| 10 | de 3 a 10 | 500 | `None` | `None` |
| 11 | más de 10 | `None` | `None` | `None` |

**El contraejemplo** es 10. Si leíste bien la línea 4, tu predicción ya no coincidía con lo esperado antes de correr.

**La corrección:** la línea 4 pasa a ser `if kilos <= 10:`. También sirve `if kilos < 11:`, porque los kilos son enteros. Los seis casos y los tres del mensaje coinciden.

**Los tres cambios**, desde la función corregida:

| Cambio | Lo descubre | Se espera | Devuelve |
| --- | --- | --- | --- |
| línea 2, `kilos < 2` | 2 | 300 | 500 |
| línea 2, `kilos <= 3` | 3 | 500 | 300 |
| línea 4, `kilos <= 11` | 11 | `None` | 500 |

Cada uno lo descubre un caso solo. Las pruebas del mensaje, con 1, 5 y 12, no descubren ninguno de los tres. Tampoco descubrían la falla original.

El 1 y el 9 no descubrieron nada acá. Con enteros, la regla cambia entre 2 y 3, y otra vez entre 10 y 11. Esos cuatro valores alcanzan para rodear los dos cambios. Si tu tabla tiene solo esos cuatro, también sirve.

No demuestra: qué pasa con 0 kilos o con números negativos. El pedido empieza en 1.

## 2. ¿Cuál de las cuatro?

En negrita, lo que no coincide.

| Lista | Esperado | `frio_a` | `frio_b` | `frio_c` | `frio_d` |
| --- | --- | --- | --- | --- | --- |
| `[15, 8, 12]` | 2 | 2 | 2 | 2 | 2 |
| `[8, 15, 7]` | 1 | **3** | 1 | 1 | 1 |
| `[15, 12]` | 0 | 0 | 0 | **2** | 0 |
| `[10, 9]` | 2 | 2 | 2 | 2 | **1** |
| `[]` | 0 | 0 | 0 | 0 | 0 |

- `frio_a` se queda con el **último** día frío. Lo muestra una lista con dos o más.
- `frio_c` devuelve la cantidad de días cuando no hubo ninguno frío. Lo muestra una lista que no esté vacía y no tenga días fríos.
- `frio_d` cuenta el 10 como frío. Lo muestra un 10 antes del primer día frío, o un 10 en una lista sin días fríos.
- `[15, 8, 12]` y `[]` no descubren a ninguna. Eso se sabe después de correr. Contra otra versión equivocada, la vacía podía servir.

**El mínimo es dos.** Por ejemplo, `[10, 9, 8]` descubre a `frio_a`, que da 3, y a `frio_d`, que da 1. Se espera 2. Después, `[15, 12]` descubre a `frio_c`. También sirven `[10]`, que descubre a `frio_c` y a `frio_d`, y `[8, 15, 7]`.

Con una sola no se puede. Para descubrir a `frio_c` no tiene que haber ningún día frío, y para descubrir a `frio_a` tiene que haber al menos dos. Ninguna lista cumple las dos cosas.

Usar el mínimo no es una obligación. Con una prueba por sospecha se entiende mejor qué salió mal.

**La que pasó todo es `frio_b`.** Con las pruebas se puede afirmar: «Con esas cinco listas devuelve lo pedido». La razón para cualquier lista: cada vez que el bucle está por dar otra vuelta, `dia` es la cantidad de días recorridos y ninguno tuvo menos de 10 grados. Si aparece uno, es el primero, y se devuelve su número. Si la lista se termina, no hubo ninguno y se devuelve 0. Esa razón sale de leer el programa.

No demuestra: qué pasa si en la lista viene algo que no es un número.

## 3. Dos sugerencias con explicación

**El barrio.** Las tres pruebas son ciertas: `plaza`, `río` y `río`. «Funciona en todos los casos» no sale de ahí.

El límite es el empate, donde la diferencia de votos es 0. A cada lado, la plaza gana por uno o el río gana por uno:

| Lista | Diferencia | Esperado | Devuelve |
| --- | --- | --- | --- |
| `["plaza", "plaza", "río"]` | plaza por 1 | `plaza` | `plaza` |
| `["plaza", "río"]` | 0 | `empate` | **`plaza`** |
| `["río", "plaza", "río"]` | río por 1 | `río` | `río` |

**El contraejemplo más corto** es `[]`. El pedido dice que sin votos es empate, y devuelve `plaza`. No hay una lista más corta. El más corto con votos es `["plaza", "río"]`, o al revés.

**Con `"museo"`** se detiene con `KeyError: 'museo'`. No es un contraejemplo: el pedido dice que se vota entre la plaza y el río, y no qué hacer con otra cosa. Va como pregunta.

**Un informe posible:**

> No cumple. Con `["plaza", "río"]` se espera `empate`, porque el pedido dice «si tienen la misma cantidad», y devuelve `plaza`.
> Con `[]` pasa lo mismo.
> Falta preguntar qué hacer con un voto para otro lugar.

**El taller.** Salen `0 0`, `0 100` y `200 200`. La que no coincide es la segunda, y **la prueba está mal**. «Las primeras 8 horas no llevan recargo»: con 8 se espera 0. El recargo empieza en la novena.

**Con el cambio propuesto** pasan las pruebas de 7 y de 8, y ahora falla la de 10, que era correcta: devuelve 300 y corresponde 200. La función original cumplía en los tres casos. El cambio la rompe para obedecer a una prueba equivocada.

**Un juego que sirve:**

| Horas | Esperado | Por qué |
| --- | --- | --- |
| 7 | 0 | un lado |
| 8 | 0 | el límite, incluido entre las primeras 8 |
| 9 | 100 | el otro lado, la primera hora con recargo |
| 12 | 400 | lejos, para ver que se suma por cada hora |

No demuestra: qué pasa con media hora de más.

## 4. Las pruebas primero

El pedido tiene dos límites. Uno está escrito: 3 días. El otro sale de una cuenta: el tope de 400 se alcanza justo con 11 días, porque (11 − 3) × 50 = 400.

| `multa_una` | Esperado | Por qué |
| --- | --- | --- |
| 0 | 0 | devolvió en término |
| 3 | 0 | límite |
| 4 | 50 | primer día que se cobra |
| 10 | 350 | un día antes del tope |
| 11 | 400 | la cuenta da justo el tope |
| 12 | 400 | la cuenta da 450 y se corta |

| `multa_total` | Esperado | Por qué |
| --- | --- | --- |
| `[]` | 0 | vacía |
| `[5]` | 100 | una sola |
| `[5, 5]` | 200 | repetidas: son dos devoluciones distintas |
| `[5, 2, 6]` | 250 | mezcla, con una sin multa en el medio: 100 + 0 + 150 |
| `[20, 20]` | 800 | dos veces el tope |

**Qué devolvería cada persona:**

| Persona | Prueba que la separa | Esperado | Devolvería |
| --- | --- | --- | --- |
| 1, cobra todos los días | 4 | 50 | 200 |
| 2, sin tope | 12 | 400 | 450 |
| 3, tope a la suma | `[20, 20]` | 800 | 400 |
| 4, solo la primera | `[5, 5]` | 200 | 100 |
| 5, pregunta «menos de 3» | ninguna | | |

El 11 no separa a la persona 1 ni a la 2: las dos dan 400. `[5, 5]` no separa a la 3, porque la suma no llega al tope.

**La persona 5 no se puede separar.** Solo cambia qué hace con 3 días justos: en lugar de devolver 0, calcula (3 − 3) × 50, que también es 0. Con cualquier otro número hace lo mismo que pide el pedido. No hay contraejemplo porque no hay error. Es otra manera de escribir un programa que cumple, y ninguna prueba correcta tiene que rechazarla. Si probaste varios casos y anotaste «no encontré ninguno», tu respuesta es válida y dice hasta dónde llegaste. Lo que permite pasar de «no encontré» a «no hay» es la cuenta.

**Un programa posible:**

```python
def multa_una(dias):
    if dias <= 3:
        return 0
    monto = (dias - 3) * 50
    if monto > 400:
        return 400
    return monto
def multa_total(atrasos):
    total = 0
    for dias in atrasos:
        total = total + multa_una(dias)
    return total
print(multa_una(3), 0)
print(multa_una(4), 50)
print(multa_una(10), 350)
print(multa_una(11), 400)
print(multa_una(12), 400)
print(multa_total([]), 0)
print(multa_total([5, 2, 6]), 250)
print(multa_total([20, 20]), 800)
```

El tuyo puede ser distinto. Para comprobar tu trabajo:

1. Cada esperado se justifica con una frase del pedido o con una cuenta.
2. Tenés 3 y 4 días para el primer límite, y 10, 11 y 12 para el segundo. Sin el 10, no se descubre un programa que cobra el tope un día antes.
3. Tenés la lista vacía y una con dos devoluciones o más.
4. Tenés una lista cuya multa total, según el pedido, pasa de 400. Sin eso, la persona 3 no se descubre.
5. Las personas 1 a 4 fallan en al menos una prueba tuya, con el valor que calculaste.
6. Tu programa pasa las pruebas de las dos tablas de arriba.

**Lo que queda.** Por ejemplo: no se probaron listas largas ni días negativos. Una pregunta posible: ¿un libro devuelto antes de tiempo puede llegar como un número negativo?

## 5. La medalla

No firmaría el informe. Con `[20, 30, 40, 0]` se espera `True`, porque entrenó tres días seguidos, y devuelve `False`.

| Después de | `seguidos` |
| --- | --- |
| 20 | 1 |
| 30 | 2 |
| 40 | 3 |
| 0 | 0 |

**Lo que el informe hizo bien:** lo esperado de las seis pruebas es correcto y las seis coinciden.

**Lo que no se sostiene:** «Usé todos los tipos de caso. Queda aprobada para cualquier lista». En sus tres pruebas de `True`, los días seguidos llegan hasta el final de la lista. Un programa que solo mira cómo **termina** la lista pasa las seis. Faltaba el caso que separa a ese programa del correcto. La lista de tipos ayuda a empezar. No reemplaza la pregunta «si estuviera mal, ¿dónde se notaría?».

Se puede firmar cualquiera de estas dos, u otra que diga lo mismo:

- «Rechazada. Con `[20, 30, 40, 0]` devuelve `False` y el pedido espera `True`».
- «Autorizada solo para listas en las que cada racha de tres días o más llega hasta el último día». Cumple, pero es una condición difícil de asegurar.

No alcanza con pedir más pruebas sin decir cuáles. Tampoco se sostiene rechazarla porque `[20, 20, 20]` y `[20, 30, 40]` se parecen: que sobre una prueba no la hace falsa.

No demuestra: en qué línea está la falla ni que sea la única.

Los programas, tablas, informes y dictámenes son propios.
