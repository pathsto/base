# La primera que se cumple

Caso ficticio. Un estacionamiento cobra 500 hasta 1 hora, 1500 hasta 4 horas y 3000 si son más. Las horas se cuentan enteras.

```python
horas = int(input("Horas: "))
if horas <= 1:
    precio = 500
elif horas <= 4:
    precio = 1500
else:
    precio = 3000
print("Precio:", precio)
```

`elif` es una abreviatura de «else if»: «si no, y si además…». Python mira las condiciones de arriba hacia abajo. Cumple la rama de la **primera** que da `True` y salta todo lo demás. Las condiciones que quedan abajo ni se calculan. Es la primera manera de repartir las fichas.

| Entra | Línea 2 | Línea 4 | Rama | Sale |
| --- | --- | --- | --- | --- |
| 1 | `True` | no se mira | línea 3 | `Precio: 500` |
| 2 | `False` | `True` | línea 5 | `Precio: 1500` |
| 4 | `False` | `True` | línea 5 | `Precio: 1500` |
| 5 | `False` | `False` | línea 7 | `Precio: 3000` |

Mirá la primera fila. `1 <= 4` también es verdadero, pero Python no llega a preguntarlo. A la línea 4 solo se llega con más de 1 hora. Por eso ahí alcanza con escribir `horas <= 4`: lo de «más de 1» ya está asegurado.

## Si el orden cambia

Supongamos que alguien pone primero la condición más amplia:

```python
if horas <= 4:
    precio = 1500
elif horas <= 1:
    precio = 500
else:
    precio = 3000
```

Con 1 hora se cumple la primera y el precio es 1500. La rama de 500 está escrita, pero ningún número llega a ella: todo lo que es hasta 1 también es hasta 4. Python no lo marca como error. Se descubre siguiendo un valor que tendría que caer ahí.

## Dos if seguidos: completá la razón

Ahora alguien vuelve al programa del principio y cambia una sola palabra. La línea 4 dice `if` en lugar de `elif`:

```python
horas = int(input("Horas: "))
if horas <= 1:
    precio = 500
if horas <= 4:
    precio = 1500
else:
    precio = 3000
print("Precio:", precio)
```

Son dos preguntas separadas. La segunda se hace **siempre**, haya pasado lo que haya pasado con la primera. El `else` es de la segunda.

Copiá en tu hoja y completá:

- Con 1 hora, después de la línea 3 `precio` se refiere a ____. Después Python mira la línea 4, que da ____. Al final sale ____.
- Con 5 horas sale ____, porque ____.
- Las cantidades de horas que cambian de precio respecto del primer programa son ____, porque ____.

Guardá tus respuestas para el chequeo.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 4.1](https://docs.python.org/es/3.14/tutorial/controlflow.html#if-statements), y [Sentencias compuestas, sección 8.1](https://docs.python.org/es/3.14/reference/compound_stmts.html#the-if-statement), de la Python Software Foundation. Solo enlace. Los programas y la tabla son propios.
