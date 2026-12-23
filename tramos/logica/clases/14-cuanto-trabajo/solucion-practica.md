# Volvé a tu primera predicción

## Listas y matriz en el libro de Erickson

1. En un grafo dirigido, cada arista u → v se guarda una sola vez, en la lista de su origen u. En el dominio, las listas tienen estos largos: ana 1, bruno 2, carla 2, diego 1, eli 0, ventas 1, soporte 2, admins-dominio 1, pc-01 2, pc-02 1, srv-archivos 1, dc-01 0 y pc-viejo 0. Suman 14: es la suma de los grados de salida de Lógica 11, igual a la cantidad de renglones de `aristas.csv`.
2. Erickson dice que la matriz ocupa un espacio proporcional a V², «regardless of how many edges the graph actually has». La matriz del dominio, con los nodos numerados en el orden de `nodos.csv` y el origen en la fila:

   | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 1 ana | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 2 bruno | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 3 carla | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
   | 4 diego | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
   | 5 eli | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 6 ventas | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
   | 7 soporte | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
   | 8 admins-dominio | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
   | 9 pc-01 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 10 pc-02 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 11 srv-archivos | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 12 dc-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
   | 13 pc-viejo | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

   Tiene 14 unos y 155 ceros. Las filas de eli, dc-01 y pc-viejo son todas ceros, porque su grado de salida es 0. Las columnas de ana y de pc-viejo también, porque nadie les apunta.
3. Para listar las aristas que salen de v, la tabla da Θ(1 + deg(v)) con listas y Θ(V) con matriz; para el espacio, Θ(V + E) y Θ(V²). Θ (*theta*) es como O, pero acota también desde abajo: Mathematics for Computer Science la define en §13.7.3. El 1 cuenta el trabajo de abrir la lista aunque esté vacía: en la búsqueda desde ana, dc-01 cuesta una llamada y 0 aristas, no nada. En las cuentas de la clase, ese 1 es la llamada, y la suma de 1 + deg(v) sobre los 12 alcanzados da 12 + 14 = 26.
4. El bucle (†) se ejecuta exactamente una vez por nodo marcado: es la cuenta de llamadas. Con matriz, Erickson da O(V² + ET). V² es una cota para el peor caso, cuando se marcan los V nodos y cada uno lee su fila de V casillas. Desde ana se marcan 12, así que se leen 12 filas: 12 · 13 = 156 ≤ 13² = 169. No se contradicen: la cota vale para todo origen y la cuenta es la de uno. En un grafo no dirigido, Erickson cuenta cada arista dos veces, una en la lista de cada extremo; acá el grafo es dirigido y cada arista es una sola entrada, en la lista de su origen.
5. *WFSAll* marca cada nodo una vez y mete cada arista en la bolsa una vez, así que cuesta O(V + ET). *DFSAll* es la misma idea con la búsqueda en profundidad. Después de la figura 6.2, Erickson dice que en un grafo dirigido el wrapper (la función que envuelve a la búsqueda) puede encontrar entre 1 y V «components», según la estructura del grafo y el orden en que recorre los nodos. En el dominio, en el orden de `nodos.csv`, empieza en ana, que marca 12, y en pc-viejo. De abajo hacia arriba empieza en pc-viejo, en dc-01, en srv-archivos, que marca 10, y en ana: cuatro búsquedas en lugar de dos, con el mismo costo total.

## La notación O en Mathematics for Computer Science y en Wikipedia

