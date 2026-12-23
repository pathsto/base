# Unir el par que más se repite

Un **token** es cada pedazo de texto que un modelo recibe como una unidad. Puede ser una letra, un signo, parte de una palabra, una palabra entera o incluso varias. El programa que parte el texto en tokens se llama **tokenizer**.

¿Cómo se deciden los pedazos? Un procedimiento muy usado es **byte pair encoding** (BPE). Empieza con pedazos chicos y une, una y otra vez, el par de vecinos que más se repite. Nadie le dice qué es una sílaba ni una palabra: solo cuenta.

## Las reglas de esta clase

1. Partí el texto en caracteres. El espacio también es un carácter. En papel se escribe `_`.
2. Contá cada par de pedazos **vecinos**, de izquierda a derecha.
3. Elegí el par con la cuenta más alta. **Si hay empate, gana el que aparece primero en el texto**, leyendo de izquierda a derecha.
4. Unilo en todos los lugares donde aparece, también de izquierda a derecha.
5. Volvé al paso 2 y **contá todo de nuevo**. Pará cuando hiciste las uniones que querías o cuando ningún par aparece dos veces.

## Un caso resuelto: `banana bandana`

Son 14 pedazos: `b a n a n a _ b a n d a n a`.

| Unión | Pares con más cuentas | Se une | Cómo queda | Pedazos |
| --- | --- | --- | --- | --- |
| 1 | `a`+`n` 4, `n`+`a` 3, `b`+`a` 2 | `a`+`n` | `b an an a _ b an d an a` | 10 |
| 2 | `b`+`an` 2, `an`+`a` 2 | `b`+`an` | `ban an a _ ban d an a` | 8 |
| 3 | `an`+`a` 2 | `an`+`a` | `ban ana _ ban d ana` | 6 |

Después de la tercera, ningún par se repite y se termina.

- **En la unión 2 hay empate.** Gana `b`+`an` porque está al comienzo del texto. Sin una regla de empate, dos personas podrían llegar a pedazos distintos, y las dos tendrían razón. Si ganara `an`+`a`, también quedarían 8 pedazos, pero serían otros.
- **Las cuentas cambian.** Al principio `n`+`a` tenía 3. Después de la primera unión ya no existe: todas las `n` quedaron adentro de `an`. Por eso hay que volver a contar y no alcanza con la primera lista.
- **Lo aprendido es la lista de uniones, en orden:** `a`+`n`, `b`+`an`, `an`+`a`.

## Un par que se pisa

En `aaa`, el par `a`+`a` aparece dos veces: la primera con la segunda, y la segunda con la tercera. Se cuentan las dos. Pero al unir, la del medio se usa una sola vez y queda `aa a`. Acá, contar 2 no quiso decir que hubiera dos uniones.

## Dos comprobaciones de papel

- La suma de todas las cuentas es la cantidad de pedazos menos uno. Con 14 pedazos tiene que dar 13.
- Al pegar los pedazos tiene que volver el texto, letra por letra.

## En qué se diferencia de los reales

Los tokenizers de los modelos grandes parten de la misma idea y le suman reglas propias. Muchos empiezan por los **bytes** con que la computadora guarda cada carácter: una `ñ` ocupa dos en UTF-8, la forma más común de guardar texto. También suelen separar antes el texto en palabras, números y signos, para que nada se una de un lado al otro. Y hacen decenas de miles de uniones con una cantidad enorme de texto. No todos usan BPE.

> **Fuente:** el procedimiento adapta la sección 3.2 de [Neural Machine Translation of Rare Words with Subword Units](https://aclanthology.org/P16-1162/), de Rico Sennrich, Barry Haddow y Alexandra Birch, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, regla de empate, espacios como un carácter más y ejemplos propios. La comparación con los reales se cuenta con palabras propias a partir de [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §2.4, de Dan Jurafsky y James H. Martin, y del README de [minbpe](https://github.com/karpathy/minbpe), de Andrej Karpathy, los dos en inglés. Solo enlace.
