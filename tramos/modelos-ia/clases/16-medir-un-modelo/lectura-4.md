# Leer la ficha de un modelo

Muchos modelos se publican con una **ficha** (*model card*): un documento que cuenta qué es el modelo, para qué lo pensaron, cómo lo midieron y dónde puede fallar. La escribe casi siempre quien hizo el modelo. Leerla bien es separar qué afirma de con qué lo respalda.

## Cuatro columnas

| Columna | Qué va |
| --- | --- |
| **Qué afirma** | Una frase de la ficha, corta y sin cambiarle el sentido |
| **Con qué prueba** | El dato que la respalda **en la misma ficha**, o «no trae» |
| **De qué fecha** | La del modelo o de la versión, y el día en que la leíste |
| **Qué no dice** | Lo que haría falta para repetir o comparar la medida |

«No trae» no quiere decir que la afirmación sea falsa ni que alguien esconda algo. La prueba puede estar en otro documento. Se anota y se sigue.

## Un ejemplo resuelto

Hagámoslo con lo que publicaron los autores de los dos modelos de esta clase, en la página de GSM8K:

| Qué afirma | Con qué prueba | De qué fecha | Qué no dice |
| --- | --- | --- | --- |
| Hay soluciones de cuatro modelos para cada problema de prueba | El archivo con las respuestas: lo abrimos y están las 1319 de cada uno | Publicado en octubre de 2021; página leída el 23 de diciembre de 2026 | Un número de versión de cada modelo |
| Cerca del 1 % de las respuestas tiene fallas de la calculadora que usaban | No trae la cuenta. Avisa que se corrigió el código, pero no se rehicieron las respuestas | La misma | Cuáles son las respuestas afectadas |

La primera afirmación se puede comprobar. La segunda es una advertencia útil, y hay que creerla o ir a buscar más.

## Tres preguntas para una tabla de resultados

1. **¿Sobre cuántos casos?** En una prueba de 30 preguntas, una sola vale más de 3 puntos.
2. **¿Contra qué se compara?** Una tabla que solo trae modelos de la misma familia no los compara con una referencia simple ni con otros.
3. **¿Buscaron casos repetidos?** Si la ficha no lo dice, anotá «no lo dice».

Las fichas cambian. Guardá la fecha y, si la página lo permite, el enlace a esa versión.

## Para llevarte

- Un porcentaje se lee al lado de una referencia simple, de la cantidad de casos y de los resultados por grupo.
- Buscá los casos que ya estaban en el entrenamiento y sacalos para todos los modelos. No encontrarlos en el texto que pudiste revisar no prueba que nunca los hayan visto.
- Sortear los mismos casos con repetición muestra cuánto depende la ventaja de cuáles tocaron. No agrega casos ni habla de los de otro tipo.
- De una ficha, anotá qué afirma, con qué prueba y de qué fecha es.

> **Fuente:** la idea de acompañar cada modelo con una ficha que diga para qué sirve y cómo se midió por grupos es de Margaret Mitchell y otros, [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) (2019), en inglés, contada con palabras propias. Solo enlace. El ejemplo sale del [README de GSM8K](https://github.com/openai/grade-school-math), OpenAI, [licencia MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: resumen y traducción. Las cuatro columnas son propias.
