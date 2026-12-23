# ¿Firmarías estas notas? (20 min)

**Ayuda permitida:** sin ayuda. Leé las notas ficticias sobre las demostraciones de la clase. Contienen **tres afirmaciones equivocadas**. Antes de revisar, marcá cuáles firmarías. Para cada una que rechaces, presentá la evidencia que la refuta: un grafo chico, un renglón de los archivos del dominio, una salida de `verificar.py` o el paso de una demostración que no se cumple. Escribí una corrección. Defendé también las que mantengas, con una razón de la clase.

Un compañero preparó estas notas para estudiar. Hablan de la búsqueda de Lógica 13, que marca cada nodo al entrar y no sigue aristas hacia nodos marcados, en grafos dirigidos finitos, con n nodos y m aristas, y una búsqueda desde u.

## Notas de estudio

1. La terminación no necesita que el grafo no tenga ciclos: usa que cada llamada marca un nodo que no estaba marcado, que las marcas no se borran y que cada lista de adyacencia es finita.
2. Sin marcas, la búsqueda también termina en cualquier grafo finito: cada lista tiene una cantidad finita de renglones, así que cada llamada termina de recorrer la suya.
3. Que padre(w) → w sea una arista sale del pseudocódigo: padre(w) ← v se escribe solo dentro del bucle de buscar(v), que recorre las aristas v → w.
4. Subiendo de padre en padre desde un nodo marcado no se repite ningún nodo: cada padre se marcó antes que su hijo, así que la posición de marcado baja en cada paso.
5. Todo nodo alcanzable desde u queda marcado: desde cada nodo marcado se sube por los padres hasta u, así que hay un camino de u hasta él, y eso es lo que significa ser alcanzable.
6. En la demostración por contradicción sirve cualquier recorrido de u a z, aunque repita nodos: tiene una primera posición con un nodo sin marcar, y no es la de u.
7. El camino que dan los padres es el más corto desde el origen: como no repite nodos, no tiene desvíos que se puedan acortar.
8. Si la búsqueda marca al sacar de una pila y descarta los marcados, un nodo puede entrar varias veces, y la terminación se demuestra contando los pares que entran, a lo sumo 1 + m.

> **Fuente.** Aplicación propia de las demostraciones de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), a unas notas ficticias.
