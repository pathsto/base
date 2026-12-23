# Qué dice un parecido alto

En las notas de la primera lectura, `gata` y `perra` tienen un parecido de 0,87 y nunca están en la misma nota. `sigue` y `pelota` están juntas en dos y tienen 0,60. El parecido no mide si dos palabras aparecen juntas. Mide si tienen **las mismas vecinas**.

## Lo contrario también queda cerca

Caso ficticio, con cuentas inventadas de los avisos de una terminal:

| | tren | micro | temprano | andén |
| --- | --- | --- | --- | --- |
| `llega` | 6 | 5 | 3 | 2 |
| `sale` | 5 | 6 | 3 | 2 |
| `parte` | 1 | 0 | 0 | 1 |

`llega` y `sale` significan lo contrario. Su parecido es 0,99. `sale` y `parte` acá quieren decir lo mismo. Su parecido es 0,58.

No hay un error de cuentas. El tren llega temprano y el tren sale temprano: donde entra una palabra, entra la otra. El programa ve esos lugares, y nada en ellos dice que una acción deshace a la otra. `parte` se usó poco, y nunca cerca de `micro` ni de `temprano`.

Pasa también con textos grandes. Un trabajo de 2016 lo cuenta así: estos modelos devuelven juntos sinónimos y opuestos, y no alcanzan a distinguirlos bien. No es que los contrarios queden siempre más cerca que los sinónimos. Los dos pueden quedar cerca, y el número solo no dice cuál es cuál.

## Tres cosas que mueven el número

**Las palabras que están en todos lados.** El producto de `gata` y `perra` es 10, y 9 vienen de la columna `la`. Sin esa columna, el parecido baja de 0,87 a 0,41. Antes de creerle a un número, mirá qué columnas lo forman.

**Las pocas apariciones.** Con una sola nota por palabra es fácil llegar a 1,00, y una nota más puede cambiarlo todo. Al lado del parecido va cuántas veces apareció cada una.

**La ventana.** Es una decisión tuya. En textos grandes, las ventanas cortas tienden a acercar palabras que ocupan el mismo lugar en la frase; las largas, palabras del mismo tema. En un texto chico puede no notarse.

## Dónde están los vectores en un modelo grande

Los modelos de lenguaje grandes también usan un vector por token. No lo llenan contando: empiezan con números cualquiera y los ajustan al entrenar, como se ve en la clase 12. A esos vectores se los llama *embeddings*. Sus números pueden ser negativos, y entonces el parecido puede bajar de 0 hasta −1. Un número negativo tampoco quiere decir que dos palabras signifiquen lo contrario: habla de los números de los vectores, no del significado.

Contar a mano sirve para ver de dónde sale la cercanía. Que dos vectores estén cerca dice que esas palabras se usan de manera parecida en ese texto. No dice que signifiquen lo mismo.

## Decidí antes de seguir

Caso ficticio, con números inventados. El programa de ayuda de un banco lee pedidos. Si no tiene respuesta para una palabra, la cambia por la más cercana y contesta. Alguien escribe: «quiero activar los avisos».

| Palabra | Parecido con `activar` | Apariciones |
| --- | --- | --- |
| `desactivar` | 0,95 | 210 |
| `encender` | 0,71 | 40 |

¿Dejarías que haga el cambio? ¿Subir el mínimo aceptado a 0,90 lo arregla? ¿Qué control agregarías? Guardá tu decisión para el chequeo.

## Para llevarte

- Un vector de vecinas es una lista de cuentas con las columnas siempre en el mismo orden. La ventana y los bordes se fijan antes.
- El parecido es el producto dividido por los dos largos. Si un vector es todo cero, no hay parecido que calcular.
- Un parecido alto dice que dos palabras tienen vecinas parecidas en ese texto. Pueden significar lo mismo, lo contrario o ninguna de las dos cosas.
- Al lado del número van la ventana, las apariciones y las columnas que más aportan.

Fuentes: Kim Anh Nguyen, Sabine Schulte im Walde y Ngoc Thang Vu (2016), [Integrating Distributional Lexical Contrast into Word Embeddings for Antonym-Synonym Distinction](https://aclanthology.org/P16-2074/), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis de una idea de la introducción. El efecto de la ventana se explica con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing, capítulo 5, sección 5.7](https://web.stanford.edu/~jurafsky/slp3/5.pdf), en inglés; solo enlace. Los casos y las cuentas son propios.