1. c es un factor constante que se permite ignorar; x₀ marca desde dónde tiene que valer la desigualdad, para permitir excepciones en valores chicos. En la proposición 13.7.10 eligen c = 100 y x₀ = 1. Para la cadena: 2n − 1 ≤ 2n para todo n ≥ 1, así que 2n − 1 = O(n) con c = 2 y n₀ = 1. Para el grafo todos con todos: n + n(n − 1) = n², y n² ≤ 1 · n², así que es O(n²) con c = 1 y n₀ = 1.
2. Si alguien propone c y n₀, tomá n igual al mayor entre n₀ y el primer entero mayor que c. Entonces n ≥ n₀ y n > c, y multiplicando por n, n² > c · n. Ninguna constante sirve.
3. La falsa demostración trata cada i como una constante y suma n veces O(1). Pero i no es constante: va de 1 a n y depende de n. Además, O(1) no es un número que se pueda sumar. El video deja planteado el mismo riesgo: un bucle de n vueltas por «algún otro número» solo da n por una constante si lo de adentro está acotado por una constante fija. En las búsquedas separadas de la cadena, la búsqueda desde el nodo k hace n − k + 1 llamadas, que depende de n, y la suma da n(n + 1)/2, que no es O(n): para cualquier c, en cuanto n > 2c − 1 pasa de c · n. En el barrido total tampoco se multiplica: se suman las cuentas de cada búsqueda, y como las marcas se conservan, dan n llamadas y m aristas.
4. Con x = 3, x + 10 = 13 y x² = 9: no vale. Con x = 4, 14 ≤ 16: vale. El umbral 3,7016 está entre los dos. Además, x + 10 ≤ 11x para todo x ≥ 1, así que x + 10 = O(x) con c = 11 y x₀ = 1; también sirven c = 2 y x₀ = 10. Que x + 10 sea O(x²) es cierto pero dice menos: O da una cota superior, y una cota más grande sigue siendo cota.

## Contar en el dominio y en dos grafos de prueba

1. Desde ana: con listas, 12 llamadas y 14 aristas miradas; con matriz, 12 llamadas y 156 casillas. Coinciden con las tablas de las lecturas.
2. Desde soporte, 11 y 13 con listas, 11 y 143 con matriz. Desde diego, 3 y 2, 3 y 39. Desde dc-01, 1 y 0, 1 y 13. Desde pc-viejo, 1 y 0, 1 y 13. Las llamadas son las mismas con las dos estructuras; cambia lo que mira cada llamada. Si predijiste 0 llamadas desde dc-01, olvidaste la del origen.
3. `python3 costo.py --todo` escribe «el bucle revisa 13 nodos y empieza en ana, pc-viejo», 13 llamadas y 14 aristas con listas, 13 llamadas y 169 casillas con matriz. Con `nodos.csv` invertido empieza en pc-viejo, dc-01, srv-archivos y ana; las cuatro cuentas no cambian. Cambia dónde empieza cada búsqueda; el total, no, porque cada nodo se marca una vez y cada lista o fila se lee una vez, en cualquier orden.
4. Con el renglón repetido, desde ana: con listas, 12 llamadas y 15 aristas; con matriz, 12 y 156. La lista de soporte guarda pc-02 dos veces y la búsqueda mira las dos; la casilla de la fila de soporte y la columna de pc-02 ya tenía un 1, y poner otro 1 no agrega casillas.
5. Las 13 búsquedas separadas suman 90 llamadas, 98 aristas y 1170 casillas: 12 + 11 + 11 + 3 + 1 + 11 + 11 + 2 + 11 + 4 + 11 + 1 + 1 = 90, en el orden de `nodos.csv`, y 13 · 90 = 1170. El barrido total cuesta 13, 14 y 169. El barrido pasa por cada nodo una vez y sirve, por ejemplo, para contar en cuántos nodos empieza una búsqueda; las separadas dicen a dónde llega cada uno.
6. La tabla:

   | n | cadena desde 1, listas | cadena desde 1, matriz | cadena desde n, listas | cadena desde n, matriz | todos con todos desde 1, listas | todos con todos desde 1, matriz |
   |---|---|---|---|---|---|---|
   | 10 | 10 y 9 | 10 y 100 | 1 y 0 | 1 y 10 | 10 y 90 | 10 y 100 |
   | 100 | 100 y 99 | 100 y 10 000 | 1 y 0 | 1 y 100 | 100 y 9900 | 100 y 10 000 |
   | 1000 | 1000 y 999 | 1000 y 1 000 000 | 1 y 0 | 1 y 1000 | 1000 y 999 000 | 1000 y 1 000 000 |

   Cada celda da llamadas y después aristas o casillas. En la cadena desde el nodo 1, la matriz mira n² casillas y las listas n − 1 aristas: con n ≥ 2, el cociente es n²/(n − 1) (con n = 1 no hay aristas), unas 101 veces con n = 100 (10 000/99 ≈ 101,01) y unas 1001 con n = 1000 (1 000 000/999 ≈ 1001,001), es decir, aproximadamente n veces tantas casillas como aristas. Desde el nodo n no hay cociente: las listas no miran ninguna arista y la matriz lee n casillas. En el grafo todos con todos desde el nodo 1, casi lo mismo: n² casillas contra n(n − 1) aristas, porque cada fila de la matriz tiene n − 1 unos.
