# Leer las dos columnas

Ahora un texto de verdad: el *Quijote*. El programa contó los capítulos 11 a 20 de la primera parte, unas 31.000 palabras. Se midió en los capítulos 21 y 22. La regla para las desconocidas, fijada antes: las palabras que aparecen una sola vez en el entrenamiento se cuentan como `<desconocido>`. Así ese token también tiene cuentas, cosa que no pasa si solo se reserva. Quedan 2075 tokens posibles. En lo no visto, 1359 de las 8434 predicciones son `<desconocido>`. El extra es 0,01.

| Contexto | Sorpresa en entrenamiento | Sorpresa en lo no visto |
| --- | --- | --- |
| 1 palabra | 5,40 | 7,33 |
| 2 palabras | 4,55 | 9,15 |
| 3 palabras | 4,44 | 10,42 |

Leída sola, la primera columna dice que conviene mirar tres palabras. La segunda dice lo contrario. Cada palabra que se agrega al contexto mejora lo que el programa ya vio y empeora lo nuevo. Eso se llama **sobreajuste** (*overfitting*): la tabla copia el entrenamiento en lugar de quedarse con lo que se repite en otros textos.

Se ve también en las filas. Con tres palabras hay 25.711, y 23.681 tienen un solo siguiente. En lo no visto, dos de cada tres contextos no tienen fila.

El corte está en el paso de una palabra a dos: desde ahí, alargar solo ayuda en lo ya visto. Vale para esta cantidad de texto. Con mucho más, el corte podría estar en otro lado.

## Tres lecturas que engañan

**Sumar 1 esconde la señal.** Con los mismos capítulos y extra 1:

| Contexto | Entrenamiento | No visto |
| --- | --- | --- |
| 1 palabra | 8,55 | 8,55 |
| 2 palabras | 9,65 | 10,27 |
| 3 palabras | 9,94 | 10,85 |

La columna de entrenamiento ya no baja. Las cuentas guardadas son las mismas; lo que se sumó las tapa. Cuánto tapa depende de las cuentas de cada fila y del tamaño del vocabulario. En un texto corto, 0,1 también puede alcanzar.

**Juntar muchas palabras en `<desconocido>` baja el número.** Si se mandan ahí todas las que aparecen menos de 100 veces, la sorpresa en lo no visto con una palabra pasa de 7,33 a 2,85. Pero ahora son `<desconocido>` 4521 predicciones, más de la mitad; antes eran 1359. Acertar «acá va alguna palabra rara» es más fácil que acertar cuál. Dos sorpresas se comparan solo con el mismo vocabulario y los mismos tokens para predecir.

**No todo error es memorizar.** Un texto de otro tema trae palabras que faltan y combinaciones distintas. Eso falla aunque el modelo no haya copiado nada. Para comparar sirve el **reparto parejo**: si las 2075 opciones recibieran lo mismo, la sorpresa sería 11,02. Un número cercano a ese dice que el modelo casi no aporta. Uno mayor, que apostó por otras palabras.

## Decidí antes de seguir

Caso ficticio, con números inventados. Dos programas usan el mismo vocabulario y predicen los mismos tokens.

| | Entrenamiento | No visto |
| --- | --- | --- |
| Programa R | 1,2 | 4,6 |
| Programa S | 2,9 | 3,3 |

¿Cuál usarías con notas nuevas del mismo tipo? ¿Cuál copia más? ¿Qué cambia si las notas son de otro tema? Guardá tu decisión para el chequeo.

## Para llevarte

- Separá, fijá el vocabulario y elegí la regla para las palabras nuevas antes de medir.
- El extra va a cada palabra del vocabulario. Así cada fila suma 1, también la de un contexto nunca visto.
- Si la sorpresa baja en entrenamiento y sube en lo no visto, el modelo está copiando.
- Informá cuántas desconocidas hay. Con otro tema, buscá más de una causa.

El texto es *Don Quijote*, de Miguel de Cervantes, en dominio público, en la [edición de Project Gutenberg](https://www.gutenberg.org/ebooks/2000). Para contar se pasó a minúsculas, se sacaron los signos y los títulos, y cada párrafo termina en `<fin>`. Las medidas son propias. Las curvas que se separan son una adaptación de Google for Developers, [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y otros datos.
