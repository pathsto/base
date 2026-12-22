# Por qué no se escapa ningún alcanzable

Falta la afirmación que hace útil a la búsqueda: si un nodo no quedó marcado, no es alcanzable. En Lógica 13 lo justificaste en casos, con un conjunto sin salida. Este bloque lo demuestra para cualquier grafo, y después los casos del final los decidís sin ayuda.

## La afirmación y cómo se ataca

**Afirmación.** Si z es alcanzable desde u, cuando `buscar(u)` termina, z está marcado.

La demostración es por contradicción (*proof by contradiction*): se supone lo contrario y se llega a algo imposible. Lo contrario de «todo alcanzable queda marcado» es, como en Lógica 03, «**existe** un alcanzable que no queda marcado».

## La demostración

Suponé que existe un nodo z alcanzable desde u que, al terminar la búsqueda, no está marcado.

1. Como z es alcanzable, hay un recorrido de u a z: una lista de nodos que empieza en u, termina en z y en la que cada par seguido es una arista.
2. El primer nodo de la lista, u, está marcado, y el último, z, no. Entonces hay posiciones de la lista con un nodo sin marcar, y entre ellas hay **una primera**. Es el principio del buen orden (*well-ordering principle*): si algún número natural cumple una propiedad, hay un primero que la cumple. Llamá w al nodo de esa posición.
3. w no está en la primera posición, porque ahí está u, que está marcado. Llamá v al nodo que está justo antes de w en la lista. Como w está en la primera posición sin marcar, v está marcado, y v → w es una arista.
4. Como v está marcado, `buscar(v)` se llamó. La búsqueda terminó, por el primer bloque, así que esa llamada recorrió su lista entera, y en ella está la arista v → w.
5. Cuando la miró, o w ya estaba marcado, o no lo estaba y `buscar(w)` lo marcó. En los dos casos w quedó marcado, y las marcas no se borran: al terminar, w está marcado.

El paso 5 contradice el 2, donde w estaba sin marcar al terminar. Entonces no existe tal z: todo alcanzable queda marcado.

Dos detalles. El recorrido no tiene que ser un camino: aunque repita nodos, la primera posición sin marcar existe igual. Y el paso 4 usa la terminación: si la búsqueda se cortara antes de recorrer todas las listas, la demostración no valdría.

## Las tres juntas

Con el bloque anterior, los marcados son **exactamente** los alcanzables: todo marcado es alcanzable, por los padres, y todo alcanzable queda marcado, por esta demostración. El conjunto sin salida de Lógica 13 es el mismo argumento: si un alcanzable quedara afuera, el recorrido hasta él saldría del conjunto de marcados por una arista v → w.

**Seguí el caso en el archivo.** Caso ficticio, sobre los archivos de Lógica 11. Desde soporte se marcan 11 nodos y quedan afuera ana y pc-viejo. En tu copia de `aristas.csv`, tachá los renglones cuyo origen es ana o pc-viejo y, en los demás, mirá el destino. ¿Hay algún renglón con el origen marcado y el destino sin marcar? Sería una arista v → w como la del paso 3, y la demostración dice que no puede existir.

## Decidí sin modelo

Casos propios y ficticios.

**Caso A.** En §5.5, Erickson guarda pares (padre, nodo) en una bolsa. Usá una pila como bolsa. Al sacar un par, descartalo si el nodo ya está marcado. Si no, marcalo, anotá el padre y agregá un par por cada arista saliente. En este grafo dirigido cada arista se agrega una vez desde su origen marcado. En el análisis no dirigido del libro se cuenta una vez por extremo. Desde ana entran 15 pares para 12 marcas. ¿Qué contás para demostrar que termina?

**Caso B.** Imaginá que agregás `ana,soporte,miembro_de` al final de `aristas.csv`. ¿Que los padres no repitan nodos garantiza que den el camino más corto de ana a soporte?

En papel, decidí cada caso. Guardá tus respuestas antes del chequeo.

## Para llevarte

- La búsqueda termina porque cada llamada marca un nodo nuevo y las marcas no se borran: a lo sumo n llamadas, cada una con una lista finita. Sin marcas, basta un ciclo alcanzable para que no termine.
- Los padres dan un camino: cada padre → hijo es una arista y cada padre se marcó antes que su hijo. Se demuestra por inducción fuerte en el orden de marcado.
- Todo alcanzable queda marcado: si no, el primer nodo sin marcar de un recorrido tendría un anterior marcado cuya llamada lo habría visto.
- Las demostraciones prometen un camino, no el más corto. Una variante de la búsqueda obliga a revisar cada demostración, no a correr más casos.

> **Fuentes.** El caso A sigue a Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, el algoritmo con pares y «Analysis», [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: traducción y el dominio. En la misma sección, Erickson demuestra que todo alcanzable queda marcado por inducción en la distancia; la demostración por contradicción con el primer nodo sin marcar es propia y se compara con la suya en la práctica. El principio del buen orden es una adaptación de colaboradores de Wikipedia, [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808), introducción y «Enunciado», [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Los casos y el dominio son propios y ficticios.
