# Una unidad: sumar y comparar

Una **señal** es un dato que vale 1 si algo pasa y 0 si no pasa. Por ejemplo, A puede ser «en la frase aparece *no*». Un modelo tiene que combinar señales, y su pieza más chica para hacerlo es la **unidad** (*unit*).

Una unidad guarda un **peso** (*weight*) por cada entrada y un **umbral** (*threshold*). Hace tres pasos:

1. Multiplica cada entrada por su peso.
2. Suma los resultados.
3. Si la suma es **mayor** que el umbral, se enciende y da 1. Si no, da 0.

Mayor, no «mayor o igual». Una suma que da justo el umbral no enciende. Esa regla vale en toda la clase.

## «Las dos», resuelto

Queremos una unidad que se encienda solo si A y B valen 1. Probemos con pesos 1 y 1, y umbral 1.

| A | B | Suma | ¿Mayor que 1? | Salida |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 + 0 = 0 | no | 0 |
| 0 | 1 | 0 + 1 = 1 | no, es igual | 0 |
| 1 | 0 | 1 + 0 = 1 | no, es igual | 0 |
| 1 | 1 | 1 + 1 = 2 | sí | 1 |

Es la tabla de «A y B». Ahora dejá los pesos y bajá el umbral a 0. Las sumas son las mismas, pero 1 ya pasa, y la unidad se enciende en las tres últimas filas. Es «A o B», que incluye el caso de las dos.

## Los números no son únicos

Con pesos 2 y 2, y umbral 3, las sumas son 0, 2, 2 y 4. Solo pasa 4, así que sale otra vez «A y B». Los números cambiaron y la tabla no.

Por eso, para saber si una unidad hace lo pedido se comprueban **las cuatro filas**. No importa si sus pesos se parecen a los de otra persona.

## Un peso negativo

Un peso negativo empuja en contra. Con pesos 1 y −1, y umbral 0, las sumas en el mismo orden son 0, −1, 1 y 0. Solo pasa 1, en la fila de A sola. Es «A y no B»: B frena lo que A empuja.

## En Python

`range(len(pesos))` da las posiciones de la lista: 0, 1 y así hasta la última. Con la misma posición se toma cada entrada y su peso.

```python
def unidad(entradas, pesos, umbral):
    suma = 0
    for i in range(len(pesos)):
        suma = suma + entradas[i] * pesos[i]
    if suma > umbral:
        return 1
    return 0

casos = [[0, 0], [0, 1], [1, 0], [1, 1]]
for caso in casos:
    print(caso, unidad(caso, [1, 1], 1))
```

Sale esto:

```text
[0, 0] 0
[0, 1] 0
[1, 0] 0
[1, 1] 1
```

Usá pesos y umbrales enteros. Con decimales, una suma que a mano da justo el umbral puede pasarse por muy poco en Python: `0.1 + 0.2 > 0.3` da `True`.

## Cómo se llama en otros textos

Muchos textos les dicen neuronas a estas unidades. El nombre viene de un modelo simplificado de 1943. Acá son una cuenta: multiplicar, sumar y comparar. No describen cómo funciona un cerebro.

También vas a ver el umbral escrito como **sesgo** (*bias*): un número que se suma antes de comparar con 0. Restar 1 y preguntar si el resultado es mayor que 0 es lo mismo que preguntar si la suma es mayor que 1.

> **Fuente:** la unidad, el sesgo y el origen del nombre se explican con palabras propias a partir de [Speech and Language Processing, introducción del capítulo 6, §6.1 y §6.2](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, borrador del 19 de agosto de 2026, en inglés. Solo enlace. Los ejemplos y el programa son propios.
