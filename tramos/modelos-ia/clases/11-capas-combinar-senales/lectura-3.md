# Dos capas

Una sola unidad no puede hacer «una o la otra, pero no las dos» con A y B. ¿Y si le damos otras entradas, calculadas antes por otras unidades?

La frase misma da una pista: «al menos una» **y no** «las dos». Cada mitad la hace una unidad.

## Armar la red

Una **capa** (*layer*) es un grupo de unidades que reciben las mismas entradas. Acá hay dos capas:

- **Capa del medio.** Reciben A y B. La unidad P hace «al menos una»: pesos 1 y 1, límite 0. La unidad Q hace «las dos»: pesos 1 y 1, límite 1.
- **Capa de salida.** Una unidad recibe P y Q, no A y B. Hace «P y no Q»: pesos 1 y −1, límite 0.

| A | B | P | Q | Suma de la salida | Salida |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 − 0 = 0 | 0 |
| 0 | 1 | 1 | 0 | 1 − 0 = 1 | 1 |
| 1 | 0 | 1 | 0 | 1 − 0 = 1 | 1 |
| 1 | 1 | 1 | 1 | 1 − 1 = 0 | 0 |

La unidad de salida sigue la misma regla que las otras. Cambió lo que recibe: las filas 0, 1 y 1, 0 le llegan iguales, como 1 y 0. Para ella el pedido es «P y no Q», que una unidad sí puede hacer.

Hay otras maneras de repartir el trabajo entre las dos capas. En la práctica vas a armar una.

## El límite del medio hace falta

Agregar capas no alcanza por sí solo. Supongamos que P y Q pasaran su suma tal cual, sin compararla. La salida sería una suma de sumas: tantas veces A más tantas veces B. Eso ya lo hacía una sola unidad.

## Seguir un cambio, resuelto

En la red de arriba, el límite de Q baja de 1 a 0. ¿Qué filas cambian? Vamos de adentro hacia afuera:

1. **¿Qué sumas cruzan el límite nuevo?** Las de Q son 0, 1, 1 y 2. Ahora también pasa 1, y Q se enciende en las filas 0, 1 y 1, 0.
2. **¿Qué le llega a la salida?** En esas dos filas, P = 1 y Q = 1. La suma es 0 y la salida se apaga.
3. **¿Y las otras filas?** A la salida le llega lo mismo que antes. No cambian.

La red ya no se enciende nunca. Si lo que cambia es un **peso**, mirá solo las filas donde esa entrada vale 1: en las otras se multiplica por 0. Y un cambio en el medio puede no llegar a la salida.

## Decidí antes de probar

Volvé a la red original. El peso de B en P pasa de 1 a 0. ¿Qué filas cambian en P y cuáles en la salida? Guardá tu decisión para el chequeo.

## En los modelos de verdad

En esta clase los pesos los elegís vos. En un modelo se ajustan al entrenar, de a empujones chicos que bajan el error. Con un límite, un empujón chico suele no mover la salida, y no se sabe si ayudó. Por eso las unidades de los modelos usan una curva, o un recorte que deja en 0 lo negativo, en lugar de un límite: así se pueden ajustar de a poco.

Las unidades de un modelo de lenguaje tampoco suelen recibir señales con nombre, como «aparece *no*». Reciben listas de números, y nadie les asigna de antemano una tarea como «al menos una».

## Para llevarte

- Una unidad multiplica cada entrada por su peso, suma y se enciende solo si pasa el límite. La igualdad no alcanza.
- Distintos pesos pueden hacer la misma tabla. Se comprueban las filas, no los números.
- Ninguna unidad sola hace «una o la otra, pero no las dos» con esas dos entradas: sus cuatro condiciones se contradicen.
- Dos capas con límite en el medio sí pueden, y de más de una manera.

> **Fuente:** la red de dos capas, el papel de lo que va entre las capas y las curvas adaptan [Dive into Deep Learning, §4.1.2 y §4.1.4](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, unidades con límite en lugar de recorte, y ejemplos propios. La relación entre la curva y el ajuste, y que los pesos se aprenden, también se apoyan en [Speech and Language Processing, introducción del capítulo 6, §6.1 y §6.2](https://web.stanford.edu/~jurafsky/slp3/), en inglés. Solo enlace.
