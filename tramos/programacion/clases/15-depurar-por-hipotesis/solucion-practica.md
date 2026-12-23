# Qué descartó cada mirada

Casos ficticios. Las salidas y los valores salen de ejecutar cada programa con Python 3.9 a 3.14. En las seis versiones salió lo mismo.

Tus hipótesis pueden ser otras. Sirven si dicen un lugar, el valor que se vería y el que las descarta.

## 1. Tres hipótesis y una mirada

| Hipótesis, con `[400, 300, 100]` | Si es cierta, se ve | La descarta | Se vio | Qué queda |
| --- | --- | --- | --- | --- |
| A. `sumar` da mal | `total` distinto de 800 | `total` en 800 | 800 | descartada |
| B. `contar` da menos de 3 | `cuantos` menor que 3 | `cuantos` en 3 | 2 | sigue en pie |
| C. `contar` da 3 y no se descuenta | `cuantos` en 3 y, después de la línea 16, `total` en 800 | `cuantos` distinto de 3 | 2 | descartada |

**Una sola mirada** entre las líneas 14 y 15 decide entre las tres:

```python
    print("total", total, "cuantos", cuantos)
```

Sale `total 800 cuantos 2`. Si `cuantos` hubiera sido 3, para C hacía falta otra mirada, después de la línea 16.

**Se ve** en la línea 17, que devuelve 850. **Nace** en la línea 9: cuenta solo los libros de más de 100, y el pedido los cuenta todos. El tercero cuesta 100 justos.

**Otra lista que tiene que fallar:** cualquiera con 3 libros o más en la que menos de 3 pasen de 100. Con `[90, 80, 70]` se espera 240 − 200 + 50 = 90 y devuelve 290.

**Con `cuantos >= 2`** la segunda prueba da 650, como se espera. La primera, que andaba, da 550 en lugar de 750. Arregla el síntoma.

**La corrección.** Sirven estas dos, y cumplen igual con cualquier lista del pedido:

- Sacar la línea 9 y dejar `cuantos = cuantos + 1` con ocho espacios.
- Escribir `if precio > 0:`. Vale porque el pedido dice que todos los precios son mayores que 0.

Con cualquiera de las dos salen 750, 650 y 90. `if precio >= 100:` arregla la prueba que falló y no la de `[90, 80, 70]`.

No demuestra: qué hacer con un libro regalado, de precio 0. El pedido no lo admite.

## 2. Partir una cuenta larga

| Valor, con 20 y 10 | Esperado | Se ve |
| --- | --- | --- |
| `comida` | 6000 + 2000 = 8000 | 8000 |
| `bebida` | 1000 + 300 = 1300 | **1600** |
| `subtotal` | 9300 | **9600** |
| `vajilla` | 600 | 600 |
| `total`, antes del descuento | 9900 | **10200** |
| `total`, después | 8900 | **9200** |

**Un recorrido posible:**

| Mirada | Hipótesis | La descarta | Se vio | Qué queda |
| --- | --- | --- | --- | --- |
| `subtotal` | nace en las líneas 2 a 6 | 9300 | 9600 | líneas 2 a 6 |
| `comida` | nace en las líneas 2 a 4 | 8000 | 8000 | líneas 5 y 6 |
| `bebida` | nace en la línea 5 | 1300 | 1600 | línea 5 |

`subtotal` es una buena primera mirada porque junta la mitad de la cuenta. Empezar por `bebida` también es válido si leíste el código y sospechás de ella. Acertar en la primera depende de la sospecha. Si no la tenés, partir asegura que cada mirada descarta bastante.

**Sobre `vajilla`.** Después de ver mal `subtotal`, no sabías nada de ella. `subtotal` no la usa. No estaba descartada: había un error seguro antes, y podía haber otro después. Recién se comprueba cuando corregís y el resultado final coincide, o si la mirás.

**Con 10 y 10** la línea 5 usa `adultos` donde va `chicos`, y los dos valen lo mismo. El error no cambia ningún valor.

