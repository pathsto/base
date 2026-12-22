# ¿Y si el mazo es el doble?

Contar comparaciones permite hablar del trabajo sin cronómetro. Una persona rápida y una lenta tardan distinto con el mismo mazo, pero si siguen la misma hoja hacen las mismas comparaciones.

## Mismo tamaño, distinta cuenta

Casos ficticios. Estos mazos tienen cuatro cartas y se ordenan con la hoja de ordenar.

| Mazo, de arriba abajo | Comparaciones por carta | Total |
| --- | --- | --- |
| 1, 2, 3, 4 | 0 + 1 + 1 + 1 | 3 |
| 6, 2, 9, 4 | 0 + 1 + 1 + 3 | 5 |
| 4, 3, 2, 1 | 0 + 1 + 2 + 3 | 6 |

La primera carta nunca se compara. Cada una de las otras hace **por lo menos una** comparación y **como mucho tantas como cartas haya en la fila**. Por eso, con cuatro cartas, ningún mazo baja de 3 ni pasa de 6. «Ordenar cuatro cartas cuesta 5» no dice nada hasta que se aclare qué mazo era.

En el mazo que viene al revés, cada carta nueva es menor que todas las de la fila. El dedo llega siempre hasta el comienzo: cada carta se compara con **todas** las anteriores.

## Decidí antes de contar

Ahora los mazos tienen ocho cartas. Sin ejecutar la hoja, escribí tres números y la razón de cada uno:

- Buscar una carta que no está, en una fila de cuatro y en una de ocho.
- Ordenar un mazo de ocho que ya venía ordenado.
- Ordenar un mazo de ocho que venía al revés.

Al lado de cada cuenta escribí si al duplicar las cartas el trabajo se duplicó, quedó cerca del doble o creció más que eso. Defendé con palabras la del mazo al revés: ¿con cuántas cartas se compara la última que llega? Guardá la hoja. En el chequeo aparecen otros tamaños.

En Lógica se hace la misma pregunta sobre los recorridos de un grafo: cuánto crece la cuenta cuando crece lo que se recorre.

## Para llevarte

- Un invariante es una frase que vale cada vez que se va a leer la pregunta de una repetición. Se defiende en tres pasos: vale al empezar, cada vuelta la conserva y al salir dice algo útil.
- Para asegurar que una hoja termina, mostrá una cantidad entera que baje en **cada** vuelta y que no pueda bajar para siempre.
- Terminar y ordenar son promesas distintas. «La fila está ordenada» tampoco alcanza si se perdió una carta.
- Al duplicar un mazo, la cuenta puede duplicarse o crecer mucho más. Decí qué hoja usaste, qué mazo era y qué contaste.

Las cuentas para el mazo ordenado y para el mazo al revés son una adaptación de colaboradores de Wikipedia, [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), «Best, worst, and average cases», en inglés. La de la búsqueda, de [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513), «Análisis». [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, cuentas exactas en lugar de notación y mazos propios.

Que al duplicar la lista se duplica el máximo de comparaciones de la búsqueda es una adaptación de *Computer Science Field Guide*, Computer Science Education Research Group, University of Canterbury, [«Searching»](https://github.com/uccser/cs-field-guide/blob/7e323930cf6f0786b8c2aee2da88f1e526284f4e/csfieldguide/chapters/content/en/algorithms/sections/searching.md), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen y cartas en lugar de cajas.
