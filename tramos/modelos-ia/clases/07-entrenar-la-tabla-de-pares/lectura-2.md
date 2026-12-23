# La temperatura divide los puntajes

La **temperatura** (*temperature*) es un número que hace el sorteo del próximo token más parejo o más concentrado. En la clase 4 se aplica sobre las proporciones: con temperatura 1/2, elevás cada una al cuadrado; con temperatura 2, le sacás la raíz cuadrada. Después volvés a dividir para que sumen 1.

Con puntajes alcanza con una cuenta: **dividí cada puntaje por la temperatura** antes de calcular las potencias.

## Con temperatura 1/2, resuelto

La fila es la de antes: puntajes 0, 1 y 2, con probabilidades 1/7, 2/7 y 4/7.

**Por los puntajes.** Dividir por 1/2 es multiplicar por 2. Quedan 0, 2 y 4. Las potencias son 1, 4 y 16, y el total, 21.

**Por las proporciones.** Los cuadrados de 1/7, 2/7 y 4/7 son 1/49, 4/49 y 16/49. Suman 21/49. Al dividir quedan 1/21, 4/21 y 16/21.

| Opción | Con temperatura 1 | Con temperatura 1/2 |
| --- | --- | --- |
| pan | 0.143 | 1/21 = 0.048 |
| leche | 0.286 | 4/21 = 0.190 |
| té | 0.571 | 16/21 = 0.762 |

Los dos caminos dan lo mismo, y no es casualidad. Elevar 2 al doble de un puntaje es multiplicar la potencia por sí misma: `2 ** 4` es `2 ** 2` por `2 ** 2`. O sea, es su cuadrado. Con temperatura 2 pasa al revés: elevar 2 a la mitad de un puntaje da la raíz cuadrada de su potencia.

Las proporciones son esas potencias divididas por 7. Al elevarlas al cuadrado, el 7 pasa a ser 49 en las tres. Como es el mismo número para toda la fila, se va al volver a dividir. Con cualquier otra temperatura pasa lo mismo: dividir los puntajes por ella equivale a elevar las proporciones a 1 dividido por la temperatura.

## Con temperatura 2: completá

Copiá en tu hoja y completá. Usá `2 ** 0.5` = 1.414.

- Los puntajes 0, 1 y 2 divididos por 2 quedan ____, ____ y ____.
- Las potencias son ____, ____ y ____, y el total, ____.
- Las probabilidades son ____, ____ y ____.
- Comparada con temperatura 1, la fila quedó más ____, porque las diferencias entre puntajes ____.

Guardá tus respuestas para el chequeo.

## Qué cambia y qué no

- **Cambia cuánto se separan las opciones.** Una temperatura mayor que 1 achica las diferencias entre puntajes, y la fila queda más pareja. Una entre 0 y 1 las agranda, y la fila se concentra.
- **No cambia el orden.** La opción con más puntaje sigue siendo la más probable.
- **No es lo mismo que sumar.** Sumar 3 a toda la fila deja las diferencias como estaban. Dividir por 3 achica a un tercio todas las que no son 0.
- **No sirve la temperatura 0.** No se puede dividir por 0. «Elegir siempre la más probable» es otra regla, no una división.

La temperatura tampoco cambia los puntajes guardados. Se aplica al elegir, y el modelo sigue siendo el mismo.

> **Fuente:** dividir los puntajes por la temperatura y su efecto adaptan [Dive into Deep Learning, §3.1.3.2](https://d2l.ai/chapter_linear-classification/softmax-regression.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, base 2, comparación con cuadrados y raíces, y ejemplos propios.
