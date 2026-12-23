# Casos que el modelo ya había visto

Si una pregunta de la prueba estaba en el entrenamiento, acertarla puede ser copiar. En inglés esto se llama *data contamination* (contaminación de los datos). El número sube y no sabés cuánto de eso va a repetirse con preguntas nuevas.

## Cómo se buscan

Hay que tener a mano los dos textos, el de entrenamiento y el de prueba. Tres búsquedas, de la más estricta a la más amplia:

1. **Igual letra por letra.** Es rápida y se le escapan copias: `Ana toma mate.` y `ana toma mate` no son iguales para un programa.
2. **Igual después de limpiar.** Se pasa todo a minúsculas y se sacan los signos.
3. **Casi igual.** Se busca la racha más larga de palabras seguidas que comparten. Desde qué largo se cuenta como casi copia lo decidís vos, antes de ver los aciertos.

Ninguna de las tres encuentra la misma pregunta contada con otras palabras o en otro idioma.

## Qué salió en GSM8K

Comparamos los 1319 problemas de prueba con los 7473 de entrenamiento. Iguales después de limpiar: **ninguno**. Con 13 o más palabras seguidas en común: **tres**. Este es uno:

| | Problema, traducido y recortado |
| --- | --- |
| Entrenamiento | Bella compró 11 estampillas de copos de nieve, 9 más de camiones que de copos y 13 menos de rosas que de camiones. ¿Cuántas compró en total? |
| Prueba | Max compró 16 estampillas de copos de nieve, 3 más de camiones que de copos y 9 menos de rosas que de camiones. ¿Cuántas compró en total? |

La cuenta es la misma con otros números. Los dos modelos acertaron el de Max. Esto es lo que cambia al sacar los tres:

| | Casos | A | B |
| --- | --- | --- | --- |
| Todos | 1319 | 515 | 458 |
| Sin los tres | 1316 | 513 | 455 |

Acá la cuenta casi no se mueve. En la práctica vas a ver otra prueba donde cambia quién gana.

**Lo que esta búsqueda no dice.** Solo miramos los problemas con que se terminaron de entrenar. Antes de eso, los modelos habían leído otro texto, enorme, que no está publicado ahí. Cuando ese texto no se puede revisar, lo honesto es escribir «no se pudo comprobar».

## Rehacer la cuenta

Se sacan los casos repetidos **para todos los modelos**, los haya acertado quien los haya acertado. Si le sacás solo los aciertos a uno, los modelos dejan de rendir la misma prueba.

## Completá la razón

Caso ficticio. M y N contestaron 40 preguntas. M acertó 30 y N, 28. En el entrenamiento de M estaban 10 de las 40: ahí M acertó las 10 y N, 6. El entrenamiento de N no se pudo revisar.

- Sin las 10, M acierta ____ de 30 y N, ____ de 30.
- Ahora va adelante ____, porque ____.
- De N todavía no sé ____.

> **Fuente:** los problemas son de [GSM8K](https://github.com/openai/grade-school-math), OpenAI, 2021, [licencia MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: traducción, recorte y búsqueda propia. Que ver la prueba antes infla el resultado, y que se detecta buscando textos iguales si el entrenamiento es público, está resumido de [NLP Evaluation in trouble](https://aclanthology.org/2023.findings-emnlp.722/), de Oscar Sainz y otros (2023), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), secciones 1 a 5. Cambios: resumen y ejemplos propios.
