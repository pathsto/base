# Vueltas y atajos

En el bloque anterior, carla, soporte, srv-archivos, carla, pc-01 resultó un recorrido que no es camino, porque vuelve a carla. Este bloque nombra esas vueltas, muestra cómo juntar dos recorridos y demuestra que una vuelta siempre se puede cortar. Una razón de la demostración te toca completarla.

## Recorridos cerrados y ciclos

Un **recorrido cerrado** empieza y termina en el mismo nodo. Un **ciclo** (*cycle*) es un recorrido cerrado de largo positivo que no repite nodos, salvo el primero, que vuelve al final.

En el dominio de prueba, bruno, ventas, pc-01, bruno es un ciclo de largo 3: quien controla la cuenta de bruno tiene los privilegios de ventas, con ellos administra pc-01, y en pc-01 puede encontrar las credenciales de bruno. soporte, srv-archivos, carla, soporte es otro, también de largo 3.

Con estas definiciones, un ciclo no es un camino: repite su primer nodo al final. Y un solo nodo es un camino de largo 0, pero no es un ciclo, porque su largo no es positivo.

## Juntar dos recorridos

Si un recorrido p termina en un nodo b y otro recorrido q empieza en b, se pueden **juntar**: primero p y después q, escribiendo b una sola vez. Por ejemplo, p = ana, ventas, pc-01, de largo 2, y q = pc-01, bruno, soporte, de largo 2, se juntan en ana, ventas, pc-01, bruno, soporte, de largo 4. El largo del recorrido juntado es la suma de los dos largos, porque cada arista de p y cada arista de q aparece una vez, y b no agrega ninguna.

## Un recorrido que repite se puede acortar

Tomá bruno, ventas, pc-01, bruno, soporte, un recorrido de largo 4 de bruno a soporte. Pasa dos veces por bruno. El tramo entre las dos pasadas, bruno, ventas, pc-01, bruno, es una **vuelta**: un recorrido cerrado de bruno a bruno dentro del recorrido más largo. En Lógica 11, un *bucle* era una arista de un nodo a sí mismo, y este grafo no tiene ninguno; una vuelta puede tener varias aristas. Si la sacás, queda bruno, soporte: un recorrido de largo 1, porque `bruno,soporte` está en `aristas.csv`. Llega al mismo lugar, es más corto y no repite nodos. Acá el nodo repetido es el primero: antes de la primera pasada por bruno no hay nada.

También funciona si el nodo repetido es el último. ana, ventas, pc-01, bruno, ventas es un recorrido de largo 4 de ana a ventas, y la segunda pasada por ventas es el final. Después de ella no hay ningún paso: el tramo que sigue es ventas solo, de largo 0. Si sacás la vuelta ventas, pc-01, bruno, ventas, queda ana, ventas, de largo 1.

Esto vale siempre. **Teorema.** Si u y z son nodos distintos y hay un recorrido de u a z, entonces el recorrido más corto de u a z es un camino.

**Demostración.** Los largos de los recorridos de u a z son números naturales, y hay al menos uno, así que alguno es el más chico: sea p un recorrido de u a z de largo mínimo. Supongamos que p no es un camino. Entonces algún nodo b aparece dos veces en p, y p se parte en tres recorridos juntados: uno de u a b, una vuelta de b a b de largo positivo y otro de b a z. El primero o el tercero pueden ser b solo, de largo 0, si b es u o si b es z. Al sacar la vuelta, se juntan el primero y el tercero.

**Para completar.** Te toca explicar los dos pasos que faltan. ¿Por qué lo que queda sigue siendo un recorrido de u a z? Mirá dónde termina el primer tramo y dónde empieza el tercero, y qué pasa si uno de los dos es b solo. ¿Por qué es más corto que p? Usá lo que viste sobre el largo de dos recorridos juntados. Después, decí por qué eso contradice cómo elegiste p, y qué queda demostrado. Escribilo en tu hoja.

La **distancia** de u a z es el largo del camino más corto de u a z. No tiene por qué ser igual a la de z a u: en el dominio, la distancia de bruno a ventas es 1, y la de ventas a bruno es 2, por ventas, pc-01, bruno.

Guardá tus respuestas antes del chequeo.

> **Fuentes.** Las definiciones de recorrido cerrado y ciclo, juntar dos recorridos con su largo (lema 9.2.2), el teorema con la idea de su demostración (teorema 9.2.3) y la distancia (definición 9.2.4) remiten a Eric Lehman, F. Thomson Leighton y Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), §9.2, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), que solo se enlaza: la explicación es propia, con otras letras, el caso es del dominio de prueba y los pasos que faltan quedan para completar. Que un ciclo es un recorrido cerrado sin otros nodos repetidos está también en colaboradores de Wikipedia, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172), sección «Tipos de trayectorias relacionadas», [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), con otras palabras. El dominio es ficticio.
