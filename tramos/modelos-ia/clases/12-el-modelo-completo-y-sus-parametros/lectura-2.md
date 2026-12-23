# Del promedio a las probabilidades

Quedaron los pesos de `té pan primero`: 2/3, 1/6 y 1/6. Faltan tres pasos.

## Juntar los values

Cada token entrega su value, que sale de pasar su suma por la tabla de values. Se multiplica por su peso y se suma todo.

| Token | Value | Peso | Aporte |
| --- | --- | --- | --- |
| `té` | (6, 0) | 2/3 | (4, 0) |
| `pan` | (−3, 0) | 1/6 | (−0.5, 0) |
| `primero` | (0, 0) | 1/6 | (0, 0) |

La atención da (3.5, 0). A eso se le suma el vector con el que entró `primero`, (0, 1), para no perderlo: queda **(3.5, 1)**. El primer número dice hacia qué comida se inclina, positivo para `té` y negativo para `pan`. El segundo viene del propio `primero`.

## La capa de unidades

Una **unidad** (*unit*) multiplica cada entrada por un peso, suma y compara con su umbral (*threshold*), el número que tiene que superar. En la versión más simple da 1 o 0: se enciende o no. Acá da **cuánto se pasó del umbral**, y 0 si no lo pasó. El umbral sigue estando: se resta, y lo que queda negativo pasa a 0. Por ejemplo, con umbral 1.5: si la suma da 5.5, la unidad que solo se enciende da 1 y esta da 4. Si la suma sube a 5.6, la primera sigue en 1 y esta pasa a 4.1. Así, cuando la unidad pasa el umbral, un cambio chico en la entrada también se nota en la salida.

Este modelo tiene una capa de dos unidades:

| Unidad | Pesos | Umbral | Con (3.5, 1) | Da |
| --- | --- | --- | --- | --- |
| A | 1 y 2 | 1.5 | 3.5 + 2 − 1.5 = 4 | 4 |
| B | −1 y 2 | 1 | ____ | ____ |

Los pesos de una unidad y los de la atención se llaman igual, pero no son lo mismo. Los de la unidad están guardados en una tabla. Los de la atención se calculan de nuevo con cada texto.

## Un puntaje por token

La **tabla de salida** tiene una fila por token del vocabulario y una columna por unidad. Cada token recibe un puntaje: compará su fila con lo que dieron las unidades.

| Token | Fila (A, B) | Puntaje | Potencia de 2 |
| --- | --- | --- | --- |
| `té` | (1, 0) | 1 × 4 + 0 × 0 = 4 | 16 |
| `pan` | (0, 1) | 0 | 1 |
| `primero` | (−1, −1) | ____ | ____ |
| `<fin>` | (0, 0) | 0 | 1 |

`<fin>` es el token que marca el final del texto. Para llegar a las probabilidades, sumá las cuatro potencias y dividí cada una por el total.

**Copiá las dos tablas en tu hoja y completá los espacios.** Una ayuda: elevar 2 a −1 da 1/2, y a −2, 1/4. Seguí partiendo. Después calculá la probabilidad de `té`. Guardá las cuentas para el chequeo.

## Qué salió de todo esto

El modelo no guarda en ningún lado la frase `té pan primero` ni una regla que diga «repetí la primera comida». Hay tablas de números, y el resultado sale de multiplicar, sumar, comparar con un umbral y dividir. Con esas probabilidades, una regla aparte elige el próximo token.

## Decidí antes de seguir

El modelo recibe `té pan primero` y después `pan té primero`. ¿Cambia el resultado si sacás las posiciones? ¿Y si las dejás? Ahora pensá en `té primero pan` y `primero té pan`, con posiciones. Escribí qué esperás en cada caso y por qué. Guardalo: lo comprobás en la práctica.

> **Fuentes:** la suma del vector propio, la capa de unidades después de la atención y la tabla que da un puntaje por token siguen, con palabras propias, a [Speech and Language Processing, §§7.2 y 7.5](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, en inglés. Solo enlace. La unidad que da cuánto se pasó adapta [Dive into Deep Learning, §4.1](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y ejemplo propios.
