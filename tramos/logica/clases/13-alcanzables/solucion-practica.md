# Volvé a tu primera predicción

## La búsqueda en el libro de Erickson

1. En §5.2, un vértice v es alcanzable desde u en un grafo dirigido si y solo si el grafo tiene un recorrido dirigido de u a v, «y por lo tanto un camino dirigido». El paréntesis se justifica con el teorema de Lógica 12: si hay un recorrido entre dos nodos distintos, el más corto es un camino; y si los nodos son el mismo, el camino de largo 0. Erickson usa *walk* y *path* como Mathematics for Computer Science y como esta clase.
2. La primera versión llama a DFS(w) para cada arista v → w y mira adentro si w ya está marcado; la segunda mira antes de llamar, así que llama a DFS una sola vez por nodo, y además anota parent(w) ← v. La de la lectura 2 es la segunda, sin las subrutinas de antes y después de visitar. reach(v) es el conjunto de vértices alcanzables desde v, y Erickson aclara que incluye a v: al terminar DFS(v), con todo desmarcado al empezar, los marcados son exactamente reach(v).
3. Con pila:

   | vuelta | se saca | qué pasa | bolsa después (el último, arriba) |
   |---|---|---|---|
   | 1 | (ninguno, 1) | marca 1, padre ninguno; pone (1, 2) y (1, 3) | (1, 2), (1, 3) |
   | 2 | (1, 3) | marca 3, padre 1; pone (3, 1) y (3, 4) | (1, 2), (3, 1), (3, 4) |
   | 3 | (3, 4) | marca 4, padre 3; no pone nada | (1, 2), (3, 1) |
   | 4 | (3, 1) | 1 ya está marcado: se descarta | (1, 2) |
   | 5 | (1, 2) | marca 2, padre 1; pone (2, 3) | (2, 3) |
   | 6 | (2, 3) | 3 ya está marcado: se descarta | vacía |

   Se marcan 1, 3, 4, 2. El 3 entra dos veces, desde 1 y desde 2. Entran 6 pares: el inicial y uno por cada una de las 5 aristas, porque cada nodo marcado pone todas sus aristas.
4. La recursiva marca 1, 2, 3, 4: desde 1 sigue primero 1 → 2; desde 2, 2 → 3; desde 3 salta 3 → 1, porque 1 está marcado, y sigue 3 → 4. El orden no coincide con el de la pila: la pila saca primero la última arista que puso, (1, 3), y la recursiva sigue primero la primera de la lista. El conjunto sí coincide: los cuatro nodos. En este grafo, si las aristas de cada nodo se pusieran en la pila en el orden inverso, el orden de la pila coincidiría con el de la recursiva.
5. Con cola, se saca (ninguno, 1), (1, 2), (1, 3), (2, 3), (3, 1) y (3, 4): marca 1, 2 y 3, descarta (2, 3) y (3, 1), y marca 4. El orden es 1, 2, 3, 4 y entran otra vez 6 pares. Frente a la pila cambia solo el orden: las dos dan padre(2) = 1, padre(3) = 1 y padre(4) = 3. Frente a la recursiva, que marca en el mismo orden 1, 2, 3, 4, cambia un padre: la recursiva da padre(3) = 2. El conjunto no cambia en ningún caso. Erickson agrega que con cola el árbol de padres da caminos más cortos desde el origen.

## Las palabras de *Algorithms* y de Wikipedia

1. *Algorithms* dice que w es alcanzable desde v si hay un *directed path* de v a w. En ese libro, *directed path* es una secuencia que sigue aristas sin repetir aristas, y *simple*, la que tampoco repite nodos. Es la segunda fila de la tabla de Lógica 12, la que en esta clase no tiene nombre propio.
2. No. Si hay un recorrido de u a z, por el teorema de Lógica 12 hay un camino, y un camino no repite nodos, así que tampoco repite aristas: es un *directed path* de *Algorithms*. Y un *directed path* es un recorrido. Las tres definiciones piden cosas distintas, pero cada una existe si y solo si existen las otras. La diferencia aparece si se cuenta el origen: hay que mirar qué hace cada texto con u y u.
3. Pide, si la respuesta es sí, encontrar un camino. En la búsqueda de la lectura 2 eso lo dan los padres.
4. Sin recordar los nodos visitados, la búsqueda del ejemplo da vueltas para siempre por un ciclo, A, B, D, F, E, A, B, …, y nunca llega a C ni a G. Es la respuesta correcta de la decisión: con un ciclo alcanzable, un procedimiento sin marcas no termina.

## Trazas y un programa en el dominio

1. La traza desde ana:

   | orden | se marca | padre | aristas saltadas al recorrer su lista |
   |---|---|---|---|
   | 1 | ana | ninguno | |
   | 2 | ventas | ana | |
   | 3 | pc-01 | ventas | |
   | 4 | bruno | pc-01 | bruno → ventas |
   | 5 | soporte | bruno | |
   | 6 | pc-02 | soporte | |
   | 7 | diego | pc-02 | |
   | 8 | admins-dominio | diego | |
   | 9 | dc-01 | admins-dominio | |
   | 10 | srv-archivos | soporte | |
   | 11 | carla | srv-archivos | carla → soporte, carla → pc-01 |
   | 12 | eli | pc-01 | |

   Se marcan 12 nodos y se miran las 14 aristas: 11 descubren un nodo y 3 se saltan. pc-viejo no se marca. Después de carla, la búsqueda vuelve a srv-archivos, a soporte, a bruno y a pc-01, que sigue con su segunda arista, pc-01 → eli.
