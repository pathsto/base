# Partir en dos lo que falta

Caso ficticio. Un club organiza una salida y calcula el costo en ocho pasos:

1. El micro: 100 por persona.
2. El seguro: 10 más por persona.
3. El lugar: 500 más.
4. El aporte del club: 20 menos por persona.
5. La comida: 50 más por persona.
6. Con 20 personas o más, 300 menos.
7. La limpieza: 60 más.
8. La reserva: 40 más.

```python
def salida(personas):
    monto = personas * 100
    monto = monto + personas * 10
    monto = monto + 500
    monto = monto - personas * 20
    monto = monto + 50
    if personas >= 20:
        monto = monto - 300
    monto = monto + 60
    monto = monto + 40
    return monto
print(salida(20), 3100)
```

Sale `2150 3100`. Hay ocho pasos sospechosos.

## Elegí la mirada que más descarta

Mirar cuesta: por cada valor que mirás tenés que calcular a mano el esperado. Elegí el punto que deja la mitad de los sospechosos a cada lado.

| Mirada | Hipótesis | Esperado | Se ve | Quedan |
| --- | --- | --- | --- | --- |
| después del paso 4 | nace en 1–4 | 2300 | 2300 | 5, 6, 7 y 8 |
| después del paso 6 | nace en 5–6 | 3000 | 2050 | 5 y 6 |
| después del paso 5 | nace en 5 | 3300 | 2350 | 5 |

Tres miradas para ocho pasos. De a una, desde el principio, podían ser siete. El paso 5 suma 50 una sola vez, y el pedido dice por persona.

La mitad se toma de **lo que falta**, no del programa entero. Por eso la segunda mirada fue en el 6. Con pocos valores también podés mostrarlos todos juntos. Partir ayuda cuando son muchos.

## Qué dice cada resultado

- **No coincide.** Hay algún error en ese punto o antes. De lo que sigue, no sabés nada.
- **Coincide.** Lo que falla en este caso nace después. No quiere decir que todo lo anterior esté bien. Si de ahí en adelante se usa más de un valor, compará todos.

La búsqueda por mitades supone que hasta un punto todo venía bien y que desde ahí todo viene mal. Como el agua del caño. No siempre se cumple.

**Dos errores.** En el caño pasaba lo mismo. Con el filtro en el tramo 3, la canilla 4 salía limpia y llegabas al tramo 6. El 2 seguía ensuciando. Un filtro después del 8 deja limpia la salida y los dos tramos igual de sucios.

En el programa también. Si además el paso 7 restara 60, las mismas tres miradas llevarían al paso 5. Al corregirlo saldría 2980 y no 3100. Las mitades encuentran un error, no todos. Se corrige ese y se empieza de nuevo.

**Un caso que lo esconde.** Con `salida(1)` el paso 5 da lo mismo bien o mal, porque 50 por una persona es 50. Coincide en todos los puntos y el error sigue ahí.

**Un bucle.** La misma línea se cumple en cada vuelta, así que «después de la línea 5» no es un solo punto. Hay que decir también **en qué vuelta**. Y un valor puede estar mal y volver a coincidir. Este tanque guarda hasta 10 litros y lo que sobra se derrama. La línea 4 está de más:

```python
def tanque(cargas):
    litros = 0
    for carga in cargas:
        if carga > 3:
            litros = litros + carga
        if litros > 10:
            litros = 10
    return litros
print(tanque([3, 4, 8]), 10)
```

| Al terminar la vuelta | Esperado | Se ve |
| --- | --- | --- |
| 1 | 3 | 0 |
| 2 | 7 | 4 |
| 3 | 10 | 10 |

El tope tapó la diferencia. Quien mira solo la vuelta 3 dice «hasta acá, todo bien», y la vuelta 1 ya estaba mal.

## Completá la razón

Caso ficticio. Un juego pide: «Sumá los saltos. Agregá 10 de regalo. Si pasa de 50, queda en 50. Duplicá. Restá 5».

```python
def marca(saltos):
    total = 0
    for salto in saltos:
        total = total + salto
    total = total - 10
    if total > 50:
        total = 50
    total = total * 2
    total = total - 5
    return total
print(marca([20, 15]), 85)
```

Sale `45 85`. Copiá en tu hoja y completá:

- Miro después del tope. Se espera ____ y se ve ____. Entonces el error nace en ____.
- Miro después del bucle. Se espera ____ y se ve ____. Entonces nace en ____.
- Con `[40, 30]` se espera ____ y sale ____. No se nota porque ____.

Guardá tus respuestas para el chequeo.

> **Fuente:** partir el recorrido de los datos y mirar en el medio adapta [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), del curso 6.031 del MIT. Que hace falta un solo cambio de bien a mal, y que si hay varios se encuentra uno, adapta [Bisection (software engineering)](https://en.wikipedia.org/w/index.php?title=Bisection_(software_engineering)&oldid=1388732152), de colaboradores de Wikipedia, que lo explica para versiones de un programa. Los dos en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, programas, tablas y ejemplos propios.
