# Devolver no es mostrar

Estas dos funciones hacen la misma cuenta. Son las dos tarjetas de la apertura, sin el 3.

```python
def doble_a(n):
    return n * 2
def doble_b(n):
    print(n * 2)
x = doble_a(5)
y = doble_b(5)
print("x:", x)
print("y:", y)
```

Sale esto:

```text
10
x: 10
y: None
```

- La línea 5 no muestra nada. `doble_a` **devuelve** el 10 y `x` se refiere a él.
- La línea 6 muestra el primer `10`, porque `doble_b` tiene un `print`. Lo muestra para quien mira la pantalla. El programa no recibe ese 10.
- Una función que llega al final sin pasar por un `return` devuelve `None`, un valor de Python que se usa para decir «nada». Por eso `y` se refiere a `None`.

Si agregás `print(y + 1)`, Python se detiene con un `TypeError`: no puede sumar `None` y un número. Con `x + 1` sale 11.

¿Cuál conviene? Si otra parte del programa necesita el resultado, hace falta `return`. Si es solo para que alguien lo lea, alcanza con `print`. Una función puede hacer las dos cosas.

## Después de return no sigue nada

Caso ficticio. Una librería cobra 700 el envío. Desde 5000 es gratis.

```python
def envio(total):
    if total >= 5000:
        return 0
    return 700
    print("Listo")
print(envio(5000))
print(envio(4999))
```

Salen `0` y `700`.

- Con 5000 se cumple la línea 3. Ahí **termina la llamada**: la línea 4 no se cumple, aunque no esté dentro del `if`.
- Con 4999 la condición da `False` y se cumple la línea 4.
- La línea 5 no se cumple nunca. Los dos caminos terminan antes. Python no avisa.

Por eso acá no hace falta un `else`: a la línea 4 solo se llega si la condición dio `False`.

## Completá la razón

Caso ficticio. Un club separa a sus socios por edad.

```python
def grupo(edad):
    if edad < 12:
        return "infantil"
    if edad < 18:
        return "juvenil"
print(grupo(10))
print(grupo(18))
```

Copiá en tu hoja y completá:

- Con 10 sale ____. La línea 4 no se mira, aunque 10 también es menor que 18, porque ____.
- Con 18, las dos condiciones dan ____. La llamada llega al final del cuerpo y devuelve ____.
- Para que 18 dé `"mayor"`, agregaría la línea ____ en ____.

Guardá tus respuestas para el chequeo.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 4.8](https://docs.python.org/es/3.14/tutorial/controlflow.html#defining-functions), y [Sentencias simples, la sentencia return](https://docs.python.org/es/3.14/reference/simple_stmts.html#the-return-statement), de la Python Software Foundation. Solo enlace. Los programas y las salidas son propios.
