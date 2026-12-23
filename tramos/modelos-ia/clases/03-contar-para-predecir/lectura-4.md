# Dividir y controlar la suma

Lo tercero nuevo es la división. En Python se escribe con una barra, y el resultado siempre lleva punto decimal:

```python
print(3 / 4)
print(3 / 3)
print(2 / 3)
print(round(2 / 3, 2))
```

Salen `0.75`, `1.0`, `0.6666666666666666` y `0.67`. Donde a mano escribís una coma, Python escribe un punto. `round(número, 2)` devuelve el número redondeado a dos decimales. Usalo solo para mostrar.

## Pasar una fila a proporciones

```python
def total_de(fila):
    total = 0
    for siguiente in fila:
        total = total + fila[siguiente]
    return total

def proporciones(fila):
    total = total_de(fila)
    resultado = {}
    for siguiente in fila:
        resultado[siguiente] = fila[siguiente] / total
    return resultado

print(proporciones({"llueve": 3, "sopla": 1}))
print(proporciones({}))
```

Salen `{'llueve': 0.75, 'sopla': 0.25}` y `{}`. La función arma un diccionario nuevo, así que las cuentas quedan como estaban.

## Una división que no se puede hacer

Con la fila vacía, `total` vale 0 y no hubo error. ¿Por qué? El `for` no dio ninguna vuelta, y la división nunca se hizo. Si se hace, el programa se detiene:

```python
print(0 / 0)
```

```text
ZeroDivisionError: division by zero
```

Python no inventa un número para «0 de 0», y conviene que sea así. Si lo tapás con un 0, la fila sin cuentas parece decir «acá no sigue nada nunca». Lo que hay que decir es «acá no hay datos».

Son tres situaciones distintas:

| Qué se pide | Cuenta | Qué se puede decir |
| --- | --- | --- |
| Un par que no apareció, en una fila con 4 cuentas | 0 de 4 | La proporción es 0 en este texto |
| Un par en una fila sin cuentas | 0 de 0 | No hay proporción |
| Algo después de una palabra que no está en el texto | no hay fila | No hay proporción, y ni siquiera hay fila |

## Controlar que sume 1

Sumá en Python una fila con 6 cuentas repartidas en 1, 4 y 1:

```python
suma = 0
for veces in [1, 4, 1]:
    suma = suma + veces / 6
print(suma)
print(suma == 1)
```

```text
0.9999999999999999
False
```

La fila está bien contada: 1/6 + 4/6 + 1/6 = 6/6. Pero la computadora guarda cada número con una cantidad limitada de cifras, y 1/6 no entra justo. Cada división puede quedar corrida en una parte muy chica, y al sumar a veces se nota. No es una falla de tu programa ni de Python: otros lenguajes que guardan los decimales igual hacen lo mismo.

Por eso, con decimales no se pregunta si son iguales. Se pregunta si están **bastante cerca**. Esa distancia permitida se llama **tolerancia** (*tolerance*):

```python
print(0.999999 < suma and suma < 1.000001)
```

Sale `True`. La tolerancia de una millonésima no se eligió por comodidad. Es mucho más grande que lo que se corre una suma como esta. Y es más chica que lo que faltaría si se perdiera una cuenta: en una fila de 6, un sexto. Alcanza mientras ninguna fila llegue al millón de cuentas.

Redondear cada proporción antes de sumar no sirve de control: 0,17 + 0,67 + 0,17 da 1,01 con las cuentas bien hechas.

## Qué prueba esa suma

Si una fila con cuentas suma 1, la división está bien hecha para **esas** cuentas. No dice si son las cuentas correctas. Un programa que guarde mal los pares y divida bien va a dar filas que suman 1. Para eso hay que comparar con pares contados a mano.

## Para llevarte

- La proporción de un par es sus veces dividido por el total **de su fila**. Usada para lo que todavía no se vio, es una probabilidad.
- `<fin>` guarda dónde termina el texto. Su fila no tiene cuentas, y «0 de 0» no es 0.
- Con decimales se compara con una tolerancia, no con `==`.
- Que cada fila sume 1 controla la división. Contar a mano unos pares controla las cuentas.

> **Fuentes.** Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 3.1.1](https://docs.python.org/es/3.14/tutorial/introduction.html#numbers) y [capítulo 15](https://docs.python.org/es/3.14/tutorial/floatingpoint.html), de la Python Software Foundation. Solo enlace. Los programas, la tabla y los ejemplos son propios.
