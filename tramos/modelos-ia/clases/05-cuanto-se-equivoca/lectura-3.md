# Lo que el modelo daba por imposible

Caso ficticio. Un modelo se armó contando qué token sigue a cada uno en un texto. Es una **tabla de pares**. La probabilidad es una división: las veces que siguió ese token sobre el total de su fila. Su lista tiene 8 tokens. Esta es la fila de «gato»:

| Después de «gato» | come | duerme | los otros 6 | Total |
| --- | --- | --- | --- | --- |
| Cuenta | 3 | 1 | 0 | 4 |
| Probabilidad | 3/4 | 1/4 | 0 | 1 |

En el texto con el que lo miden aparece «gato pan». Ese par nunca se vio: su probabilidad es 0. ¿Cuántas veces partís 1 al medio para llegar a 0?

Nunca llegás. Cada mitad es más chica que la anterior y sigue siendo más que 0. **No hay ningún número de bits para poner ahí.** El modelo dijo que era imposible, y pasó.

## Tres arreglos que engañan

- **Saltear ese token.** El promedio queda más bajo justo donde el modelo falló peor. Cuantos más pares declare imposibles, menos lo miden. Además, los dos modelos dejan de medirse con los mismos tokens.
- **Anotar 0 bits.** Cero bits quiere decir «estaba seguro y acertó». Es lo contrario.
- **Anotar un número grande, elegido a mano.** Con 10 puede ganar un modelo y con 30, el otro. Y la tabla sigue diciendo que es imposible.

El problema está en la tabla. Que un par no haya aparecido en un texto corto no lo hace imposible.

## Una salida simple: sumar 1

Antes de medir, sumale 1 a **cada** cuenta de la fila, también a las que tienen 0. El total crece tanto como tokens haya en la lista: acá, 4 + 8 = 12.

| Después de «gato» | come | duerme | cada uno de los otros 6 | Total |
| --- | --- | --- | --- | --- |
| Cuenta más 1 | 4 | 2 | 1 | 12 |
| Probabilidad | 4/12 | 2/12 | 1/12 | 1 |

Ahora «pan» tiene 1/12 = 0,083: la tabla de sorpresas da 3,59 bits. Mucho, pero se puede sumar.

La fila tiene que seguir sumando 1: 4 + 2 + 6 × 1 = 12. Por eso, lo que ganan los pares nuevos lo pierden los conocidos. «Come» bajó de 3/4 a 1/3. No es gratis.

## Las reglas para que valga

- **Se decide antes de medir**, sin mirar qué tokens siguieron.
- **Se aplica igual a los dos modelos**, en todas las filas y con la misma lista de tokens, incluido `<fin>`.
- **Se dice en el informe.** Cuánto sumar es una decisión. Si sumás 0,5 en lugar de 1, el total crece 0,5 por cada token de la lista: acá, 8 × 0,5 = 4. La fila pasa de 4 a 8, y «pan» queda en 0,5/8, que es 1/16. Sumar 1 es lo más simple, y en filas con pocas cuentas les saca mucho a los pares conocidos. Si dos modelos quedan muy cerca, el ganador puede cambiar con otra cantidad. Cómo elegirla se ve en la clase 8, si querés seguir.

Todo esto supone que cada token de la prueba está en la lista. Qué hacer con una palabra que no está también se ve en esa clase.

## Para llevarte

- La sorpresa cuenta cuántas veces se parte 1 al medio para llegar a la probabilidad que el modelo le daba a lo que siguió.
- El promedio compara dos modelos si los dos se miden con los mismos tokens, todos los que siguieron.
- Una probabilidad de 0 no tiene sorpresa que se pueda anotar. No se saltea: se cambia la tabla antes de medir, igual para los dos.
- El promedio habla de ese texto. No dice si lo que el modelo escribe es verdad.

> **Fuente:** que un modelo que declara imposible algo que ocurre tiene una sorpresa sin límite está adaptado de [Information Theory, §25.1.2.1](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), en *Dive into Deep Learning*, de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, explicación con mitades, y caso y tablas propios. Sumar 1 a todas las cuentas se conoce como *Laplace smoothing*; está en §3.6.1 de [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, en inglés. Solo enlace.
