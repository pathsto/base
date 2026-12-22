# Dónde termina cada camino

En la clase 3 dibujaste redes con puntos y líneas. Un diagrama de flujo también es un grafo: cada línea de la hoja es un punto y cada flecha dice qué puede venir después. Acá las flechas tienen un solo sentido.

El diagrama muestra todos los caminos que el papel **permite**. La hoja de prueba muestra cuál **tomó** un viaje. Para revisar una hoja hacen falta las dos cosas. Un viaje puede acabar de cuatro maneras:

| Final | Qué ves en la hoja de prueba |
| --- | --- |
| **Cumple** | Llega a Fin y queda como se pidió |
| **Termina sin cumplir** | Llega a Fin, pero en otra casilla o con otra punta |
| **Se corta** | Aparece una orden imposible antes de Fin |
| **No termina** | Vuelve a una situación que ya pasó |

La última necesita una razón, porque nadie puede anotar infinitas filas. La **situación** es la línea que se está por leer, la casilla y la punta. Si las tres se repiten y nadie toca el tablero, la respuesta va a ser la misma, la orden siguiente también, y todo lo que ya pasó vuelve a pasar. Ahí podés dejar de anotar. Repetir solo la casilla no alcanza: con otra punta, lo que sigue puede ser distinto.

«Repetí 2 veces» no da vueltas sin fin, porque la cantidad ya está escrita. Por eso, si la hoja usa «Repetí», anotá también cuántas vueltas faltan: es parte de la situación. Si esa cantidad cambió, repetir línea, casilla y punta no prueba que el viaje no termine.

## Una hoja para firmar

Caso ficticio. Un carrito está en la esquina A1 mirando arriba. Hay que sacarlo de ahí hacia una casilla vecina. La hoja dice:

```
1  Mientras no puedas avanzar:
2      Girá a tu derecha
3  Avanzá
4  Fin
```

En el primer tablero hay una caja en B1. En el segundo hay cajas en B1 y en A2. Te piden una firma que valga para los dos.

Dibujá el diagrama. Decidí qué firmarías y defendelo en papel con una hoja de prueba por tablero. Guardá tu decisión. En el chequeo la hoja vuelve en otra esquina.

## Para llevarte

- «Si» pregunta una vez y elige una sola parte. «Mientras» pregunta antes de cada vuelta y puede no cumplir ninguna.
- Llegar a Fin y cumplir el pedido son dos comprobaciones distintas.
- Para afirmar que un viaje no termina, mostrá dos filas con la misma línea, la misma casilla y la misma punta. Si la hoja usa «Repetí», también tienen que faltar las mismas vueltas.
- Una hoja con preguntas tiene varios caminos. Probá al menos una salida para cada flecha y otra en la que «Mientras» conteste no desde el comienzo.

Traducción y adaptación de [Kidbots, pasos 2 a 5 y 8 a 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablero reducido, ficha individual, cajas, preguntas, hojas y pruebas propias.

El dibujo de puntos y conexiones es una adaptación de [Levin ©2013–2019, Graph Theory](https://discrete.openmathbooks.org/dmoi3/ch_graphtheory.html). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: los puntos son líneas de una hoja y las conexiones tienen sentido. Los cuatro finales son una clasificación propia.
