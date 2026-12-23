# Contar vecinos en Python

Para pasar el procedimiento a un programa hacen falta cuatro cosas que quizás no usaste: recorrer un string, pedir un elemento por su posición, guardar un diccionario dentro de otro y recorrer un diccionario.

## Partir un texto

Un `for` también recorre un string. Da una vuelta por carácter, y el espacio cuenta como uno.

```python
partes = []
for letra in "banana":
    partes.append(letra)
print(partes)
print(len(partes))
```

Salen `['b', 'a', 'n', 'a', 'n', 'a']` y `6`. `len` dice cuántos elementos tiene una lista.

## Pedir por posición

Las posiciones se cuentan **desde 0**. Con esa lista, `partes[0]` es `'b'`, `partes[1]` es `'a'` y `partes[5]`, la última. `partes[6]` no existe: el programa se detiene con un `IndexError`.

Dos vecinos son `partes[i]` y `partes[i + 1]`. Para mirar todos los pares, `i` va de a uno y para **antes** de quedarse sin vecino:

```python
i = 0
while i + 1 < len(partes):
    print(partes[i], partes[i + 1])
    i = i + 1
```

Salen cinco renglones: `b a`, `a n`, `n a`, `a n` y `n a`. Con seis pedazos hay cinco pares.

## Un diccionario adentro de otro

Queremos preguntar «¿cuántas veces a esta `a` le siguió una `n`?». La cuenta va en `cuentas[actual][siguiente]`: la primera clave lleva a otro diccionario, y la segunda, al número.

```python
cuentas = {}
cuentas["a"] = {}
cuentas["a"]["n"] = 0
cuentas["a"]["n"] = cuentas["a"]["n"] + 1
print(cuentas)
```

Sale `{'a': {'n': 1}}`. Las líneas 2 y 3 hacen falta porque sumarle 1 a una clave que no existe da un `KeyError`. En el programa se hacen solo si la clave falta: `if actual not in cuentas:` quiere decir «si `actual` no está entre las claves».

## Recorrer un diccionario

Un `for` sobre un diccionario da una vuelta por **clave**, en el orden en que se crearon. El valor se pide aparte. Esta es la tabla completa de `banana`:

```python
cuentas = {"b": {"a": 1}, "a": {"n": 2}, "n": {"a": 2}}
suma = 0
for actual in cuentas:
    for siguiente in cuentas[actual]:
        print(actual, siguiente, cuentas[actual][siguiente])
        suma = suma + cuentas[actual][siguiente]
print("Suma:", suma)
```

```text
b a 1
a n 2
n a 2
Suma: 5
```

El `for` de adentro empieza de nuevo por cada `actual`. La suma da 5, los cinco pares.

## Completá la razón

Copiá en tu hoja y completá:

- Con `partes = ["ban", "ana"]`, `len(partes)` da ____, y no 6, porque ____.
- Con las seis letras de `banana`, si la condición fuera `while i < len(partes):`, el programa se detendría con `i` en ____, porque ____.
- Con `partes = ["a"]`, el `while` da ____ vueltas y la suma tiene que ser ____.
- En la tabla de `banana`, `for x in cuentas["a"]:` le da a `x` el valor ____, y no 2, porque ____.

Guardá tus respuestas para el chequeo.

> **Fuente:** las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, secciones 3.1.2 y 3.1.3](https://docs.python.org/es/3.14/tutorial/introduction.html#text) y [5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries), y de [Tipos integrados, `dict`](https://docs.python.org/es/3.14/library/stdtypes.html#mapping-types-dict), de la Python Software Foundation. Solo enlace. Los programas y las salidas son propios.
