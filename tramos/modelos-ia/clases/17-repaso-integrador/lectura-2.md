# Una prueba que separe dos causas

«Falló porque lo entrenaron mal» puede ser verdad. También puede ser lo primero que se te ocurrió. Para saberlo hace falta una prueba que dé **un resultado si la causa es esa y otro si la causa es la otra**.

El orden que usamos:

1. **Qué se vio.** El texto exacto que entró, lo que salió y lo que se esperaba.
2. **Dos causas** que expliquen lo mismo que se vio.
3. **Una prueba**, y qué saldría con cada causa. Se escribe antes de hacerla.
4. **Qué salió** y qué causa queda más débil.

Si en el paso 3 te da lo mismo con las dos, esa prueba no sirve para elegir. Buscá otra.

## Un ejemplo resuelto

Caso ficticio. Una heladería prueba un asistente con 40 preguntas guardadas y acierta 34. Después lo usa una semana con 40 preguntas de clientes y acierta 22.

- **Causa A, copias:** 24 de las 40 preguntas de prueba ya estaban en el entrenamiento. El 34 estaba inflado.
- **Causa B, otro tipo de pregunta:** el 34 no depende de las copias, pero los clientes preguntan cosas distintas de las que se probaron.

**Una prueba que no separa:** volver a correr las mismas 40. Con las dos causas pueden salir los mismos 34.

**Una que sí:** contar por separado las copias y las nuevas.

| Preguntas de prueba | Con la causa A | Con la causa B |
| --- | --- | --- |
| Copias (24) | 24 | 20 |
| Nuevas (16) | 10 | 14 |
| Total (40) | 34 | 34 |
| Aciertos en las nuevas | 63 % | 88 % |

El total es igual y la fila de las nuevas no. Con A, lo que no había visto se le da casi tan mal como lo que preguntan los clientes: 22 de 40 es 55 %. Con B, las nuevas salen bien y el problema aparece recién con los clientes.

Son números inventados para mostrar cada caso limpio. En uno real podrían pasar las dos cosas a la vez, y con 16 preguntas uno o dos aciertos mueven bastante el porcentaje.

## Qué queda dicho y qué no

Si sale como predecía A, B queda más débil. Eso no prueba A: podría haber una tercera causa que nadie escribió y que dé lo mismo. Por eso se firma «esto es lo que mejor explica lo que vimos», y se dice qué la haría caer.

Con un modelo de otra empresa muchas veces no vas a ver los pesos ni el entrenamiento. Igual podés cambiar el texto que entra y comparar salidas. Hay causas que así no se van a poder separar, y eso también se escribe.

## Completá

Caso ficticio. Un modelo de la heladería, entrenado durante 6 vueltas, tiene una sorpresa promedio de 3 bits en mensajes que no vio. Hay una copia guardada de cada vuelta.

- **Causa A:** al principio mejoraba también en lo que no vio, y después se ajustó de más a su texto.
- **Causa B:** nunca le fue bien con esos mensajes, porque son distintos de los de su texto.

Copiá y completá: ¿qué medirías en las 6 copias y qué forma tendría el resultado con cada causa? Guardalo para el chequeo.

> **Fuente:** que las copias entre entrenamiento y prueba inflan un resultado, y que hay que sacarlas de la prueba, adapta [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets), de Google, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: explicación con palabras propias. El método en cuatro pasos, la heladería y sus números son propios.
