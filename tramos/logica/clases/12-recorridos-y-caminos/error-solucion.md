# Qué conservar de las notas

1. **Conservar.** bruno, ventas, pc-01, bruno, ventas es un recorrido que repite nodos y la arista de bruno a ventas; ana, ventas, pc-01 no repite nada y es un camino.
2. **Corregir.** El largo cuenta aristas: ana, ventas, pc-01 sigue `ana,ventas` y `ventas,pc-01`, así que tiene largo 2. Lo correcto: el largo es la cantidad de aristas, uno menos que la cantidad de nodos de la secuencia, contando cada pasada.
3. **Conservar.** Un nodo solo no sigue ninguna arista y no repite nada: es un camino de largo 0. El programa camino.py dice lo mismo de pc-viejo.
4. **Corregir.** Un ciclo termina en el nodo en el que empieza, así que repite ese nodo: bruno, ventas, pc-01, bruno pasa dos veces por bruno y no es un camino. Lo correcto: un ciclo no repite nodos salvo el primero, que vuelve al final; por eso es un recorrido cerrado y no un camino.
5. **Conservar.** Los tres pasos están en `aristas.csv`, empieza y termina en bruno, tiene largo positivo y no repite otros nodos.
6. **Conservar.** Es el teorema de la clase: el recorrido más corto de u a z es un camino, y no es más largo que ningún otro recorrido de u a z, tampoco que el dado.
7. **Corregir.** La secuencia al revés pide, en cada paso, la arista recíproca: es un recorrido solo si cada una de esas aristas también está en el grafo, y nada lo garantiza. En el dominio, bruno, ventas, pc-01 es un camino y pc-01, ventas, bruno no es un recorrido, porque falta `pc-01,ventas`. Y ana, ventas es un camino de ana a ventas, y de ventas a ana no hay ninguno: a ana no llega ninguna arista. Lo correcto: un camino de u a z no garantiza un camino de z a u; la misma secuencia al revés lo es solo si están todas las aristas recíprocas.
8. **Conservar.** `pc-02,diego,sesion_de` y `diego,admins-dominio,miembro_de` están en el archivo, en ese orden; tres nodos distintos y dos aristas.

Fijate en lo que separa la 4 de la 5: las dos hablan de ciclos, pero la 4 olvida que el ciclo vuelve a su primer nodo. La 3 y la 8 hablan, como la 2, de cuánto mide una secuencia: cuentan aristas y están bien, y la 2 cuenta nodos. La 7 parece la simetría de un grafo no dirigido, donde cada arista se puede recorrer en los dos sentidos; en un grafo dirigido, el sentido es parte del dato.

> **Fuente.** Aplicación propia de las definiciones de Mathematics for Computer Science, §9.2, que solo se enlaza, a las notas ficticias.
