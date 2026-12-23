# El informe sobre el asistente del coro

Caso ficticio. Un coro entrena un modelo chico para contestar mensajes: horarios de ensayo, partituras y ausencias. Estas son sus notas.

**Entrenamiento.** Se guardó una copia después de cada vuelta. Sorpresa promedio, en bits:

| Vuelta | En su texto | En mensajes que no vio |
| --- | --- | --- |
| 1 | 2.9 | 3.0 |
| 2 | 2.1 | 2.4 |
| 3 | 1.6 | 2.2 |
| 4 | 1.2 | 2.5 |
| 5 | 0.9 | 2.9 |

**Prueba.** 40 mensajes. La referencia contesta siempre la respuesta más común del entrenamiento. Después se vio que 12 ya estaban en el texto de entrenamiento.

| | Aciertos en los 12 repetidos | Aciertos en los 28 nuevos |
| --- | --- | --- |
| Modelo | 12 | 18 |
| Referencia | 8 | 14 |

**Uso.** La ventana es de 600 tokens y se reservan 150 para la respuesta. Las instrucciones ocupan 120 y la conversación, 380. Ante una pregunta, el primer token de la respuesta tiene esta fila: `sí` 0.5, `no` 0.4, `quizás` 0.1. Al sortear sale la primera opción cuya suma acumulada es mayor que el número.

**Respuestas falsas.** En la semana hubo tres. Se buscó en el entrenamiento y no apareció ninguna frase falsa.

El informe afirma:

- **K.** Conviene quedarse con la copia de la vuelta 3, porque es la que menos sorpresa tiene en los mensajes que no vio.
- **L.** El modelo le saca 8 aciertos a la referencia en los 40 mensajes, y la mitad de esa diferencia viene de los repetidos.
- **M.** Las instrucciones y la conversación entran enteras, y todavía sobran 100 tokens.
- **N.** De la vuelta 3 a la 5, el modelo mejora en su texto y empeora en lo que no vio.
- **O.** Si se sortea el primer token y toca 0.50, la respuesta empieza con `sí`.
- **P.** Al sacar los repetidos, el modelo baja de 75 % a 64 % y la referencia se queda en 55 %.
- **Q.** En los mensajes nuevos, el modelo sigue por encima de la referencia, ahora por 4 aciertos.
- **R.** Como el entrenamiento no tiene frases falsas, las tres respuestas falsas salieron del sorteo.
- **S.** Con temperatura 1/2, `quizás` pasa de 0.1 a cerca de 0.02.

Hay **cuatro** afirmaciones que no se sostienen con las notas. Encontralas, escribí la cuenta o el motivo y corregí cada una. De las otras cinco, anotá en una línea por qué se sostienen.

El caso es propio.
