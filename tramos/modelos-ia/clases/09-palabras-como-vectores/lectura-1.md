# Una palabra, una lista de cuentas

Caso ficticio. Un programa recibe estas cuatro notas y tiene que decir qué palabras se usan de manera parecida. No tiene un diccionario: solo puede contar.

```text
la gata sigue la pelota
la perra sigue la pelota
la gata duerme
la perra corre rápido
```

En esta clase cada palabra es un token, el pedazo de texto con el que trabaja un modelo. Es una simplificación: los modelos grandes usan también pedazos de palabras.

La idea es anotar, para cada palabra, qué otras aparecen cerca. Si dos palabras tienen anotaciones parecidas, se usan en lugares parecidos.

## Qué cuenta como cerca

Hay que fijarlo antes de contar. Usamos una **ventana** (*window*): cuántos lugares miramos a cada lado. No es la ventana de contexto de un modelo grande, que es cuánto texto puede mirar de una vez. Con ventana 2, las **vecinas** de una palabra son las que están a uno o dos lugares, a la izquierda o a la derecha.

Tres reglas completan la definición:

- **La frase es el límite.** La última palabra de una nota no es vecina de la primera de la siguiente.
- **En los bordes hay menos vecinas.** No se agrega nada para rellenar.
- **El propio lugar no se cuenta.** Si la misma palabra aparece otra vez dentro de la ventana, esa otra sí.

## Un caso resuelto: `gata`

Aparece dos veces. Estas son sus vecinas con ventana 2:

| Nota | A la izquierda | A la derecha |
| --- | --- | --- |
| `la gata sigue la pelota` | `la` | `sigue`, `la` |
| `la gata duerme` | `la` | `duerme` |

En la primera, `pelota` queda afuera: está a tres lugares. En total, `la` aparece 3 veces, `sigue` 1 y `duerme` 1.

## De las cuentas al vector

Para comparar palabras, las cuentas tienen que estar siempre en el mismo orden. Elegimos una **columna** por cada palabra del texto, en el orden en que aparecieron, y escribimos 0 donde no hubo ninguna:

| | la | gata | sigue | pelota | perra | duerme | corre | rápido |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `gata` | 3 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| `perra` | 3 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| `pelota` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Cada fila es un **vector**: una lista de números en la que cada posición tiene un significado fijo. El de `gata` es `[3, 0, 1, 0, 0, 1, 0, 0]`. Su primer número siempre es «cuántas veces estuvo `la` cerca».

Dos controles sirven para encontrar errores de conteo:

- **La suma.** Los números de `gata` suman 5, igual que las vecinas de la tabla de arriba: 3 en una nota y 2 en la otra.
- **La ida y la vuelta.** Si `gata` tiene a `sigue` 1 vez, `sigue` tiene que tener a `gata` 1 vez. Estar cerca vale en los dos sentidos.

## Lo que el vector no guarda

En la fila de `gata` no se sabe si `la` estaba antes o después, ni a qué distancia. Tampoco qué nota aportó cada cuenta. Este vector resume los lugares donde se usó la palabra. No es una definición.

## Completá la razón

Repetí la cuenta de `gata` con ventana 1. Copiá la tabla y completá los espacios.

| Ventana | la | sigue | duerme | Suma |
| --- | --- | --- | --- | --- |
| 2 | 3 | 1 | 1 | 5 |
| 1 | ____ | 1 | 1 | ____ |

- Con ventana 1 se pierde una cuenta de `la` porque ____.

Que una palabra se pueda representar por las cuentas de sus vecinas en una ventana se explica con palabras propias a partir de Dan Jurafsky y James H. Martin, [Speech and Language Processing, capítulo 5, secciones 5.2 y 5.3](https://web.stanford.edu/~jurafsky/slp3/5.pdf), en inglés. Solo enlace. Las notas y las cuentas son propias.
