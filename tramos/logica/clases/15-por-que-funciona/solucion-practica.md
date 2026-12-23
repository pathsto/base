# Resolución de referencia

Compará con lo que escribiste. Si una demostración tuya dice lo mismo con otras palabras o en otro orden, está bien; lo que tiene que estar es cada razón. Las cuentas del dominio se comprobaron con `verificar.py` y, por separado, con un programa propio que calcula los alcanzables por un camino distinto, agregando destinos hasta que no aparece ninguno nuevo.

## Las demostraciones de Erickson

1. El lema junta dos afirmaciones: que se marca todo alcanzable y que se marca solo lo alcanzable, que en la clase sale de los padres. Además dice que las aristas de los padres forman un árbol. La terminación no está en el lema. Erickson la trata antes y después: justo después del algoritmo genérico dice que marca cada vértice a lo sumo una vez, y en «Analysis» cuenta cuántas veces se ejecuta cada línea.
2. La inducción de Erickson es sobre la distancia: supone la afirmación para los vértices a distancia menor y la prueba para v. Necesita el camino más corto para que el anterior a v, u, esté a distancia menor que v y la hipótesis se le aplique. En la demostración del tercer bloque, ese papel lo cumple el principio del buen orden: no hace falta que el anterior esté más cerca del origen, sino que esté en una posición anterior del recorrido, y por ser w el primero sin marcar, el anterior está marcado. Por eso sirve cualquier recorrido.
3. «Must later take (u, v) out of the bag» usa la terminación: si el bucle no terminara, el par podría quedarse en la bolsa para siempre. Es el mismo uso que el paso 4 del tercer bloque, donde la llamada de v tiene que haber recorrido su lista entera.
4. «The parent of v must be marked before v is marked» es el paso (ii) del segundo bloque. Erickson prueba que la subida llega a s y después cuenta: hay un vértice marcado más que aristas de padres, y un grafo conexo con esa cuenta es un árbol. La clase lo hace en el paso (iv): las posiciones de marcado bajan en cada paso de la subida, así que v no puede estar en el camino de su padre.
5. La tabla desde ana, con la pila escrita de abajo hacia arriba:

   | vuelta | sale | qué pasa | entran | pila después |
   |---|---|---|---|---|
   | 1 | (ninguno, ana) | marca ana | (ana, ventas) | (ana, ventas) |
   | 2 | (ana, ventas) | marca ventas, padre ana | (ventas, pc-01) | (ventas, pc-01) |
   | 3 | (ventas, pc-01) | marca pc-01, padre ventas | (pc-01, bruno), (pc-01, eli) | (pc-01, bruno), (pc-01, eli) |
   | 4 | (pc-01, eli) | marca eli, padre pc-01 | — | (pc-01, bruno) |
   | 5 | (pc-01, bruno) | marca bruno, padre pc-01 | (bruno, ventas), (bruno, soporte) | (bruno, ventas), (bruno, soporte) |
   | 6 | (bruno, soporte) | marca soporte, padre bruno | (soporte, pc-02), (soporte, srv-archivos) | (bruno, ventas), (soporte, pc-02), (soporte, srv-archivos) |
   | 7 | (soporte, srv-archivos) | marca srv-archivos, padre soporte | (srv-archivos, carla) | (bruno, ventas), (soporte, pc-02), (srv-archivos, carla) |
   | 8 | (srv-archivos, carla) | marca carla, padre srv-archivos | (carla, soporte), (carla, pc-01) | (bruno, ventas), (soporte, pc-02), (carla, soporte), (carla, pc-01) |
   | 9 | (carla, pc-01) | se descarta | — | (bruno, ventas), (soporte, pc-02), (carla, soporte) |
   | 10 | (carla, soporte) | se descarta | — | (bruno, ventas), (soporte, pc-02) |
   | 11 | (soporte, pc-02) | marca pc-02, padre soporte | (pc-02, diego) | (bruno, ventas), (pc-02, diego) |
   | 12 | (pc-02, diego) | marca diego, padre pc-02 | (diego, admins-dominio) | (bruno, ventas), (diego, admins-dominio) |
   | 13 | (diego, admins-dominio) | marca admins-dominio, padre diego | (admins-dominio, dc-01) | (bruno, ventas), (admins-dominio, dc-01) |
   | 14 | (admins-dominio, dc-01) | marca dc-01, padre admins-dominio | — | (bruno, ventas) |
   | 15 | (bruno, ventas) | se descarta | — | vacía |

   Entran 15 pares: el del origen y uno por cada una de las 14 aristas, porque cada nodo marcado mete su lista una vez. Entran dos veces ventas, pc-01 y soporte. El padre queda fijado con el primer par que sale: ventas con (ana, ventas), pc-01 con (ventas, pc-01) y soporte con (bruno, soporte); los pares repetidos salen después y se descartan. El orden de marcado es ana, ventas, pc-01, eli, bruno, soporte, srv-archivos, carla, pc-02, diego, admins-dominio, dc-01, distinto del de la recursiva, pero los 11 padres coinciden. Con otro grafo podrían no coincidir; lo que garantizan las demostraciones es que en las dos versiones los padres dan caminos y se marcan los mismos nodos.
