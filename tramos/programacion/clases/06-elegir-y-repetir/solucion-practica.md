# Cómo contrastar las hojas

Casos ficticios. En los registros, cada par de casilla y punta muestra cómo quedó la ficha. Hay otras hojas posibles: compará el pedido, el final y las filas de tu prueba, no solo las palabras.

## 1. De la tira a la hoja

```
1  Repetí 4 veces:
2      Avanzá
3  Girá a tu derecha
4  Repetí 4 veces:
5      Avanzá
6  Fin
```

```
1  Mientras puedas avanzar:
2      Avanzá
3  Girá a tu derecha
4  Mientras puedas avanzar:
5      Avanzá
6  Fin
```

| Salida, mirando arriba | Con «Repetí» | Con «Mientras» |
| --- | --- | --- |
| A5 | Cumple: E1 derecha | Cumple: E1 derecha |
| A3 | Se corta en A1, al tercer avance | Cumple: E1 derecha |
| C4 | Se corta en C1, al cuarto avance | Cumple: E1 derecha |

La prueba desde A5 no distingue las hojas. Las otras dos sí.

La hoja con «Mientras» sirve desde las 25 casillas. Sin cajas, el primer «Mientras» solo contesta no en la fila 1, sin cambiar de columna. El giro deja la punta a la derecha. El segundo solo contesta no en la columna E, sin cambiar de fila. Eso es E1. En cada repetición hay como mucho cuatro avances, así que las dos terminan. La razón usa que sale mirando arriba: desde A5 mirando abajo termina en A5.

Una caja en C1 alcanza: A5 arriba → A4 → A3 → A2 → A1 arriba → A1 derecha → B1 derecha. La respuesta en B1 es no y llega a Fin en B1. Sirve cualquier caja puesta en la ruta. Una caja fuera de la ruta no cambia nada.

## 2. Un cruce con caja

```
 1  Si podés avanzar:
 2      Avanzá
 3      Avanzá
 4  Si no:
 5      Girá a tu derecha
 6      Avanzá
 7      Girá a tu izquierda
 8      Avanzá
 9      Avanzá
10      Girá a tu izquierda
11      Avanzá
12  Fin
```

- **Celeste.** C4 arriba → C3 arriba → C2 arriba. Cumple.
- **Gris.** C4 arriba → C4 derecha → D4 derecha → D4 arriba → D3 arriba → D2 arriba → D2 izquierda → C2 izquierda. Cumple.
- **Rojo.** C4 arriba → C4 derecha. La línea 6 es imposible y la prueba se corta en C4. El no de la línea 1 llevó a una parte que da por libre la columna D sin preguntar.

**La copia no es lo mismo.** «Si no» usa la respuesta que ya se dio. «Si no podés avanzar» pregunta otra vez, con el carrito quizás en otro lugar. En el celeste y en el gris el recorrido coincide. En el verde, la hoja original termina en C2 y cumple. La copia avanza hasta C2, vuelve a preguntar, encuentra la caja de C1 y empieza el rodeo: C2 derecha → D2 derecha → D2 arriba → D1 arriba. El avance siguiente sale por el borde y la prueba se corta en D1. Rechazo la copia.

Para el rojo pregunto otra vez después del primer giro:

```
 1  Si podés avanzar:
 2      Avanzá
 3      Avanzá
 4  Si no:
 5      Girá a tu derecha
 6      Si podés avanzar:
 7          Avanzá
 8          Girá a tu izquierda
 9          Avanzá
10          Avanzá
11          Girá a tu izquierda
12          Avanzá
13      Si no:
14          Girá a tu izquierda
15          Girá a tu izquierda
16          Avanzá
17          Girá a tu derecha
18          Avanzá
19          Avanzá
20          Girá a tu derecha
21          Avanzá
22  Fin
```

En el rojo: C4 arriba → C4 derecha → C4 arriba → C4 izquierda → B4 izquierda → B4 arriba → B3 arriba → B2 arriba → B2 derecha → C2 derecha. Hay tres caminos hasta Fin: sí (celeste), no y sí (gris), no y no (rojo). No probé todos los tableros. Con cajas en C3, D4 y B4 se corta en C4, y con cajas en C3 y D3 se corta en D4.

## 3. La ronda

