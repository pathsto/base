# El informe del vivero

Caso ficticio. Un vivero probó un asistente en una charla de cinco turnos. En la pregunta 1, la persona dio la medida de su balcón. Ningún otro mensaje la repite. La respuesta 5 recomendó macetas que ahí no entran. El informe que sigue tiene **cuatro afirmaciones equivocadas**.

| Turno | Pregunta (tokens) | Respuesta (tokens) |
| --- | --- | --- |
| 1 | 40 | 90 |
| 2 | 25 | 60 |
| 3 | 30 | 95 |
| 4 | 35 | 80 |
| 5 | 20 | 70 |

- El programa reenvía todos los mensajes anteriores y la pregunta nueva.
- La ventana es de 512 tokens y la reserva para la respuesta, de 100.
- Si el pedido no entra, el programa saca mensajes enteros, desde el más antiguo, hasta que entra.
- El modelo tiene 2600 millones de parámetros, guardados con 2 bytes por número. La máquina tiene 5 GiB libres.
- La atención compara cada token con los anteriores y consigo mismo.

El informe dice:

- **J.** Sin cortar nada, el quinto pedido tendría 475 tokens: 455 de los cuatro turnos anteriores y 20 de la pregunta nueva.
- **K.** En el quinto turno quedó afuera un solo mensaje, la pregunta 1. Sin ella el pedido mide 435 tokens, que son menos que 512.
- **L.** Sumando los cinco pedidos, al modelo se le mandaron 545 tokens, lo mismo que mide la charla completa.
- **M.** Con una ventana de 1024 y la misma reserva, el quinto pedido entra completo. Como la medida llega al modelo, la respuesta 5 respeta el tamaño del balcón.
- **N.** Con la ventana de 512, el quinto pedido no llevaba la medida del balcón. Para explicar la falla no hace falta suponer que el modelo la recibió y no la usó.
- **O.** Si un pedido pasa de 345 a 690 tokens, los pares de cada atención pasan de 59.685 a 119.370.
- **P.** Si esos 690 tokens se mandan en dos pedidos separados de 345, son 119.370 pares en total, pero ningún token del segundo se compara con los del primero.
- **Q.** Los parámetros ocupan 5,2 GB. Aun así entran en los 5 GiB libres de la máquina, porque son 4,84 GiB.
- **R.** Con 4 bytes por número, los mismos parámetros ocuparían cerca de 9,69 GiB y no entrarían en esa máquina.

Podés usar calculadora. Anotá tu veredicto para cada afirmación antes de volver a las lecturas. Para cada error, citá el dato o la cuenta que lo refuta, decí con qué prueba mínima lo mostrarías y escribí una frase que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

La charla y el informe son propios.
