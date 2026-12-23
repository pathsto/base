# Una condición, dos caminos

Caso ficticio. El cartel de un montacargas dice: «Con más de 300 kilos suena la alarma». Este programa de Python hace lo que pide el cartel.

```python
peso = 300
if peso > 300:
    print("Alarma")
else:
    print("Sube")
print("Listo")
```

## La condición

`peso > 300` es una **condición**. Afirma algo que, en ese momento, es verdadero o falso. En lógica, una afirmación así se llama **proposición**. Python la calcula con lo que vale `peso` cuando llega a esa línea y obtiene uno de estos dos valores:

- `True`, si es verdadera.
- `False`, si es falsa.

Van con mayúscula y sin comillas, porque no son strings, es decir, pedazos de texto. Su tipo se llama `bool`, o **booleano**. Las proposiciones se trabajan a fondo en la [clase 1 de Lógica](../../logica/01/). No hace falta haberla hecho.

## Las ramas

- La línea del `if` lleva la condición y termina con dos puntos.
- Lo que depende de ella va debajo, corrido cuatro espacios. Eso es una **rama**. Se cumple solo si la condición da `True`.
- `else` quiere decir «si no». No lleva condición. Su rama se cumple cuando la del `if` da `False`.
- Una línea sin correr ya no depende de la condición. Se cumple siempre.

| Línea | Qué pasa | Sale |
| --- | --- | --- |
| 1 | `peso` se refiere a 300 | |
| 2 | `peso > 300` da `False` | |
| 3 | no se cumple | |
| 5 | se cumple la rama del `else` | `Sube` |
| 6 | se cumple siempre | `Listo` |

La línea 4 no tiene fila: `else:` solo marca dónde empieza la otra rama.

## El valor justo

Con 299 y con 301 no hay dudas. El que obliga a pensar es 300, el **borde**.

| Condición | 299 | 300 | 301 |
| --- | --- | --- | --- |
| `peso > 300`, mayor | `False` | `False` | `True` |
| `peso >= 300`, mayor o igual | `False` | `True` | `True` |
| `peso < 300`, menor | `True` | `False` | `False` |
| `peso <= 300`, menor o igual | `True` | `True` | `False` |
| `peso == 300`, igual | `False` | `True` | `False` |
| `peso != 300`, distinto | `True` | `False` | `True` |

`>` y `>=` dan lo mismo con 299 y con 301. Solo 300 las distingue. ¿Cuál va? Lo decide el pedido. «Más de 300» deja afuera el 300: va `>`. «Desde 300» lo incluye: va `>=`.

## Un igual o dos

`=` asigna y `==` compara. Si escribís `if peso = 300:`, Python da un `SyntaxError` y no cumple ninguna línea.

Un string y un número nunca son iguales: `"300" == 300` da `False`, sin ningún error. En cambio, `"300" > 250` se detiene con un `TypeError`, porque no se puede decidir cuál es mayor. Si el dato llega con `input`, convertilo antes de compararlo con un número.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 4.1](https://docs.python.org/es/3.14/tutorial/controlflow.html#if-statements), [Expresiones, sección 6.10](https://docs.python.org/es/3.14/reference/expressions.html#comparisons), y [Tipos integrados](https://docs.python.org/es/3.14/library/stdtypes.html#boolean-type-bool), de la Python Software Foundation. Solo enlace. El programa, las tablas y el ejemplo son propios.
