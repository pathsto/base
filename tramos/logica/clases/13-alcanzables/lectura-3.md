# En qué sentido buscar

La búsqueda del bloque anterior contesta una pregunta: a dónde se llega desde un nodo. En un informe sobre caminos de ataque aparece también la pregunta inversa, quiénes pueden llegar a un nodo, y las dos se confunden fácil. Este bloque da los criterios; los casos del final los decidís sin ayuda.

## Dos preguntas, dos sentidos

- **¿A dónde llega u?** Se busca desde u, siguiendo las flechas en su sentido. Es lo que hiciste desde ana.
- **¿Quiénes llegan a z?** Se busca desde z, siguiendo las flechas **al revés**: en el grafo invertido de Lógica 11, donde cada arista (x, y) pasa a ser (y, x). Un recorrido de x a z en el grafo dado, leído de atrás para adelante, es un recorrido de z a x en el invertido, y al revés.

Las dos listas no tienen por qué parecerse. Desde diego se llega a 3 nodos. A diego llegan 9: diego y todos los que llegan a pc-02, porque la única arista que le llega a diego sale de pc-02.

**Seguí ese ejemplo en el invertido.** Con tu copia de `aristas.csv`, hacé los primeros cuatro llamados de la búsqueda desde diego en el grafo invertido. Las aristas invertidas que salen de un nodo son los renglones donde ese nodo es el **destino**: tomá sus orígenes en el orden de los renglones. Anotá cada nodo que se marca, su padre y el renglón del grafo dado que le corresponde a ese padre; diego, el origen, no tiene padre ni renglón. Fijate en qué sentido apunta, en el archivo, cada uno de esos renglones.

## Un nodo aislado

pc-viejo no tiene aristas. Desde pc-viejo se alcanza un solo nodo, pc-viejo, y ninguna búsqueda que empiece en otro nodo lo marca. Para afirmarlo no hace falta buscar desde los doce nodos restantes: el conjunto de todos los nodos menos pc-viejo no tiene ninguna arista que salga hacia pc-viejo, porque a pc-viejo no le llega ninguna.

## Qué dice el resultado y qué no

- **Un nodo marcado** tiene un camino desde el origen, que se arma con los padres y se puede revisar con `camino.py`.
- **Un nodo sin marcar no es alcanzable.** Cuando la búsqueda termina, miró todas las aristas de cada nodo marcado, y cada destino quedó marcado, porque ya lo estaba o porque lo marcó ahí. Entonces de los marcados no sale ninguna arista: son un conjunto sin salida, como los del primer bloque.
- **Sobre el dominio**, el resultado vale para el grafo, no para la red. Un nodo no alcanzable en el grafo puede serlo en el dominio, si el inventario no registró alguna relación; y un nodo alcanzable lo es en el grafo, con aristas que, como en Lógica 12, son posibilidades registradas.

## Decidí sin modelo

Casos propios y ficticios, sobre los archivos del dominio de prueba.

**Caso A.** Un informe dice: «Para saber quiénes pueden llegar a dc-01 corrimos la búsqueda desde dc-01. Marcó solo dc-01: nadie más puede llegar a dc-01». ¿Qué búsqueda había que correr? ¿Cuántos nodos llegan a dc-01, contándolo?

**Caso B.** Otro informe dice: «La búsqueda desde bruno no marcó a ana. Entonces, desde ana tampoco se llega a bruno». ¿Es cierta la conclusión? ¿Qué confunde el razonamiento?

En papel, decidí cada caso. Guardá tus respuestas antes del chequeo.

## Para llevarte

- z es alcanzable desde u si hay un recorrido, y entonces un camino, de u a z. En esta clase, u es alcanzable desde u.
- Un sí se justifica con un camino; un no, con un conjunto que contiene al origen, no contiene al destino y del que no sale ninguna arista. Una secuencia que falla no justifica nada.
- La búsqueda marca cada nodo una sola vez y no sigue aristas hacia nodos marcados. Por eso termina aunque haya ciclos, y los padres que anota dan un camino.
- «¿A dónde llega u?» se busca en el grafo dado, desde u; «¿quiénes llegan a z?», en el invertido, desde z.

> **Fuente.** Aplicación propia de la búsqueda de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), capítulo 6, introducción, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), al grafo invertido de Lógica 11. Los criterios y los dos casos son propios; los archivos y sus datos, ficticios.
