# Volvé a tu primera predicción

## Recorridos y caminos en Mathematics for Computer Science

1. Formalmente, el libro escribe un recorrido como una secuencia que alterna nodos y aristas, que empieza y termina con un nodo, y en la que cada arista va del nodo anterior al siguiente. Dice que alcanza con la secuencia de nodos, o con la de aristas, porque cualquiera de las dos determina el recorrido; reconoce que la definición formal es redundante, y la elige porque así es fácil contar cuántas veces aparece cada nodo y cada arista.
2. Con las aristas (a, b), (a, d), (b, c), (b, d), (c, b) y (d, c):
   - a, d, c: camino de largo 2.
   - a, b, c, b, c: recorrido de largo 4 que no es camino; repite b y c.
   - b, c, b, d, c, b: recorrido cerrado de largo 5 que no es ciclo; además del primero, repite b en el medio y c.
   - c, b, d, c: ciclo de largo 3.
   - a, d, c, a: ninguna de esas; (c, a) no es una arista, porque a no recibe ninguna.

   En la lista del libro hay un ejemplo de cada clase: un camino de largo 2, un recorrido de largo 4, un recorrido cerrado de largo 5, ciclos de largo 3 y de largo 2, y una secuencia que no es recorrido porque sigue una arista al revés.
3. El libro elige el recorrido más corto en la primera oración de la demostración y usa el principio del buen orden: todo conjunto no vacío de números naturales tiene un mínimo. A los tres tramos los llama e, f y g, con f, la vuelta, de largo positivo, y los escribe juntados en el nodo repetido. Al sacar f queda e juntado con g, más corto, y eso contradice que el recorrido elegido fuera el mínimo.
4. La distancia de a a c es 2, por a, b, c o por a, d, c; no hay arista (a, c). De c a a no hay ningún camino, porque ninguna arista llega a a: la distancia no está definida, y algunos textos dicen que es infinita. En un grafo dirigido, la distancia de u a z y la de z a u pueden ser distintas, y una puede existir sin la otra.
5. **Problema 9.7 (a).** Un ejemplo propio: los nodos u, b y z, con las aristas (u, b), (b, u), (b, z) y (z, b). El recorrido cerrado u, b, z, b, u pasa por u y por z. Los únicos ciclos son u, b, u y b, z, b: un ciclo que pasara por u y por z tendría que pasar dos veces por b, que es el único nodo que los une, y un ciclo no repite nodos salvo el primero. El libro no publica soluciones: no hubo con qué cotejar, y el ejemplo se comprobó listando todos los ciclos del grafo de tres nodos.

## Las palabras en dos idiomas

1. La tabla:

   | idea | esta clase | Wikipedia en castellano | Wikipedia en inglés |
   |---|---|---|---|
   | sigue aristas | recorrido | camino | *walk* |
   | además, no repite aristas | (sin nombre propio) | recorrido | *trail* |
   | además, no repite nodos | camino | camino simple | *path* |

   La Wikipedia en inglés aclara que algunos autores llaman *path* a cualquier recorrido y *simple path* al que no repite nodos. La Wikipedia en castellano admite además que un camino simple empiece y termine en el mismo nodo, así que para ella un ciclo es un camino simple; con las definiciones de esta clase, un ciclo no es un camino.
2. Con la Wikipedia en castellano: bruno, ventas, pc-01, bruno, soporte es un camino y un recorrido, porque no repite aristas, pero no un camino simple, porque bruno aparece en el medio. bruno, ventas, pc-01, bruno, ventas, pc-01, eli es solo un camino: repite las aristas de bruno a ventas y de ventas a pc-01. ana, ventas, pc-01, eli es un camino simple. Con las palabras de esta clase, las dos primeras son recorridos que no son caminos y la tercera es un camino.
3. No tiene razón. En la Wikipedia en castellano, «camino» es lo que acá se llama recorrido, y un recorrido que repite nodos también va de u a z: u y z están conectados. Con las palabras de esta clase: «u y z están conectados si hay un recorrido de u a z; y si hay un recorrido, también hay un camino, sacando las vueltas».

