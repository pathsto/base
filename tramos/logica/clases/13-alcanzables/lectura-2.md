# Una búsqueda que recuerda

En el bloque anterior armaste a mano el conjunto de alcanzables desde soporte, fila por fila. Este bloque escribe ese trabajo como un procedimiento que se puede seguir sin pensar: la búsqueda en profundidad (*depth-first search*). Una parte de la traza te toca completarla.

## El procedimiento

La búsqueda guarda dos cosas: qué nodos ya están **marcados** y, para cada nodo marcado, su **padre**, el nodo desde cuya lista se lo descubrió. Al empezar no hay nada marcado, y el origen no tiene padre.

```text
buscar(v):
    marcar v
    para cada arista v → w, en el orden de los renglones de aristas.csv:
        si w no está marcado:
            padre(w) ← v
            buscar(w)
```

Para buscar desde u, se llama `buscar(u)`. Cuando termina, los nodos marcados son exactamente los alcanzables desde u, y u entre ellos.

Tres decisiones están fijas, para que todos hagan la misma traza:

- **Se marca al entrar**, antes de recorrer la lista de aristas del nodo.
- **Antes de seguir una arista se mira si el destino está marcado.** Si lo está, la arista se salta.
- **Las aristas que salen de un nodo se miran en el orden de los renglones** de `aristas.csv`. Con otro orden, la traza cambia; el conjunto de marcados, no.

Cuando `buscar(v)` termina de recorrer su lista, vuelve al nodo que la llamó, que sigue con su próxima arista. Esa vuelta atrás es lo que hace que la búsqueda llegue primero lo más lejos posible por una rama y después pruebe las otras.

## Una traza para completar

Caso ficticio, sobre los archivos de Lógica 11. La búsqueda desde ana empieza así:

1. `buscar(ana)`: marca ana. Su única arista es ana → ventas; ventas no está marcado: padre(ventas) = ana.
2. `buscar(ventas)`: marca ventas. ventas → pc-01: padre(pc-01) = ventas.
3. `buscar(pc-01)`: marca pc-01. Su primera arista es pc-01 → bruno: padre(bruno) = pc-01.
4. `buscar(bruno)`: marca bruno. Su primera arista, bruno → ventas, lleva a un nodo **marcado**: se salta. La segunda, bruno → soporte: padre(soporte) = bruno.
5. `buscar(soporte)`: marca soporte. Su primera arista es soporte → pc-02…

**Seguí los cuatro pasos en el archivo.** Antes de completar, subrayá en tu copia de `aristas.csv` los renglones que usa cada uno de los pasos 1 a 4 y escribí al lado el número de paso. El paso 4 usa dos: el de la arista que se salta y el de la que se sigue. Después de cada paso, anotá también los llamados que quedan abiertos esperando la vuelta, del primero al último: después del paso 2 son `buscar(ana)` y `buscar(ventas)`. Esa lista te dice a quién volver cuando un nodo se queda sin aristas.

**Para completar.** Seguí vos desde el paso 5, con tu copia de `aristas.csv`, hasta que `buscar(ana)` termine. Anotá en una tabla, en orden, cada nodo que se marca y su padre. Cuando un nodo no tenga más aristas, volvé al que lo llamó y seguí con la arista siguiente de ese. Anotá también cada arista que se salta, como bruno → ventas. Contá cuántos nodos quedaron marcados.

Después respondé en tu hoja: en el paso 4, ¿qué habría pasado si la búsqueda no mirara si ventas estaba marcado? Escribí los cinco llamados que seguirían.

## El camino que dan los padres

Con la tabla de padres se arma un camino desde el origen hasta cualquier nodo marcado: se empieza en ese nodo, se sube al padre, después al padre del padre, y así hasta llegar al origen, que no tiene padre. Dada vuelta, esa lista es un camino: cada par seguido es una arista, porque el padre descubrió al hijo desde su propia lista, y no se repite ningún nodo, porque cada padre se marcó antes que su hijo.

Guardá tu tabla antes del chequeo.

> **Fuentes.** El procedimiento es una adaptación de la segunda versión de DFS de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), capítulo 6, introducción, que mira si el destino está marcado antes de seguirlo y anota el padre, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción al castellano del pseudocódigo, sin las subrutinas de preprocesamiento y posprocesamiento, con el orden de las aristas fijado por el archivo; la traza y el caso son propios. El mismo array (la lista) de padres está en colaboradores de Wikipedia, [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009), sección «Pseudocódigo», [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio es ficticio.