6. Con la versión de Epprich y Goodstein, un nodo se marca antes de entrar y solo entra si no estaba marcado: cada nodo entra a lo sumo una vez. Hay a lo sumo n extracciones y cada una recorre una lista finita. Los padres siguen valiendo: el padre de w es el nodo v que se estaba procesando, que se marcó antes que w, y v → w es una arista de su lista. En el tercer bloque cambia el paso 4: que v esté marcado ya no quiere decir que miró su lista. Hay que agregar que todo nodo marcado entró a la bolsa, que la búsqueda termina con la bolsa vacía y que, entonces, v salió de la bolsa y en ese momento recorrió su lista entera.

## La alcanzabilidad en *Algorithms* y el buen orden

1. *Single-source reachability* pide decir si hay un camino dirigido de s a v y, si lo hay, encontrar uno. El sí con camino lo respaldan los padres, segundo bloque. El no lo respalda el tercer bloque: un nodo sin marcar no es alcanzable. Con solo el segundo bloque podrías dar caminos para los marcados, pero no podrías afirmar que un nodo sin marcar no es alcanzable.
2. Usa *BreadthFirstDirectedPaths*, la búsqueda en anchura. Es el caso B: la búsqueda en profundidad da un camino, no necesariamente el más corto.
3. En §4.1 DFS marca los vértices conectados al origen en tiempo proporcional a la suma de sus grados y recupera un camino en tiempo proporcional a su largo para caminos no triviales. En el grafo dirigido, el primer bloque prueba terminación y los otros dos identifican los marcados con los alcanzables y justifican los caminos. Lógica 14 cuenta llamadas más aristas examinadas. El trabajo de búsqueda es proporcional a 1 más la suma de grados de salida de los alcanzables, porque cada llamada salvo la inicial nace de una arista examinada. Incluso un origen aislado requiere una llamada. Recuperar el camino lleva un paso por enlace de padre más el origen.
4. La que asegura que no se libera un objeto en uso es la del tercer bloque: todo objeto alcanzable desde las raíces queda marcado, así que uno sin marcar no es alcanzable y nadie lo puede usar. Una búsqueda que deja de buscar antes de recorrer todas las listas puede dejar sin marcar objetos alcanzables, y el recolector los liberaría mientras se usan.
5. El conjunto es el de las posiciones del recorrido cuyo nodo está sin marcar. No es vacío porque la última posición tiene a z, que se supuso sin marcar. Su mínimo es la posición de w, el primer nodo sin marcar.

## Comprobar los certificados en el dominio

