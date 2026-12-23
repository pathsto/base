# La hipótesis antes de mirar

Caso ficticio. Una ferretería pide: **«El metro de soga cuesta 80. Desde 20 metros se descuentan 300. El corte suma 150»**.

```python
def mercaderia(metros):
    return metros * 80
def descuento(metros):
    rebaja = 0
    if metros >= 20:
        monto = 300
    return rebaja
def cobrar(metros):
    monto = mercaderia(metros)
    rebaja = descuento(metros)
    return monto - rebaja + 150
print(cobrar(5), 550)
print(cobrar(20), 1450)
```

Como en la clase 14, cada `print` muestra lo que devuelve la función y lo esperado, que sale del pedido. Salen `550 550` y `1750 1450`. La segunda prueba no coincide y el pedido la confirma: el programa no cumple. Falta saber **en qué línea** está el error.

## Donde se ve no es donde nace

Un error en el código se llama ***bug***, «bicho» en inglés. La **falla** es lo que se ve: un resultado que no corresponde. Se ve en la línea 11, que devuelve 1750. Eso no dice que la línea 11 esté mal. Quizá hizo bien su cuenta con un valor que ya venía mal. **Depurar** (*debugging*) es ir desde donde se ve la falla hasta donde nace, y corregir ahí.

## Una hipótesis que se pueda caer

Antes de mirar nada, escribí una **hipótesis**: una explicación posible, con un lugar. Tiene que decir tres cosas:

1. **Dónde** nacería la falla.
2. **Qué valor se vería** si fuera cierta.
3. **Qué valor la descarta.**

«Hay algo raro en los descuentos» no sirve: ningún valor la descarta.

Primero, compará cada hipótesis con lo que ya sabés. «La línea 11 suma la rebaja en lugar de restarla» daría 1600 + 300 + 150 = 2050. Salió 1750. Queda descartada sin correr nada.

Quedan dos. Escribilas en un **registro**:

| Hipótesis, con 20 metros | Si es cierta, se ve | La descarta |
| --- | --- | --- |
| `mercaderia` da mal | `monto` distinto de 1600 | `monto` en 1600 |
| `descuento` da mal | `rebaja` distinta de 300 | `rebaja` en 300 |

## Mirar sin tocar

Los dos valores existen después de la línea 10. Ahí, antes del `return`, agregá un `print` con nombres:

```python
    print("monto", monto, "rebaja", rebaja)
```

Corré **solo la prueba que falla**. Sale:

```text
monto 1600 rebaja 0
1750 1450
```

- `monto` está en 1600: la primera hipótesis queda descartada.
- `rebaja` está en 0: la segunda **sigue en pie**.

Que siga en pie no la demuestra todavía. Achica el lugar: la falla nace en `descuento` o en lo que `descuento` recibió. Recibió un 20, como corresponde. En la línea 5, `20 >= 20` da `True`. La línea 6 guarda el 300 en `monto`, un nombre de adentro de la función que nadie usa, y `rebaja` sigue en 0. El bug está ahí: va `rebaja = 300`.

Ese `print` es para mirar. No cambia ningún valor y se saca al final.

Si en cambio hubieras escrito `- 150` en la línea 11, `cobrar(20)` daría 1450. Y `cobrar(5)`, que andaba, daría 250.

> **Fuente:** que la falla puede verse lejos de donde nace, y el orden de estudiar los datos, escribir una hipótesis con su predicción, mirar sin alterar y anotar, adaptan [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), del curso 6.031 del MIT, en inglés. El nombre *bug* sale de colaboradores de Wikipedia, [Error de software](https://es.wikipedia.org/w/index.php?title=Error_de_software&oldid=175592838). Los dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, las tres partes de la hipótesis, programa, registro y ejemplos propios.
