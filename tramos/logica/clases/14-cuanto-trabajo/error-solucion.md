# Qué conservar de las notas

1. **Conservar.** buscar se llama solo para un nodo sin marcar y lo marca enseguida: una llamada por alcanzable. Desde ana, 12.
2. **Conservar.** Cada llamada recorre la lista entera de su nodo: desde ana se miran 14 aristas, y 3 de ellas, bruno → ventas, carla → soporte y carla → pc-01, llevan a un nodo marcado y se saltan después de mirarlas.
3. **Conservar.** Cada una de las 12 llamadas lee su fila completa, porque la matriz no dice dónde están los 1.
4. **Corregir.** La búsqueda no sabe de antemano qué columnas importan: lee la fila entera de cada nodo que marca. Desde diego son 3 filas de 13 casillas: 39. Lo correcto: con matriz, la búsqueda mira n casillas por nodo alcanzable, aunque la fila sea toda ceros, como la de dc-01.
5. **Conservar.** Con las marcas conservadas, cada nodo se marca una vez y cada lista se recorre una vez. Con `nodos.csv` invertido, `costo.py --todo` empieza en cuatro nodos en lugar de dos y da otra vez 13 llamadas y 14 aristas.
6. **Corregir.** Las búsquedas separadas empiezan de cero cada vez y vuelven a mirar las mismas listas: suman 90 llamadas y 98 aristas. Lo correcto: las 13 búsquedas separadas miran 98 aristas, y contestan otra pregunta que el barrido, a dónde llega cada nodo.
7. **Corregir.** O(n + m) es una cota superior, no la cuenta de cada caso. Desde dc-01 la búsqueda hace 1 llamada y mira 0 aristas; desde ana, 12 y 14. Lo correcto: con listas, la búsqueda desde u hace a lo sumo n llamadas y mira a lo sumo m aristas; la cuenta exacta depende de lo que se alcanza desde u.
8. **Conservar.** n llamadas, una por nodo, y n − 1 aristas, una por nodo salvo el último. 2n − 1 ≤ 2n para todo n ≥ 1.

Fijate en lo que separa la 3 de la 4: las dos cuentan filas de la matriz, pero la 4 supone que la búsqueda sabe qué columnas leer. La 5 y la 6 cuentan las mismas listas: la 5 con las marcas conservadas, la 6 empezando de cero. La 1 y la 2 están bien las dos. La 7 es un error sin pareja: toma la cota O(n + m) como si fuera la cuenta de cada origen; la 8, en cambio, da primero la cuenta exacta y después su cota.

> **Fuente.** Aplicación propia del análisis de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, §5.5 y §5.6, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), a las notas ficticias.
