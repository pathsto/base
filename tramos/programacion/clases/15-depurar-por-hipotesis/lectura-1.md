# La hipótesis antes de mirar

Caso ficticio. Una verdulería pide: **«El kilo cuesta 100. Desde 10 kilos se descuentan 200. El envío suma 300»**.

```python
def mercaderia(kilos):
    return kilos * 100
def descuento(kilos):
    rebaja = 0
    if kilos >= 10:
        monto = 200
    return rebaja
def cobrar(kilos):
    monto = mercaderia(kilos)
    rebaja = descuento(kilos)
    return monto - rebaja + 300
print(cobrar(5), 800)
print(cobrar(10), 1100)
```

Como en la clase 14, cada `print` muestra lo que devuelve la función y lo esperado, que sale del pedido. Salen `800 800` y `1300 1100`. La segunda prueba no coincide y el pedido la confirma: el programa no cumple. Falta saber **en qué línea** está el error.

## Donde se ve no es donde nace

Un error en el código se llama ***bug***, «bicho» en inglés. La **falla** es lo que se ve: un resultado que no corresponde. Se ve en la línea 11, que devuelve 1300. Eso no dice que la línea 11 esté mal. Quizá hizo bien su cuenta con un valor que ya venía mal. **Depurar** (*debugging*) es ir desde donde se ve la falla hasta donde nace, y corregir ahí.

## Una hipótesis que se pueda caer

Antes de mirar nada, escribí una **hipótesis**: una explicación posible, con un lugar. Tiene que decir tres cosas:

1. **Dónde** nacería la falla.
2. **Qué valor se vería** si fuera cierta.
3. **Qué valor la descarta.**

«Hay algo raro en los descuentos» no sirve: ningún valor la descarta.

Primero, compará cada hipótesis con lo que ya sabés. «La línea 11 suma la rebaja en lugar de restarla» daría 1000 + 200 + 300 = 1500. Salió 1300. Queda descartada sin correr nada.

Quedan dos. Escribilas en un **registro**:

| Hipótesis, con 10 kilos | Si es cierta, se ve | La descarta |
| --- | --- | --- |
| `mercaderia` da mal | `monto` distinto de 1000 | `monto` en 1000 |
| `descuento` da mal | `rebaja` distinta de 200 | `rebaja` en 200 |

## Mirar sin tocar

Los dos valores existen después de la línea 10. Ahí, antes del `return`, agregá un `print` con nombres:

```python
    print("monto", monto, "rebaja", rebaja)
```

Corré **solo la prueba que falla**. Sale:

```text
monto 1000 rebaja 0
1300 1100
```

- `monto` está en 1000: la primera hipótesis queda descartada.
- `rebaja` está en 0: la segunda **sigue en pie**.

Que siga en pie no la demuestra todavía. Achica el lugar: la falla nace en `descuento` o en lo que `descuento` recibió. Recibió un 10, como corresponde. En la línea 5, `10 >= 10` da `True`. La línea 6 guarda el 200 en `monto`, un nombre de adentro de la función que nadie usa, y `rebaja` sigue en 0. El bug está ahí: va `rebaja = 200`.

Ese `print` es para mirar. No cambia ningún valor y se saca al final.

Si en cambio hubieras escrito `+ 100` en la línea 11, `cobrar(10)` daría 1100. Y `cobrar(5)`, que andaba, daría 600.

> **Fuente:** que la falla puede verse lejos de donde nace, y el orden de estudiar los datos, escribir una hipótesis con su predicción, mirar sin alterar y anotar, adaptan [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), del curso 6.031 del MIT, en inglés. El nombre *bug* sale de colaboradores de Wikipedia, [Error de software](https://es.wikipedia.org/w/index.php?title=Error_de_software&oldid=175592838). Los dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, las tres partes de la hipótesis, programa, registro y ejemplos propios.
