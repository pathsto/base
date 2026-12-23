# Lo que una sola no puede

Una tabla pedida se puede escribir como cuatro condiciones, una por fila. Si las cuatro se pueden cumplir juntas, hay una unidad que hace esa tabla. Si se contradicen, no hay ninguna.

## De la tabla a las condiciones

Llamemos **a** al peso de A, **b** al peso de B y **L** al límite. La suma de cada fila es siempre la misma cuenta:

| A | B | Suma |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | b |
| 1 | 0 | a |
| 1 | 1 | a + b |

Donde la tabla pide 1, la suma tiene que ser mayor que L. Donde pide 0, tiene que ser menor o igual que L, porque la igualdad no enciende.

**Con «A y B», resuelto:**

1. Fila 0, 0: pide 0, así que 0 ≤ L.
2. Fila 0, 1: pide 0, así que b ≤ L.
3. Fila 1, 0: pide 0, así que a ≤ L.
4. Fila 1, 1: pide 1, así que a + b > L.

¿Se pueden cumplir juntas? Sí: cada peso solo no pasa, y los dos sumados sí. Con a = 2, b = 2 y L = 3 quedan 0 ≤ 3, 2 ≤ 3, 2 ≤ 3 y 4 > 3. Un ejemplo que cumple las cuatro alcanza para saber que se puede.

## «Una o la otra, pero no las dos»

Ahora la tabla pide 0, 1, 1 y 0. En otros textos se llama **XOR**. Las condiciones son:

1. 0 ≤ L
2. b > L
3. a > L
4. a + b ≤ L

Podrías probar números un rato largo. Cada intento fallido solo descarta esos números. Para descartarlos a todos, hay que mostrar que las condiciones chocan. Copiá en tu hoja y completá:

- Por la 3, a es mayor que L. Por la 1, L vale 0 o más. Entonces a es un número ____.
- Si a b le sumo un número así, el resultado es ____ que b.
- Por la 2, b ya era ____ que L. Entonces a + b es ____ que L.
- Pero la 4 pide que a + b sea ____.

Guardá tus respuestas para el chequeo.

## Qué cubre esta razón

En ningún paso elegimos un valor. Por eso vale para pesos enteros, con decimales, enormes o negativos: ninguna unidad de este tipo, con esas dos entradas, hace esa tabla.

No dice que la tabla sea imposible de calcular. Tampoco dice nada de una unidad que reciba **otras** entradas. Por ahí se sale.

> **Fuente:** la imposibilidad con las cuatro condiciones adapta [Dive into Deep Learning, §4.1.1](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, límite en lugar de sesgo, otro orden para llegar a la contradicción, y el caso «A y B» propio.