**`return total - 300`** da 8900 con 20 y 10. Con 10 y 10 da 5900, y se espera 6200. Los 300 de diferencia salían de cobrar 30 por diez personas de más. Con otro grupo, la diferencia es otra.

**La corrección** es `bebida = adultos * 50 + chicos * 30`. Para `fiesta(5, 8)` se espera 1500 + 1600 + 250 + 240 + 260 = 3850. El programa sin corregir devolvía 3760: con más chicos que adultos, cobraba de menos. Las tres pruebas dan 6200, 8900 y 3850.

No demuestra: qué pasa con grupos sin personas adultas, que el pedido no menciona.

## 3. En qué vuelta

| Vuelta | `puntos` | Esperado | Se ve | Con la línea 6 corregida |
| --- | --- | --- | --- | --- |
| 1 | 5 | 5 | 5 | 5 |
| 2 | 3 | 8 | 8 | 8 |
| 3 | 10 | 28 | **18** | 28 |
| 4 | 4 | 32 | **22** | 32 |
| 5 | -40 | 0 | **-18** | **-8** |
| 6 | 6 | 6 | 6 | 6 |
| 7 | 10 | 26 | **16** | 26 |
| 8 | 2 | 28 | **18** | 28 |

**Por mitades:** en la vuelta 4 se espera 32 y se ve 22, así que hay un error en la 4 o antes. En la 2 coincide. En la 3 se espera 28 y se ve 18. En esa vuelta `puntos` es 10 y la línea 6 pregunta `10 > 10`. El pedido dice «10 o más»: va `puntos >= 10`. También sirve `puntos > 9`, porque son enteros. Las pruebas dan 24, 28 y **−1**.

**Iván.** Es cierto que la diferencia que se ve al final nace después de la vuelta 6, y su camino lleva a la vuelta 7, donde falla la misma línea. No es cierto que de la 1 a la 6 no haya errores: la 3 ya venía mal. En la 5 las dos cuentas quedaron por debajo de 0, y la 6 arrancó de 0 en ambas. Que un valor coincida no aprueba todas las vueltas anteriores.

**El segundo bug.** Una hipótesis: «el piso de 0 se aplica al empezar la vuelta siguiente y no al terminar esta. Si es cierta, con `[4, -5]` se ve 4 y después −1. La descarta ver 0 en la vuelta 2». Se ve −1. Nace en el lugar que ocupan las líneas 4 y 5: preguntan antes de sumar. Después de la última mano ya no hay otra vuelta que lo arregle.

La lista larga pasa por −8 en la vuelta 5, pero la 6 lo lleva a 0. Para que el resultado muestre este bug, la última mano tiene que dejar el total por debajo de 0.

**Dos correcciones que cumplen:**

- Mover el `if total < 0:` con su línea al final del cuerpo, después de sumar.
- Dejarlo donde está y repetirlo después del bucle, con cuatro espacios, antes del `return`.

Con la primera, el total nunca queda por debajo de 0 al terminar una vuelta. Con la segunda puede quedar, pero se corrige antes de usarlo: al empezar la vuelta siguiente o al salir. El resultado es el mismo con cualquier lista. La primera se lee mejor y deja que los valores del medio coincidan con el pedido.

Las tres pruebas dan 24, 28 y 0. No demuestra: que no haya un tercer error. Las pruebas que hiciste coinciden y tenés una razón para cada corrección.

## 4. Tu registro completo

Con `[1, 2, 3, 4, 1]` se espera 200 × 4 + 50 = 850. No llega a 1000, así que no se dona nada.

| Hipótesis | Si es cierta, se ve | La descarta | Se vio | Qué queda |
| --- | --- | --- | --- | --- |
| `donar` descuenta cuando no corresponde | `donar(850)` distinto de 850 | 850 | 850 | descartada para ese valor |
| `recaudar` junta de más | en `caja`, `total` distinto de 850 | 850 | 1000 | sigue en pie |
| `cuota` no reconoce a quien ya vino | `cuota(1, [1])` distinto de 50 | 50 | 50 | descartada para ese caso |
| `recaudar` le pasa a `cuota` una lista incompleta | en la vuelta 5, antes de la línea 9, `vistas` distinta de `[1, 2, 3, 4]` | `[1, 2, 3, 4]` | `[]` | sigue en pie |

