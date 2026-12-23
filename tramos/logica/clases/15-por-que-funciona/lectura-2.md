# Por qué los padres dan un camino

En Lógica 13 armaste caminos subiendo de padre en padre y los pasaste por `camino.py`. Eso comprobó algunos caminos de un grafo. Este bloque demuestra que **todos** los que dan los padres son caminos, en cualquier grafo. La demostración es por inducción fuerte (*strong induction*), como en Lógica 08, y tres de sus razones te toca completarlas.

## Qué se sabe del padre

En el pseudocódigo, `padre(w) ← v` se escribe en un solo lugar: dentro del bucle de `buscar(v)`, que recorre las aristas v → w, y solo si w no estaba marcado. Enseguida `buscar(w)` marca w, y desde ahí la condición «si w no está marcado» da falso. Entonces cada nodo marcado distinto de u tiene **un solo padre**, que no cambia más, y u no tiene padre.

## La afirmación

Numerá los nodos marcados en el orden en que se marcan: u es el 1.º, el siguiente es el 2.º, y así. Llamá P(k) a esta afirmación:

> Si v es el k-ésimo nodo marcado, subiendo de padre en padre desde v se llega a u, y esa lista, dada vuelta, es un camino de u a v en el que todos los nodos se marcaron en la posición k o antes.

Hay que demostrar P(k) para cada k desde 1 hasta la cantidad de marcados.

## La demostración, con tres razones para completar

**Caso base, k = 1.** El primer nodo marcado es u, porque `buscar(u)` es la primera llamada y empieza marcando. La lista es solo u: un camino de largo 0.

**Paso inductivo.** Suponé que P(1), P(2), …, P(k − 1) valen, y sea v el k-ésimo marcado, con k ≥ 2. Como v no es u, `buscar(v)` se llamó desde el bucle de alguna llamada `buscar(p)`, y ahí se anotó padre(v) = p.

- **(i)** p → v es una arista de `aristas.csv`. *Para completar: ¿por qué?*
- **(ii)** p se marcó antes que v. *Para completar: ¿por qué?*
- **(iii)** Por (ii), p es el j-ésimo marcado para algún j < k. Por la hipótesis P(j), subiendo desde p se llega a u, y la lista dada vuelta, u, …, p, es un camino en el que todos los nodos se marcaron en la posición j o antes.
- **(iv)** v no aparece en el camino u, …, p. *Para completar: ¿por qué?*

Con (i), agregar v al final de u, …, p da un recorrido de u a v; con (iv), no repite nodos: es un camino. Sus nodos se marcaron en la posición j o antes, y v en la k: vale P(k).

**Por qué inducción fuerte.** El padre del k-ésimo no tiene por qué ser el (k − 1)-ésimo. Desde ana, eli es el 12.º marcado y su padre, pc-01, el 3.º. Por eso el paso supone P(j) para cualquier j < k, no solo P(k − 1).

## Un caso del dominio

Caso ficticio, sobre los archivos de Lógica 11. En la búsqueda desde ana, dc-01 es el 9.º marcado. Subiendo de padre en padre: dc-01 (9.º), admins-dominio (8.º), diego (7.º), pc-02 (6.º), soporte (5.º), bruno (4.º), pc-01 (3.º), ventas (2.º), ana (1.º). Las posiciones bajan en cada paso, como dice (ii), y por eso no se repite ningún nodo. Dada vuelta, la lista es un camino de largo 8; cada par seguido es un renglón de `aristas.csv`, como dice (i).

## Qué dice y qué no dice

La afirmación tiene una consecuencia: **todo nodo marcado es alcanzable desde u**, porque tiene un camino desde u. No dice lo contrario, que todo alcanzable quede marcado: eso es otra afirmación y es el tema del bloque siguiente. Tampoco dice que el camino sea el más corto ni el único.

**Seguí el caso en el archivo.** Con la tabla de padres que armaste en Lógica 13 desde ana, subí de padre en padre desde srv-archivos y anotá la posición de marcado de cada nodo. Para cada par padre → hijo, buscá su renglón en tu copia de `aristas.csv` y escribí al lado la letra (i). ¿Cuántos renglones marcaste? ¿Qué posición tiene el padre de srv-archivos, y por qué no es la 9.ª?

**Para completar.** Escribí en tu hoja las razones de (i), (ii) y (iv). Cada una sale de mirar el pseudocódigo o de lo que ya se demostró en este bloque. Guardalas antes del chequeo.

> **Fuentes.** La demostración es una adaptación de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, segundo párrafo de la demostración del lema, «by induction on the order in which vertices are marked», [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, el padre de la versión recursiva de Lógica 13, el paso dividido en cuatro partes con tres para completar y la parte que muestra que no se repiten nodos, que Erickson resuelve contando aristas. El caso del dominio es propio y ficticio.