## Caminos en el grafo del dominio

1. Las salidas del programa:
   - Caso A: los cinco pasos son aristas, «largo: 5» y «recorrido que no es camino; se repite: carla». El informe decía largo 6.
   - Caso B: los cuatro pasos dicen «NO es arista» y al final «no es un recorrido».
   - pc-viejo: «largo: 0» y «camino». Un nodo solo es un camino de largo 0.
   - bruno, ventas, pc-01, bruno: «largo: 3» y «recorrido que no es camino; se repite: bruno». Es un ciclo, pero el programa no sabe de ciclos: solo mira si hay repetidos.
2. ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, con los renglones `ana,ventas,miembro_de`, `ventas,pc-01,admin_de`, `pc-01,bruno,sesion_de`, `bruno,soporte,miembro_de`, `soporte,pc-02,admin_de`, `pc-02,diego,sesion_de`, `diego,admins-dominio,miembro_de` y `admins-dominio,dc-01,admin_de`. El programa dice «largo: 8» y «camino». Es el único camino de ana a dc-01: a dc-01 solo se llega desde admins-dominio, a admins-dominio desde diego, a diego desde pc-02, a pc-02 desde soporte, y desde ana a soporte hay que pasar por bruno, como en el chequeo 1.
3. Hay tres ciclos: bruno, ventas, pc-01, bruno (largo 3); soporte, srv-archivos, carla, soporte (largo 3); y bruno, soporte, srv-archivos, carla, pc-01, bruno (largo 5). Para que un nodo esté en un ciclo tiene que tener una arista que llega y una que sale. Eso deja afuera a ana, eli, dc-01 y pc-viejo. pc-02, diego y admins-dominio tampoco pueden estar: desde pc-02 se va a diego, de ahí a admins-dominio y de ahí a dc-01, sin volver. Quedan seis nodos y ocho aristas entre ellos. Todo ciclo que no pasa por bruno no puede usar pc-01 ni ventas, porque de pc-01 solo se sigue a bruno o a eli; sin ellos queda solo soporte, srv-archivos, carla. Los que pasan por bruno salen por ventas, que da el primero, o por soporte, que llega a carla y de ahí vuelve a bruno por pc-01, el tercero; de carla a soporte se cierra una vuelta sin bruno, que ya está contada.
4. bruno, ventas, pc-01, eli (largo 3) y bruno, soporte, srv-archivos, carla, pc-01, eli (largo 5). La distancia de bruno a eli es 3: no hay camino de largo 1 ni 2, porque de bruno se llega en un paso a ventas y soporte, y en dos a pc-01, pc-02 y srv-archivos. De eli a bruno no hay ningún camino: de eli no sale ninguna arista.
5. Por ejemplo, ana, ventas, pc-01, bruno, ventas, pc-01, bruno, ventas, pc-01, eli, de largo 9, con «se repite: bruno, pc-01, ventas». Sacando la primera vuelta ventas, pc-01, bruno, ventas queda ana, ventas, pc-01, bruno, ventas, pc-01, eli, de largo 6; sacando la siguiente queda ana, ventas, pc-01, eli, de largo 3, y el programa dice «camino». Es el más corto, y además el único camino de ana a eli: de ana solo sale la arista a ventas, de ventas solo la que va a pc-01, y de ahí sale la que va a eli; cualquier otro recorrido de ana a eli vuelve a pasar por pc-01.
6. No puede haber un camino de largo 13: un camino de largo 13 tendría 14 nodos distintos, y el grafo tiene 13. Ningún camino de este grafo pasa de largo 12. Un recorrido de largo 13 sí: puede repetir nodos, y con los ciclos se suma largo sin límite. Por ejemplo, ana, ventas, pc-01, y después tres vueltas bruno, ventas, pc-01, y por último bruno, soporte: 2 + 9 + 2 = 13.
7. `python3 camino.py pc-07` dice «pc-07: NO está en nodos.csv» y «no es un recorrido»: aunque la secuencia no tenga ningún paso, el programa no acepta un nodo que el inventario no registra. `python3 camino.py dc-01 dc-01` dice «NO es arista» y «no es un recorrido»: no hay un bucle en dc-01. `python3 camino.py ana ventas pc-01 bruno` dice «largo: 3» y «camino». El programa hace el control 1, que cada nodo esté en `nodos.csv` y cada paso en `aristas.csv`, el 3, los repetidos, y el 4, el largo. No hace el 2: no sabe de qué nodo a qué nodo dice el informe que va el camino, y aceptaría esa secuencia como camino de ana a dc-01. Tampoco hace el 5, qué dice cada arista. Una forma de agregar los extremos: pasar el origen y el destino del informe antes de la secuencia y compararlos con el primer nodo y el último.

