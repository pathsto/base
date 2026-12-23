# Desde un origen o el grafo entero

Hasta acá cada búsqueda empezó en un origen y miró solo lo que se alcanza desde ahí. A veces hace falta recorrer **el grafo entero**. En el video, el profesor lo hace con un bucle sobre todos los nodos y se pregunta si el costo se multiplica. Este bloque da los criterios; los casos del final los decidís sin ayuda.

## El barrido total

El **barrido total** (*full sweep*) recorre los nodos en el orden de `nodos.csv` y empieza una búsqueda en cada uno que todavía no esté marcado. Las marcas **no se borran** entre una búsqueda y la siguiente:

```text
barrer():
    para cada nodo v, en el orden de nodos.csv:
        si v no está marcado:
            buscar(v)
```

En el dominio, la primera búsqueda empieza en ana y marca 12 nodos. El bucle pasa por los demás, ya marcados, y en pc-viejo empieza la segunda, que marca solo a pc-viejo.

¿Cuánto cuesta? El bucle de afuera revisa los 13 nodos. Adentro, cada nodo se marca una sola vez en todo el barrido, porque las marcas se conservan: son **13 llamadas** en total, no 13 por búsqueda. Y la lista de cada nodo se recorre una vez, en su única llamada: son **14 aristas miradas**, la suma de todos los grados de salida. Con la matriz, cada nodo lee su fila una vez: 13 · 13 = **169 casillas**, la matriz entera.

Tienta pensar «un bucle de 13 vueltas con una búsqueda adentro cuesta 13 búsquedas». Falla porque las búsquedas de adentro no empiezan de cero: se detienen en lo que las anteriores ya marcaron.

## Barrido total no es buscar desde cada nodo

Para saber **a dónde llega cada uno** de los 13 nodos, el barrido no alcanza: en el orden dado de `nodos.csv`, bruno, por ejemplo, nunca es el origen de una de sus búsquedas, y cada búsqueda marca solo lo que las anteriores dejaron sin marcar. Una forma que sí lo contesta es lanzar una búsqueda desde cada origen, 13 búsquedas separadas, borrando las marcas antes de cada una. Esas 13 búsquedas suman los alcanzables de cada origen, 12 desde ana, 11 desde bruno, y así: 90 llamadas y 98 aristas miradas, contra 13 y 14 del barrido.

## Dos grafos de prueba

Para ver cómo crece cada cuenta hacen falta grafos de distintos tamaños. Estos dos son propios, con nodos 1 a n:

- **La cadena** (*chain*): una arista de cada k a k + 1, para k de 1 a n − 1. Tiene n − 1 aristas.
- **Todos con todos** (*all-to-all*): una arista de cada nodo a cada uno de los otros. Tiene n(n − 1) aristas.

Desde el nodo 1 de la cadena, con listas, la búsqueda hace n llamadas y mira n − 1 aristas: con n = 100, 100 y 99. Con matriz, n filas de n casillas: 10 000. Desde el nodo n, con listas, cuesta 1 llamada y 0 aristas.

## Cómo se dice cuánto crece

Para comparar cuentas que dependen de n se usa la notación O (*big O*). Una cuenta f(n) es **O(g(n))** si existen una constante c > 0 y un umbral n₀ tales que f(n) ≤ c · g(n) para todo n ≥ n₀. Por ejemplo, la cuenta con listas desde el nodo 1 de la cadena, n + (n − 1) = 2n − 1, es O(n): con c = 2 y n₀ = 1, 2n − 1 ≤ 2n. O(n) es una cota superior, no la cuenta exacta.

## Decidí sin modelo

Casos propios y ficticios.

**Caso A.** En el grafo todos con todos con n = 100, ¿cuántas aristas mira la búsqueda con listas desde el nodo 1? ¿Cuántas casillas, con matriz? ¿Cuál conviene, y por qué la respuesta no es la misma que en la cadena?

**Caso B.** Un compañero dice: «En la cadena de n nodos, el barrido total hace un bucle de n vueltas y cada búsqueda puede hacer hasta n llamadas, así que hace n · n llamadas». ¿Cuántas llamadas hace el barrido? ¿Y cuántas suman las n búsquedas separadas, una desde cada nodo?

En papel, decidí cada caso. Guardá tus respuestas antes del chequeo.

## Para llevarte

- Con listas, una búsqueda desde u hace una llamada por nodo alcanzable y mira las aristas que salen de ellos. Con matriz, mira n casillas por nodo alcanzable.
- El barrido total conserva las marcas: cuesta n llamadas y m aristas en total, con m la cantidad de aristas, o n · n casillas con matriz. Buscar desde cada nodo por separado contesta otra pregunta y puede costar mucho más: en el dominio, 90 llamadas contra 13. Solo cuestan lo mismo si ninguna búsqueda alcanza otro nodo, como en un grafo sin aristas.
- f(n) = O(g(n)) dice que, desde algún n₀, f no pasa de una constante por g. Un caso que termina rápido no dice cómo crece la cuenta.

> **Fuentes.** El barrido total es una adaptación de la función *WFSAll* de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.6, «Disconnected Graphs», y de *DFSAll*, [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), figura 6.2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, el orden fijado por `nodos.csv` y las cuentas exactas del dominio. La definición de O, con una constante y un umbral, es una adaptación de colaboradores de Wikipedia, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064), introducción, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), con n en lugar de x. La misma definición está en Mathematics for Computer Science, definición 13.7.9, que solo se enlaza en la práctica. Los grafos de prueba, los casos y el dominio son propios y ficticios.
