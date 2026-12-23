# Qué se mandó en cada pedido

Las salidas son de Python 3.14.3; con 3.9.6 salió lo mismo.

## 1. Cinco turnos a mano

| Turno | Pregunta | Respuesta | Pedido |
| --- | --- | --- | --- |
| 1 | 12 | 8 | 12 |
| 2 | 6 | 10 | 12 + 8 + 6 = 26 |
| 3 | 7 | 9 | 26 + 10 + 7 = 43 |
| 4 | 5 | 11 | 43 + 9 + 5 = 57 |
| 5 | 8 | 10 | 57 + 11 + 8 = 76 |

- **Último pedido:** 76.
- **Suma de los cinco:** 12 + 26 + 43 + 57 + 76 = 214.
- **Charla completa:** 76 + 10 = 86.

Por mensaje: 12 × 5 + 8 × 4 + 6 × 4 + 10 × 3 + 7 × 3 + 9 × 2 + 5 × 2 + 11 + 8 = 214. La respuesta 5 no va en ninguno de los cinco.

La suma es casi tres veces el último pedido. No es una regla: depende de cuántos turnos hay y de lo que mide cada mensaje.

## 2. Se llena la ventana

1. El límite es 70 − 12 = 58. Entran completos los cuatro primeros. El cuarto mide 57. El quinto, 76, no entra.
2. **Programa A.** Sin la pregunta 1 quedan 64: todavía es más que 58. Sin la respuesta 1 quedan 56 y entra. Quedan afuera la pregunta 1 y la respuesta 1. La suma baja a 12 + 26 + 43 + 57 + 56 = 194.
3. **Programa B.** Los turnos 1 y 2 miden 36 y el resumen, 11: 76 − 36 + 11 = 51. Entra. Ya no están las veinte personas, los dos bebés, los parlantes del armario ni el lugar en la heladera. Con dos de ellos alcanza.
4. **Programa C.** Nada: el quinto pedido no se manda. La persona ve el error y sabe que tiene que hacer algo.
5. El pedido del turno 5 empieza en «queremos poner música». «Veinte personas» no está, así que el modelo no pudo tomarlo de ahí. No se sabe de dónde sale «treinta». Una prueba: agregarle al pedido de 56 solo «veinte personas», que son 2 tokens. Da 58, justo el límite. Mandar varias veces el pedido con y sin esas dos palabras, y contar en cuántas respuestas aparece veinte. Agregar la pregunta 1 entera no sirve: 56 + 12 = 68, y el programa la vuelve a sacar. También vale usar una ventana más grande, la misma para los dos pedidos. Si con el dato presente tampoco aparece, el corte no alcanza como explicación.

## 3. La misma cuenta con un programa

Los tres espacios:

```python
        mensajes = mensajes[1:]
            pedido = recortar(completo, ventana - reserva)
            suma = suma + contar(pedido)
```

`CHARLA[:i + 1]` incluye el mensaje `i`, que es la pregunta nueva. Con `CHARLA[:i]` quedaría afuera.

```text
ventana: 1000 reserva: 12
pedido: 12 mensajes afuera: 0
pedido: 26 mensajes afuera: 0
pedido: 43 mensajes afuera: 0
pedido: 57 mensajes afuera: 0
pedido: 76 mensajes afuera: 0
suma de los pedidos: 214
ventana: 70 reserva: 12
pedido: 12 mensajes afuera: 0
pedido: 26 mensajes afuera: 0
pedido: 43 mensajes afuera: 0
pedido: 57 mensajes afuera: 0
pedido: 56 mensajes afuera: 2
suma de los pedidos: 194
```

**El caso del límite 5.** Muestra `[]`. La pregunta 5 sola mide 8, así que el programa la saca también y manda un pedido vacío. Un programa de chat tendría que avisar que la pregunta no entra. También vale pedir que la acorten. Mandar el pedido vacío sin avisar, no.

## 4. Pares de la atención

