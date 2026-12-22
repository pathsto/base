# ¿Firmarías estas notas? (20 min)

**Ayuda permitida:** sin ayuda. Leé las notas ficticias sobre el trabajo de la búsqueda. Contienen **tres afirmaciones equivocadas**. Antes de revisar, marcá cuáles firmarías. Para cada una que rechaces, presentá una cuenta, un grafo chico, un renglón de los archivos del dominio o una salida de `costo.py` que la refute, y escribí una corrección. Defendé también las que mantengas, con un ejemplo o una razón de la clase.

Un compañero preparó estas notas para estudiar. Hablan de la búsqueda de Lógica 13, que marca cada nodo al entrar y no sigue aristas hacia nodos marcados, sobre grafos dirigidos finitos y sobre el grafo del dominio de prueba.

## Notas de estudio

1. Con listas, la búsqueda desde u llama a buscar una vez por cada nodo alcanzable desde u, contando a u.
2. Con listas, la búsqueda desde u mira todas las aristas que salen de los nodos alcanzables, también las que llevan a un nodo ya marcado: en total, la suma de sus grados de salida.
3. Con matriz, la búsqueda desde ana mira 12 filas de 13 casillas: 156 casillas, aunque solo 14 tengan un 1.
4. Con matriz, la búsqueda desde diego mira 9 casillas: alcanza 3 nodos, y de cada fila lee solo las columnas de esos 3.
5. El barrido total del dominio, con las marcas conservadas entre búsquedas, hace 13 llamadas y mira 14 aristas con listas, en cualquier orden de nodos.csv.
6. Las 13 búsquedas separadas, una desde cada nodo y borrando las marcas antes de cada una, miran en total las mismas 14 aristas que el barrido total.
7. Una búsqueda con listas cuesta lo mismo desde cualquier origen, n llamadas y m aristas, porque su costo es O(n + m).
8. En la cadena de n nodos, con listas, la búsqueda desde el nodo 1 hace n llamadas y mira n − 1 aristas: 2n − 1 = O(n), con c = 2 y n₀ = 1.

> **Fuente.** Aplicación propia del análisis de la búsqueda de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, §5.5 y §5.6, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de la definición de O de colaboradores de Wikipedia, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), a unas notas ficticias sobre el dominio de prueba.
