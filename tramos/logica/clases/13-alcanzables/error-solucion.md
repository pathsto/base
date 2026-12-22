# Qué conservar de las notas

1. **Conservar.** Si hay un recorrido de u a z y u ≠ z, el más corto es un camino; si z es u, está el camino de largo 0. Y todo camino es un recorrido.
2. **Conservar.** `diego,admins-dominio,miembro_de` y `admins-dominio,dc-01,admin_de` son las únicas aristas que salen de esos nodos, y de dc-01 no sale ninguna. El conjunto tiene a diego y no tiene salida.
3. **Corregir.** Que dos nodos se alcancen entre sí no hace simétrica a la relación: tendría que pasar con todos los pares. Desde soporte se llega a dc-01, por soporte, pc-02, diego, admins-dominio, dc-01, y desde dc-01 no se llega a soporte: de dc-01 no sale ninguna arista. Lo correcto: alcanzar no es simétrica en el dominio; soporte y bruno se alcanzan entre sí porque están en un mismo ciclo.
4. **Conservar.** Un recorrido de u a b y uno de b a z se juntan en uno de u a z, como en Lógica 12.
5. **Conservar.** Cada llamada a buscar marca un nodo que no estaba marcado, y nunca se desmarca ninguno: con 13 nodos hay a lo sumo 13 llamadas. Cada llamada recorre una lista finita de aristas.
6. **Corregir.** La búsqueda sin marcas no arma caminos: sigue recorridos, y un recorrido puede repetir nodos. Desde ana entra en bruno, ventas, pc-01, bruno y no termina; `sin_marcas.py` lo muestra con un `RecursionError`. El tope de 12 vale para los caminos, no para los recorridos. Lo correcto: sin marcas, la búsqueda termina solo si desde el origen no se llega a ningún ciclo, como desde diego.
7. **Conservar.** `pc-02,diego,sesion_de`, `diego,admins-dominio,miembro_de` y `admins-dominio,dc-01,admin_de`, y de dc-01 no sale nada.
8. **Corregir.** Una secuencia que se corta no prueba que no haya otra: desde ana hay recorridos que no pasan por eli. Lo que justifica que pc-viejo no se marca es que los 12 marcados no tienen salida, o, más corto, que ninguna arista termina en pc-viejo. Lo correcto: un no se justifica con un conjunto que contiene a ana y del que no sale ninguna arista, y pc-viejo no está en él.

Fijate en lo que separa la 3 de la 4: las dos hablan de propiedades de la relación, y la 4 se demuestra para cualquier terna, mientras que la 3 generaliza a partir de un solo par. La 5 y la 6 hablan de terminación: la 5 cuenta llamadas, que marcan nodos distintos; la 6 cuenta aristas de caminos, que la búsqueda sin marcas no respeta. La 2 y la 7 cuentan alcanzables de la misma forma y están bien. La 8 tiene la conclusión correcta y la razón equivocada, como las secuencias que fallan en Lógica 12.

> **Fuente.** Aplicación propia de la búsqueda de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), capítulo 6, introducción, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), a las notas ficticias.
