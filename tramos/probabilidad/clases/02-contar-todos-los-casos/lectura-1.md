# Tres maneras de escribir los mismos casos

Cantina ficticia. El menú del día lleva **un plato y una bebida**. Los platos son guiso, tarta o milanesa, y las bebidas, agua o jugo. ¿Cuántos menús distintos se pueden pedir?

Podés ir diciendo combinaciones a medida que se te ocurren. Con seis quizás alcance. Con veinte vas a saltear alguna o a decir otra dos veces, y no te vas a dar cuenta. Hace falta un orden que avise cuando falta una.

## Un caso resuelto

**Lista ordenada.** Dejá quieto lo primero y recorré todo lo segundo. Recién cuando se termina, cambiá lo primero.

1. guiso y agua, guiso y jugo
2. tarta y agua, tarta y jugo
3. milanesa y agua, milanesa y jugo

**Tabla.** Una fila por plato y una columna por bebida. Cada casilla es un menú.

| | agua | jugo |
|---|---|---|
| **guiso** | guiso y agua | guiso y jugo |
| **tarta** | tarta y agua | tarta y jugo |
| **milanesa** | milanesa y agua | milanesa y jugo |

**Árbol.** Una rama por plato y, desde cada una, una rama por bebida. Cada camino, desde el principio hasta una punta, es un menú.

![Árbol de menús. Del comienzo salen tres ramas: guiso, tarta y milanesa. De cada una salen dos: agua y jugo. En total hay seis puntas.](img/arbol-menu.svg)

Las tres dan los mismos seis menús. Sirven porque cada menú tiene un solo lugar: si falta uno, queda un hueco, y si aparece dos veces, está fuera de lugar.

- La **lista** sirve siempre, si respetás el orden.
- La **tabla** es cómoda cuando se eligen dos cosas.
- El **árbol** sirve cuando se eligen tres o más, o cuando lo que elegís primero cambia lo que queda para después.

## Cuándo se puede multiplicar

En el árbol hay 3 platos y de cada uno salen 2 bebidas: 3 × 2 = 6. Multiplicar vale porque **de todas las ramas sale la misma cantidad**.

Ahora la cantina avisa que el guiso viene solo con agua. La rama del guiso tiene una punta y las otras, dos. Ya no podés multiplicar 3 × 2. Sumá rama por rama: 1 + 2 + 2 = 5.

Antes de multiplicar, preguntate si alguna rama es distinta. Si lo es, contá las puntas.

> **Fuente:** la comparación de la lista, la tabla y el árbol está adaptada de [Grado 7, unidad 8, lección 8](https://im.kendallhunt.com/MS_ES/students/2/8/8/index.html), de Illustrative Mathematics y Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: la cantina ficticia, el dibujo y el caso en que no se puede multiplicar son propios.