La grilla tiene 1 + 2 + 3 + 4 + 5 = 15 marcas. Con 10 tokens, 10 × 11 / 2 = 55: 3,667 veces más. El espacio es `token`: el número 3 se compara con 3, los dos anteriores y él mismo.

```text
5 15 3.667
10 55 3.818
100 5050 3.98
200 20100 3.99
400 80200 3.995
```

El número de veces sube y se acerca a 4, sin llegar. Si marcaste las 25 casillas, contaste también los tokens que vienen después: la máscara los tapa.

**Para la mitad de los pares** no hace falta la mitad de los tokens. De 200 a 100, los pares pasan de 20.100 a 5050: quedan cerca de un cuarto. Con 141 tokens ya hay 10.011, un poco menos que la mitad. No hacía falta encontrar el 141.

## 5. Memoria para guardar los parámetros

El espacio es `2 ** 30`. Cada lista trae primero los GB y después los GiB.

```text
Norte 4 [28.0, 26.08]
Norte 2 [14.0, 13.04]
Norte 1 [7.0, 6.52]
Sur 4 [24.8, 23.1]
Sur 2 [12.4, 11.55]
Sur 1 [6.2, 5.77]
```

**Entran** Norte con 1 byte, Sur con 2 y Sur con 1.

**Cambia Sur con 2 bytes.** 12,4 es más que 12, y parece que no entra. Pero 12,4 son GB y 12 son GiB. En la misma unidad, 11,55 GiB es menos que 12 GiB. También se puede pasar la máquina a GB: 12 GiB son 12,88 GB.

**La elección.** Vale cualquiera de las tres si decís qué falta. Sur con 2 bytes deja 0,45 GiB para todo lo demás: puede no alcanzar. Con 1 byte sobra más lugar, pero los números están más redondeados. En los tres casos falta medir cuánta memoria pide al responder, con el pedido más largo que esperás, y cómo son las respuestas. Norte con 2 bytes no es una opción: 13,04 GiB no entran.

**Con 152 tokens** cambian solo los pares: de 76 × 77 / 2 = 2926 a 152 × 153 / 2 = 11.628. Los parámetros y su memoria son los mismos. Lo que sí puede crecer es la memoria de los resultados intermedios, que no está en esta cuenta.

## 6. El reglamento que se perdió

**Rechazaría el cambio de modelo.** El informe cuenta solo las preguntas. El límite es 4000 − 500 = 3500, y cada pedido lleva el reglamento, las preguntas y las respuestas anteriores:

| Pregunta | Pedido completo | ¿Hasta 3500? |
| --- | --- | --- |
| 1 | 1900 | sí |
| 2 | 2400 | sí |
| 3 | 2900 | sí |
| 4 | 3400 | sí |
| 5 | 3900 | no |

En la quinta, el programa saca el mensaje más viejo, que es el reglamento. El pedido queda en 2100. Coincide con el momento en que aparecen los plazos inventados. Más parámetros no cambian lo que se manda.

**Un cambio concreto:** que el programa deje siempre el reglamento y corte desde la primera pregunta. En la quinta saca la pregunta 1 y la respuesta 1: 3900 − 100 − 400 = 3400. Entra.

También valen, con su cuenta: acortar el reglamento o usar una ventana más grande. Las dos solo demoran el problema si la regla de corte no cambia. Con una ventana de 8000 y la misma reserva, el reglamento se pierde en la pregunta 13, cuando el pedido completo llega a 7900 y el límite es 7500.

**La prueba:** leer el quinto pedido que se mandó y confirmar que el reglamento falta. Después, repetir las mismas preguntas con el reglamento fijo. Si los plazos inventados siguen, hay otra causa.

**También vale autorizar con una condición:** cambiar de modelo solo si, con el reglamento comprobado en el pedido, los plazos inventados siguen, y si el modelo nuevo los reduce en las mismas preguntas.

**El límite:** que el reglamento esté en el pedido no garantiza que la respuesta lo siga. Y con el reglamento fijo se pierden preguntas viejas: puede faltar otro dato.

La charla, los programas y las cuentas son propios.