1. `subir` arma el camino; `pasos` revisa que cada par seguido sea un renglón; `len(set(lista)) == len(lista)` revisa que no se repitan nodos; `afuera` junta las aristas que salen de los marcados. La condición `len(lista) <= len(nodos)` no hace falta para la búsqueda de la clase, porque la demostración dice que la subida llega al origen. Sirve para las copias con errores: si un error armara padres en ronda, la subida no terminaría, y con la condición se corta y el camino se rechaza por repetir un nodo.
2. Desde ana: 12 marcados, 11 de 11 y 0 aristas que salen. Desde diego: 3 marcados, 2 de 2 y 0. Desde pc-viejo: 1 marcado, 0 de 0 y 0. En total revisa 77 caminos, uno por cada marcado distinto de su origen: los 13 orígenes marcan 90 nodos, la suma de Lógica 14, menos los 13 orígenes. Rechaza 0. Los 13 renglones dicen que en este grafo los dos certificados se cumplen desde cada origen; no dicen nada de otro grafo. Las demostraciones dicen que se cumplen en cualquiera.
3. `camino.py soporte srv-archivos carla pc-01 eli` da largo 4 y «camino»; `camino.py carla pc-01 bruno ventas`, largo 3 y «camino»; `camino.py bruno soporte pc-02 diego admins-dominio dc-01`, largo 5 y «camino».
4. `padre_mal.py` desde ana: 12 marcados, caminos válidos: 1 de 11, aristas que salen: 0. Falla el control de caminos y no el de aristas que salen: el cambio no toca qué se marca. Solo pasa ana, ventas, porque ana → ventas es una arista. Se rompe el paso (i) del segundo bloque: el padre anotado ya no es el nodo desde cuya lista se descubrió al hijo. En los 13 orígenes pasan 14 de 77, uno por cada vecino directo del origen.
5. `lista_corta.py` desde ana: 1 marcado, 0 de 0, 1 arista que sale, ana → ventas. Desde pc-viejo: 1, 0 de 0, 0. No muestran el error dc-01, eli y pc-viejo, que no tienen aristas: dejar afuera el último renglón de una lista vacía no cambia nada. El control de caminos pasa siempre, porque los caminos que da son válidos aunque sean menos. Falla el paso 4 del tercer bloque: la llamada de un marcado ya no recorre su lista entera.
6. Desde ana, con el renglón agregado: 12 marcados, 11 de 11 y 0 aristas que salen. El camino de los padres hasta dc-01 es ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01, de largo 8; `camino.py` dice «camino». No es el más corto: ana, soporte, pc-02, diego, admins-dominio, dc-01 tiene largo 5. Ningún certificado falla, porque ninguno promete el más corto.

## Un dictamen sobre una búsqueda con corte

Un dictamen de referencia:

- (i) **Conclusión verdadera, razón insuficiente.** Los caminos de los padres de la búsqueda nueva son válidos, pero no porque pasaron 13 corridas: la demostración del segundo bloque sigue valiendo tal cual, porque los padres se anotan igual, dentro del bucle y antes de marcar. El corte puede dejar menos marcados.
- (ii) **Verdadera.** Hasta el corte se ejecuta un prefijo de la búsqueda original finita. Si no se llega a dc-01, se ejecuta entera. En ambos casos hay a lo sumo n llamadas y cada una examina a lo sumo una lista finita. Contar marcas por sí solo no acota ese trabajo local. Se ahorran pasos si quedan aristas por examinar al cortar.

   | Origen | Sin corte (llamadas, aristas) | Con corte (llamadas, aristas) |
   |---|---|---|
   | ana | 12, 14 | 9, 9 |
   | diego | 3, 2 | 3, 2 |
   | eli | 1, 0 | 1, 0 |

- (iii) **Falsa para tres de los cuatro nodos.** carla, eli y srv-archivos son alcanzables desde ana: ana, ventas, pc-01, eli y ana, ventas, pc-01, bruno, soporte, srv-archivos, carla son caminos. Solo pc-viejo no es alcanzable. Falla el paso 4 del tercer bloque: al cortar, la llamada de soporte no llega a mirar soporte → srv-archivos y la de pc-01 no llega a mirar pc-01 → eli. Son aristas de un marcado a uno sin marcar, las que la demostración decía que no podían quedar: `verificar.py` las mostraría como aristas que salen. Para ese informe, dejar de revisar a carla sería un error grave: carla administra pc-01.
- (iv) **Falsa.** Funcionar en 13 orígenes no es una demostración, y además las corridas solo miraron los caminos, el certificado que la variante conserva, y no las aristas que salen, el que pierde.

Lo que el dictamen no demuestra: que el grafo describa bien el dominio. Un nodo alcanzable en el grafo puede no serlo en la red, y una relación que falta en `aristas.csv` puede esconder un camino real.
