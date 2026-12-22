# ¿Firmarías estas notas? (20 min)

**Ayuda permitida:** sin ayuda. Leé las notas ficticias sobre alcanzabilidad y búsqueda. Contienen **tres afirmaciones equivocadas**. Antes de revisar, marcá cuáles firmarías. Para cada una que rechaces, presentá un camino, un conjunto sin salida, un grafo chico o un renglón de los archivos del dominio que la refute, y escribí una corrección. Defendé también las que mantengas, con un ejemplo o una razón de la clase.

Un compañero preparó estas notas para estudiar. Hablan de grafos dirigidos finitos, con las definiciones de la clase, y del grafo del dominio de prueba.

## Notas de estudio

1. z es alcanzable desde u si hay un recorrido de u a z; por el teorema de Lógica 12, eso pasa si y solo si z es u o hay un camino de u a z.
2. Desde diego se alcanzan 3 nodos, contando a diego: de {diego, admins-dominio, dc-01} no sale ninguna arista hacia afuera.
3. Desde soporte se llega a bruno y desde bruno a soporte; por eso, en el dominio de prueba, alcanzar es una relación simétrica.
4. Alcanzar es transitiva: si de u se llega a b y de b se llega a z, juntando los dos recorridos se llega de u a z.
5. La búsqueda que marca cada nodo al entrar y no sigue aristas hacia nodos marcados termina aunque el grafo tenga ciclos: cada llamada marca un nodo nuevo, y hay finitos.
6. La búsqueda que no marca los nodos también termina en el dominio de prueba, porque ningún camino tiene más de 12 aristas.
7. Desde pc-02 se alcanzan 4 nodos, contando a pc-02: pc-02, diego, admins-dominio y dc-01.
8. La búsqueda desde ana no marca a pc-viejo. Para justificarlo alcanza con mostrar que ana, ventas, pc-01, eli no sigue: de eli no sale ninguna arista.

> **Fuente.** Aplicación propia de la búsqueda de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), capítulo 6, introducción, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y de las definiciones de Lógica 12, a unas notas ficticias sobre el dominio de prueba.