## Un dictamen sobre el informe de caminos

- **(i) Hay camino, pero el largo está mal.** Los ocho pasos están en `aristas.csv`, sin repetidos: el programa dice «camino» y «largo: 8». El informe contó los nueve nodos.
- **(ii) El camino es válido y la conclusión no se sigue.** bruno,ventas; ventas,pc-01; pc-01,eli son aristas. Pero la última es una sesión, que dice que las credenciales de eli pueden estar en pc-01, no que estén; y el inventario es del momento en que se tomó. El camino dice que el ataque es posible según el inventario, no que funcione.
- **(iii) El ciclo existe y la conclusión no se sigue.** Los cinco pasos están en `aristas.csv`. Pero un camino no repite nodos: en este grafo tiene a lo sumo 12 aristas, y hay una cantidad finita de caminos. Lo que no tiene fin son los recorridos, que pueden dar vueltas; una búsqueda que no vuelve a un nodo por el que ya pasó solo arma caminos y termina. Cómo armar esa búsqueda es la clase siguiente.
- **(iv) La conclusión es verdadera y la razón no la sostiene.** De dc-01 no sale ninguna arista, así que no hay ningún recorrido de largo positivo que empiece en dc-01: no llega a ana, ni a ningún otro nodo. Pero que una secuencia falle no demuestra que no haya otra. La secuencia probada es el camino de ana a dc-01 escrito al revés: todos sus pasos fallan, y leída en el otro sentido dice lo contrario de lo que el informe quería probar.

**Lo que los controles no demuestran.** Que una secuencia sea un camino en el grafo no demuestra que el ataque funcione, porque cada arista es una posibilidad registrada; que el programa acepte una secuencia no demuestra que sus nodos existan; y que una secuencia falle no demuestra que no haya ningún camino entre esos nodos.

**Si todo coincidía.** No hay recorrido de pc-02 a carla: desde pc-02 solo sale la arista a diego, desde diego solo la que va a admins-dominio, desde admins-dominio solo la que va a dc-01, y de dc-01 no sale ninguna. Se revisaron todas las aristas que salen de cada nodo alcanzado, y ninguna lleva a carla.

> **Fuentes.** Las respuestas del primer bloque remiten a Mathematics for Computer Science, §9.2, que solo se enlaza; sus soluciones no se copian, y la clasificación de la lista del libro se describe sin reproducirla. Las del segundo, a colaboradores de Wikipedia, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) y [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que una sesión no garantiza las credenciales sale de SpecterOps, [HasSession](https://bloodhound.specterops.io/resources/edges/has-session), documentación con licencia Apache 2.0 que se enlaza. El resto son casos propios y ficticios; las salidas son las de camino.py sobre los archivos de Lógica 11, y los ciclos, caminos y distancias se comprobaron además con un programa que recorre todos los caminos del grafo.