Desde la línea 1 salen dos flechas: el sí va a la línea 2 y el no va a Fin. Desde la 2, el sí va a la 3 y el no a la 5. Las flechas que salen de 3 y de 5 vuelven a 1.

- **Meta en A1.** La primera respuesta es no: ya está en la meta. Cumple sin moverse.
- **Meta en E4.** A1 → B1 → C1 → D1 → E1, giro hacia abajo, E2 → E3 → E4. Cumple con siete avances y un giro.
- **Meta en C3.** Recorre el borde: de A1 a E1, a E5, a A5 y otra vez a A1. Allí gira y queda mirando a la derecha, por leer la línea 1. Es la misma situación de la salida, después de 16 avances y 4 giros. No termina.

La hoja alcanza las 16 casillas del borde y ninguna de las 9 de adentro. La prueba con C3 vale para las nueve: mientras la meta no esté en el borde, el recorrido es el mismo, porque la respuesta de la línea 1 siempre es sí.

Desde C3 mirando arriba pasa por C3, C2 y C1 y después sigue por el borde. Cambian de grupo C3 y C2: ahora son 18 metas alcanzadas. La primera situación repetida es C1 mirando a la derecha, por leer la línea 1. No coincide con la salida: el carrito entra en la ronda y no vuelve a C3.

## 4. Rodeado

Falla con las cuatro cajas: C3 arriba → C3 derecha → C3 abajo → C3 izquierda → C3 arriba. Vuelve a la línea 1, con la misma casilla y la misma punta. En el diagrama hay una flecha hacia la línea 3, pero este viaje nunca recibe la respuesta que la abre.

```
1  Repetí 3 veces:
2      Si no podés avanzar:
3          Girá a tu derecha
4  Si podés avanzar:
5      Avanzá
6  Fin
```

En cuanto la punta mira a una casilla libre, las vueltas que quedan no hacen nada.

- **Sin cajas.** No gira. Termina en C2 mirando arriba.
- **Única salida en B3**, con cajas en C2, D3 y C4. Tres giros: C3 derecha → C3 abajo → C3 izquierda. Avanza y termina en B3.
- **Cuatro cajas.** Tres giros. En la línea 4 la respuesta es no y llega a Fin en C3 mirando a la izquierda.

Tres es el mínimo. Con dos vueltas, si la única salida es B3, el carrito queda mirando abajo contra la caja de C4 y llega a Fin sin cumplir. Con cuatro también se cumple, pero sobra una vuelta: el cuarto giro solo ocurre cuando está encerrado. En ese caso el carrito vuelve a C3 mirando arriba, como en la salida, y aun así termina: al salir faltaban cuatro vueltas y ahora no falta ninguna. La situación no es la misma.

Si escribiste preguntas una dentro de otra, sin «Repetí», el tablero que obliga a hacer el último giro es el mismo: cajas en C2, D3 y C4, con B3 como única salida.

En la hoja de arriba, todos los caminos llegan a Fin porque «Repetí» tiene la cantidad escrita y el único avance está detrás de una pregunta que confirma que se puede. Llegar a Fin no dice si salió o quedó encerrado: para saberlo hay que mirar la casilla.

## 5. Tres pruebas buenas

Rechazo la hoja. La pregunta de la línea 1 protege el primer avance. Nadie pregunta antes del segundo.

| Salida | Hoja entregada | Con un solo «Avanzá» |
| --- | --- | --- |
| A3 | Cumple | Cumple |
| B3 | Llega a E3 y se corta | Cumple |
| C3 | Cumple | Cumple |
| D3 | Llega a E3 y se corta | Cumple |
| E3 | Cumple, sin avances | Cumple, sin avances |

Desde D3: respuesta sí → E3 → la línea 3 es imposible. El carrito quedó sobre la meta, pero la prueba se cortó antes de Fin. Una foto de la llegada no muestra esa diferencia. Las tres salidas que eligió el equipo están a cuatro, dos y cero casillas de la meta: siempre de a pares.

```
1  Mientras no estés en la meta:
2      Avanzá
3  Fin
```

Ahora se pregunta después de cada avance. Las cinco salidas están probadas y son todas las que admite el pedido. La firma vale para la fila libre: con una caja en D3, el carrito que sale de A3 se corta en C3.

Traducción y adaptación de [Kidbots, pasos 2 a 5 y 8 a 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablero reducido, ficha individual, cajas, preguntas, hojas y pruebas propias.
