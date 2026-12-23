# Dónde termina la punta

Caso ficticio. Un robot reparte etiquetas. Para recibir la siguiente tiene que quedar en C3 mirando a la derecha de la hoja. El pedido dice que sale de B4 mirando arriba, avanza una casilla, gira un cuarto de vuelta a su derecha y avanza una casilla. ¿Lo deja listo para recibir la etiqueta?

## Un tablero que no se gira

Dibujá cinco columnas, de A a E de izquierda a derecha, y cinco filas, de 1 a 5 de arriba abajo. La letra va primero: B4 está en la segunda columna y la cuarta fila. Dejá fija la hoja. Arriba, abajo, izquierda y derecha en el registro son los bordes de la hoja.

| Fila | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | A1 | B1 | C1 | D1 | E1 |
| 2 | A2 | B2 | C2 | D2 | E2 |
| 3 | A3 | B3 | C3 | D3 | E3 |
| 4 | A4 | B4 | C4 | D4 | E4 |
| 5 | A5 | B5 | C5 | D5 | E5 |

Estas son las reglas propias de todas las pistas cuadradas de la clase:

- **Avanzá**: mové la ficha una casilla hacia su punta sin cambiar el rumbo. No hay diagonales. Si fuera a salir del tablero, dejala donde está, marcá esa orden como imposible y cortá la prueba. No vale como ruta cumplida.
- **Girá a tu derecha** o **girá a tu izquierda**: un cuarto de vuelta en el lugar. El lado es el de la ficha. Si apunta abajo, su derecha queda a la izquierda de quien mira la hoja. Para comprobarlo, apuntá la ficha hacia arriba, marcá su borde derecho con un punto y orientala hacia abajo. Mirá de qué lado quedó el punto.
- Cumplí una orden por vez, en el orden escrito. Pasar por la meta no corta el viaje: hay que acabar la tira. Salvo que el pedido exija un rumbo final, solo importa la casilla de llegada.

## La hoja de prueba

Antes de mover, escribí la tira completa. Mi predicción es C3 mirando a la derecha: desde B4 tengo que subir una fila y después desplazarme una columna hacia la derecha. Ahora sigo el papel, no mi intención.

| Orden | Casilla al terminarla | Punta |
| --- | --- | --- |
| Salida | B4 | Arriba |
| Avanzá | B3 | Arriba |
| Girá a tu derecha | B3 | Derecha |
| Avanzá | C3 | Derecha |

Sí, queda listo. La fila del giro no sobra. Si la salteara al copiar porque vuelve a decir B3, el último avance llevaría a B2. Guardar la casilla y la punta explica por qué el robot sale de B3 hacia C3 y no hacia B2.

Al probar otra versión, volvé a colocar la ficha en la casilla de salida con la punta original. Si cambiás la tira a mitad de camino, el resultado ya no corresponde a lo que escribiste.

Traducción y adaptación de [Kidbots, pasos 2 a 5 y 8 a 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablero reducido, ficha individual, recorridos y pruebas propios.
