# Con una matriz

En el bloque anterior la búsqueda leía listas. En Lógica 11 viste otra forma de guardar el mismo grafo: la **matriz de adyacencia** (*adjacency matrix*), con una fila y una columna por nodo y un 1 en la casilla de la fila u y la columna z si u → z es una arista. Este bloque cuenta qué cambia en el trabajo de la búsqueda si lee la matriz. Una parte de la cuenta te toca completarla.

## La misma búsqueda, otra lectura

Con la matriz, la búsqueda es la misma, salvo la línea que recorre las aristas de v:

```text
buscar(v):
    marcar v
    para cada nodo w, en el orden de nodos.csv:
        si la casilla (v, w) tiene un 1 y w no está marcado:
            padre(w) ← v
            buscar(w)
```

La matriz no dice dónde están los 1 de una fila: para encontrarlos hay que **mirar la fila entera**, casilla por casilla. Acá lo que se cuenta son **casillas miradas**: cada vez que la búsqueda lee una casilla, tenga un 1 o un 0.

## Un caso para completar: desde ana

Caso ficticio, sobre los archivos de Lógica 11. El dominio tiene 13 nodos, así que cada fila tiene 13 casillas. La búsqueda llama a `buscar` una vez por nodo alcanzable, igual que con listas, y en cada llamada lee la fila de ese nodo:

- `buscar(ana)` lee la fila de ana: 13 casillas, con un solo 1, en la columna de ventas.
- `buscar(ventas)` lee la fila de ventas: 13 casillas, con un 1, en la de pc-01.
- `buscar(dc-01)` lee la fila de dc-01: 13 casillas, todas en 0. Con listas, dc-01 costaba una llamada y ninguna arista; con la matriz, cuesta 13 casillas, lo mismo que cualquier otro nodo.

Desde ana se alcanzan 12 nodos: son 12 filas de 13 casillas, **12 · 13 = 156 casillas miradas**, de las que solo 14 tienen un 1. La fila de pc-viejo no se mira, porque pc-viejo no se alcanza. La matriz entera tiene 13 · 13 = 169 casillas.

**Seguí el caso en tu matriz.** Antes de completar, buscá en tus notas de Lógica 11 la matriz del dominio, o armala con las 13 filas en el orden de `nodos.csv`. Tachá la fila de cada nodo que se alcanza desde ana y contá los 1 de las filas tachadas. ¿Coinciden con las 14 aristas miradas del bloque anterior? Después rodeá la única fila sin tachar.

**Para completar.** Hacé la misma cuenta desde soporte, que alcanza 11 nodos, y desde diego, que alcanza 3. En una tabla con tres columnas, origen, llamadas y casillas miradas, anotá ana, soporte y diego. Al lado, escribí las aristas miradas con listas que ya conocés: 14 desde ana, 13 desde soporte y 2 desde diego. ¿Qué cuenta depende del grado de los nodos alcanzados y cuál no?

## Lo que la matriz hace mejor

La matriz no pierde siempre. Para saber si una arista **u → z** existe, la matriz la contesta con una casilla. Con listas hay que recorrer la lista de u hasta encontrar z o terminarla: para saber si bruno → soporte existe se miran las dos aristas de bruno. Y para guardar el grafo, la matriz ocupa 169 casillas, haya 14 aristas o 150; las listas guardan una entrada por renglón de `aristas.csv`.

| operación | con listas | con matriz |
|---|---|---|
| recorrer las aristas que salen de v | tantas como el grado de salida de v | n casillas, la fila entera |
| saber si u → z es arista | hasta el grado de salida de u | 1 casilla |
| guardar el grafo | una entrada por nodo y una por arista | n · n casillas |

Acá n es la cantidad de nodos. La búsqueda hace muchas veces la primera operación y nunca la segunda. Antes de comparar dos cuentas de trabajo, fijate qué estructura lee cada una.

Guardá tu tabla antes del chequeo.

> **Fuentes.** La tabla es una adaptación de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, «Adjacency Matrices» y tabla 5.1, y del costo de la búsqueda con matriz de §5.5, «Analysis», [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, solo tres operaciones, en palabras en lugar de notación, y el pseudocódigo con matriz es propio, a partir del de Lógica 13. La misma comparación está en colaboradores de Wikipedia, [Adjacency list](https://en.wikipedia.org/w/index.php?title=Adjacency_list&oldid=1366823976), sección *Trade-offs*, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio es ficticio.