Una buena primera mirada es `total` en `caja`, entre las líneas 17 y 18. Separa lo que junta de lo que dona.

**Se ve** en `donar`, que descuenta 100 cuando no había que donar. Hace bien su cuenta: recibió 1000. **Nace** en la línea 8. `vistas = []` está adentro del bucle, así que en cada vuelta la lista vuelve a estar vacía y ninguna pulsera figura como ya vista.

**Otra lista que fallaba:** cualquiera con una pulsera repetida. Con `[7, 7]` se espera 250 y devolvía 400.

**La corrección:** mover `vistas = []` arriba del `for`, con cuatro espacios. También vale otra escritura que recuerde las pulseras durante todo el recorrido, por ejemplo con un diccionario. Comparala con esta tabla:

| Lista | Esperado | Sin corregir |
| --- | --- | --- |
| `[4, 8]` | 400 | 400 |
| `[1, 2, 3, 4, 5]` | 900 | 900 |
| `[1, 2, 3, 4, 1]` | 850 | **900** |
| `[]` | 0 | 0 |
| `[7, 7, 7]` | 300 | **600** |
| `[7, 9, 7]` | 450 | **600** |
| `[1, 2, 3, 4, 5, 1]` | 950 | **1100** |

**A quien propone `return donar(total) - 50`:** da 850 con la lista que falló. Con `[4, 8]` da 350 y con `[1, 2, 3, 4, 5]` da 850, y las dos andaban. Con `[7, 7, 7]` da 550. Resta un número que solo sirve para un caso.

**Para comprobar tu entrega:**

1. Las hipótesis están escritas antes de mirar, cada una con su valor.
2. Al menos una quedó descartada, y el valor que anotaste la contradice de verdad.
3. Distinguís dónde se ve de dónde nace.
4. Tu corrección da los siete resultados de la tabla.
5. No quedó ningún `print` de los que agregaste para mirar.

## 5. Un informe para firmar

No firmaría «corregida para cualquier lista». Con `[-60, -55]` se espera 5 y el programa corregido devuelve −50 − (−60) = 10.

**Lo que el informe hizo bien.** Cada hipótesis dice qué valor la descarta. Encontró el lugar: `alta` empieza con un número que no está en la lista. Cambió una sola cosa, sacó los `print` y repitió las pruebas. Sus cuatro resultados son ciertos.

**Lo que no se sostiene.** La corrección cambia un número inventado por otro. La causa sigue ahí: falla con cualquier lista en la que todas las temperaturas estén por debajo de −50. Las pruebas repetidas no lo podían mostrar, porque ninguna llega tan abajo. Tampoco buscó la misma causa en otra línea. `mas_baja` empieza en 50: con `[60, 70]` se espera 10 y devuelve 20.

Se puede firmar cualquiera de estas dos, u otra que diga lo mismo:

- «Rechazada. Con `[-60, -55]` devuelve 10 y el pedido espera 5».
- «Autorizada solo si en cada lista hay al menos una temperatura de −50 o más y al menos una de 50 o menos. El pedido no lo asegura: hay que preguntarlo».

En la lectura 3, empezar en 10 estaba bien porque el pedido decía que los puntos iban de 0 a 10. Acá el pedido no pone límites.

**Una corrección que no depende de un número elegido:**

```python
def mas_alta(grados):
    alta = None
    for g in grados:
        if alta == None:
            alta = g
        if g > alta:
            alta = g
    return alta
```

En la primera vuelta, `alta` pasa a ser la primera temperatura. Desde ahí siempre es una de la lista. `mas_baja` se corrige igual, con `<`.

No demuestra: que el sensor mida bien.

Los programas, registros, informes y dictámenes son propios.