2. El programa escribe doce renglones «marco …» en ese orden, con esos padres, y al final «alcanzables, contando el origen: 12» y «no alcanzables: pc-viejo».
3. Desde soporte, 11; no alcanzables: ana y pc-viejo. Desde diego, 3. Desde dc-01, 1. Desde pc-viejo, 1. Si predijiste 10, 2, 0 y 0, no contaste el origen. Desde dc-01 y desde pc-viejo el programa escribe un solo «marco», el del origen.
4. dc-01 ← admins-dominio ← diego ← pc-02 ← soporte ← bruno ← pc-01 ← ventas ← ana. Dado vuelta: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01. `camino.py` dice «largo: 8» y «camino». Es el camino de Lógica 12.
5. Desde dc-01 invertido: 11 nodos, en el orden dc-01, admins-dominio, diego, pc-02, soporte, bruno, pc-01, carla, srv-archivos, ventas, ana; no alcanzables: eli y pc-viejo. Desde ana invertido: 1, solo ana, porque a ana no le llega ninguna arista. En la salida invertida, el «padre» de un nodo es el **siguiente** en un camino hacia dc-01: padre(ana) = ventas, porque la arista es ana → ventas. Subiendo desde ana: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, el mismo camino del paso 4, que es el único de ana a dc-01.
6. Desde diego, `sin_marcas.py` termina porque desde diego no se llega a ningún ciclo, y en un grafo finito sin ciclos alcanzables todo recorrido se corta. Escribe lo mismo que `alcanzables.py` porque lo alcanzado es una cadena, diego, admins-dominio, dc-01, y cada nodo se visita una vez. En otro grafo sin ciclos, si dos caminos llegaran al mismo nodo, la búsqueda sin marcas terminaría igual pero visitaría ese nodo dos veces. Desde ana escribe ana, ventas, pc-01, bruno y después repite ventas, pc-01, bruno, ventas, pc-01, bruno… cientos de renglones, y termina con `RecursionError: maximum recursion depth exceeded`. Python limita cuántas llamadas pueden estar abiertas a la vez, y cada vuelta al ciclo abre tres más sin cerrar ninguna. El error no es una respuesta: es Python cortando una búsqueda que no iba a terminar.
7. Con cola, marcando al sacar: ana, ventas, pc-01, bruno, eli, soporte, pc-02, srv-archivos, diego, carla, admins-dominio, dc-01. Son los mismos 12 nodos, en otro orden. Entran en la cola 15 pares: el inicial y uno por cada una de las 14 aristas.

## Un dictamen sobre el informe de alcanzables

- (i) **El mínimo es falso y la conclusión no se sigue.** Contar 2 sin el origen es una convención posible, si se dice; con la de esta clase son 3. Pero eli llega a menos: desde eli se alcanza solo eli, porque de eli no sale ninguna arista. Y cuál es la cuenta menos peligrosa no se decide con este dato: sin un criterio de riesgo, la cantidad de alcanzables no ordena el peligro. Por ejemplo, diego llega a dc-01 en dos pasos, `diego,admins-dominio,miembro_de` y `admins-dominio,dc-01,admin_de`.
- (ii) **Conclusión verdadera, razón insuficiente.** pc-viejo no es alcanzable desde ana, pero un recorrido que se corta en eli no lo prueba: puede haber otros. Lo prueba la búsqueda completa desde ana, porque los 12 marcados no tienen salida y pc-viejo no está entre ellos, o, más corto, que ninguna arista termina en pc-viejo.
- (iii) **Conclusión falsa.** Que soporte y bruno se alcancen entre sí no hace simétrica a la relación: tendría que pasar con todos los pares. Desde soporte se llega a dc-01 y desde dc-01 no se llega a nada más; desde ana se llega a ventas y a ana no le llega nada.
- (iv) **Conclusión falsa.** Que el grafo sea finito no alcanza: sin marcas, una búsqueda desde ana entra en el ciclo bruno, ventas, pc-01, bruno y no termina, como `sin_marcas.py`. Marcar cuesta un dato por nodo, 13 en total.
- (v) **Conclusión falsa, búsqueda equivocada.** Buscar desde pc-01 contesta a dónde llega pc-01, y da 11 por coincidencia. Quiénes llegan a pc-01 se busca en el grafo invertido: `python3 alcanzables.py pc-01 --invertido` marca 7, pc-01, ventas, ana, bruno, carla, srv-archivos y soporte. diego, por ejemplo, está entre los 11 alcanzables desde pc-01 y no llega a pc-01.

**Lo que las búsquedas no demuestran sobre el dominio.** Valen para el grafo que armó el inventario. Si falta una relación, puede haber caminos que no aparecen; y cada arista es una posibilidad registrada, no un ataque comprobado.

**Si todo coincidía.** Con los dos renglones de soporte invertidos, la salida desde ana cambia de orden: después de soporte vienen srv-archivos y carla, y recién después pc-02, diego, admins-dominio y dc-01; eli sigue al final. Los padres de cada nodo son los mismos y el programa cuenta otra vez 12. Cambia la traza; el conjunto, no.