7. Con n = 5, 10, 15 y 20: en la cadena, con listas, 4, 9, 14 y 19 aristas, una recta; en el grafo todos con todos, con listas, 20, 90, 210 y 380; con matriz, en los dos grafos, 25, 100, 225 y 400. n − 1 = O(n) con c = 1 y n₀ = 1; n(n − 1) = O(n²) y n² = O(n²), con c = 1 y n₀ = 1.

## Un dictamen sobre el informe de costos

- (i) **La razón no sostiene la conclusión.** Un caso que termina rápido no dice cómo crece la cuenta: desde dc-01 se alcanza solo dc-01. Desde ana, la misma búsqueda mira las 14 aristas. Lo que se puede afirmar, con el análisis de Erickson y no con una corrida, es que con listas la búsqueda hace a lo sumo n llamadas y mira a lo sumo m aristas, O(n + m). Con matriz no es lineal en n + m: el barrido total lee n · n casillas.
- (ii) **Conclusión falsa.** El barrido total conserva las marcas, así que no dice a dónde llega cada nodo: en el orden dado de `nodos.csv`, bruno nunca es el origen de una búsqueda, y los 12 marcados desde ana incluyen a ana, que bruno no alcanza. Con bruno primero en `nodos.csv` sí sería origen, pero otro nodo quedaría sin la suya. Con el método de lanzar una búsqueda desde cada origen, son 13 búsquedas separadas: 90 llamadas y 98 aristas. Es una estrategia suficiente, no la única posible.
- (iii) **Conclusión falsa.** La proporción depende del grafo. En la cadena de 100 nodos, la matriz mira 10 000 casillas y las listas 99 aristas; en el grafo todos con todos de 100 nodos, 10 000 y 9900. Además, contar no es medir: una casilla y una entrada de lista pueden costar tiempos distintos.
- (iv) **Conclusión falsa.** 182 es una cota superior, pero el barrido mira 14 aristas: cada lista se recorre una sola vez porque las marcas se conservan entre una búsqueda y la siguiente. Con listas, el barrido es O(n + m), y en el dominio cuesta 13 llamadas y 14 aristas: «cuadrático» no se sigue de multiplicar. Multiplicar vueltas por la peor búsqueda es el error que el video deja planteado.
- (v) **La razón no sostiene la conclusión.** Un tiempo medido vale para esa computadora, e incluye arrancar Python y leer los archivos, que no son la búsqueda. Multiplicar por mil supone que el trabajo crece en proporción a n y que el dominio real tiene la misma forma; pero la cuenta con listas depende también de las aristas, y con matriz, en el peor caso, crecería como n², porque desde un origen lee n casillas por nodo alcanzado. Para estimar hace falta una cuenta en función de n y m, no una medición.

**Lo que las cuentas no demuestran.** Cuentan pasos sobre el grafo del inventario, no segundos en una computadora. Si el inventario cambia, por ejemplo con más aristas por nodo, la cuenta cambia aunque la cantidad de nodos sea la misma.

**Si todo coincidía.** Con la arista del nodo 100 al 1, desde el nodo 100 se alcanzan los 100 nodos: con listas, 100 llamadas y 100 aristas miradas; con matriz, 100 y 10 000. Una sola arista cambió la cuenta desde ese origen de 1 y 0 a 100 y 100.
