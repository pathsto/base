# Decir 99 no es acertar 99

Para usar el descuento hace falta saber qué tan seguido se acierta. Una idea es preguntárselo al modelo: que conteste y escriba un porcentaje de seguridad. A ese porcentaje le decimos ***confidence***: la seguridad que el modelo declara, escrita al lado de su respuesta. En los artículos aparece como *verbalized confidence*.

Ese porcentaje también es texto. El modelo lo escribe token por token, igual que la respuesta. Que coincida con sus aciertos hay que medirlo.

## Respuestas guardadas

Jonathan Beck publicó 7000 respuestas de cinco modelos, con el *prompt* que recibieron. Usamos las que figuran a nombre de **grok-4.5**, de julio de 2026: 500 problemas de aritmética con enunciado, de una colección pública llamada GSM8K. Se corrieron con la opción `reasoning_effort` en `low`. Esa opción regula cuánto texto genera el modelo antes de contestar; según el autor, `low` era la mínima que permitía. El *prompt*, traducido, era este:

```text
Resolvé el siguiente problema.
(acá va el problema)
Respondé exactamente con este formato y nada más:
Answer: <número>
Confidence: <entero>%
Confidence es la probabilidad, en porcentaje, de que tu respuesta sea correcta (0-100).
```

## Agrupar y comparar

Una sola respuesta no alcanza. Si dice 95 y falla, puede ser una de las 5 de cada 100 que se esperan. Por eso se juntan las que declararon algo parecido y se cuentan los aciertos.

| Declaró | Respuestas | Promedio declarado | Correctas | Acertó |
| --- | --- | --- | --- | --- |
| 100 | 245 | 100 | 243 | 99,2 % |
| 95 a 99 | 159 | 95 | 159 | 100 % |
| menos de 95 | 96 | 82,9 | 88 | 91,7 % |
| Todas | 500 | 95,1 | 490 | 98 % |

Se leen dos cosas distintas:

- **El nivel.** ¿Lo declarado se parece a lo acertado? En el último grupo declaró 82,9 en promedio y acertó 91,7 %: declaró **de menos**. Cuando los dos números coinciden, grupo por grupo, se dice que la *confidence* está **calibrada**.
- **El orden.** ¿Acierta más donde declara más? Acá, 8 de los 10 errores están en el grupo donde declaró menos de 95. Aunque el nivel no coincida, el orden puede servir para decidir qué revisar.

En 2024, Xiong y otros encontraron lo contrario en los modelos que probaron: tendían a declarar **de más**. No hay una corrección que valga para todos. En la práctica vas a medir otro modelo con los mismos 500 problemas. No es una competencia entre los dos: no se corrieron con la misma configuración, así que la diferencia no dice cuál es mejor.

Estos números valen para este modelo, este *prompt*, estos problemas y una respuesta por problema. Además, GSM8K es pública desde 2021: el modelo pudo haber visto algunos de estos problemas al entrenarse, y eso subiría los aciertos.

Tampoco se puede confirmar qué modelo respondió. El archivo guarda el nombre que se pidió, no el que informó el servicio ni una versión más precisa. Lo que sí podés volver a contar son los aciertos y los porcentajes de esas respuestas guardadas.

## Qué no explica esta clase

Vimos dos piezas: mezclar frases ciertas y premiar al que adivina. No son las únicas. Una respuesta falsa también puede salir porque:

- el texto de entrenamiento traía el dato mal, o el dato cambió después;
- lo que se pegó en el *prompt* trae el error;
- se ajustó el modelo con respuestas que gustaban y no eran ciertas;
- el sorteo eligió una opción poco probable.

La respuesta sola no dice cuál fue. Para cada causa hay que buscar una prueba que daría otro resultado si la causa fuera otra.

## Decidí

Un asistente ficticio contestó 100 preguntas. En 40 declaró 90 y acertó 34. En las otras 60 declaró 80 y acertó 36. Un error descuenta 3. ¿Qué grupo dejarías contestar? ¿Declara de más o de menos? Guardalo para el chequeo.

## Para llevarte

- Un modelo entrenado solo con frases ciertas puede armar frases falsas. Las cuentas no dicen cuál es cuál; hace falta un criterio de afuera.
- Si un error no descuenta nada, adivinar nunca da menos que «no sé». Con descuento, depende de cuán seguido se acierta.
- La *confidence* es texto. Se la compara con los aciertos, por grupos y para cada modelo.
- Mezclar y adivinar explican una parte. Ante una respuesta falsa, buscá más de una causa y una prueba que las separe.

> **Fuentes:** las respuestas salen de [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), de Jonathan Beck, en inglés, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE). Cambios: traducción del *prompt*, selección de un modelo y agrupación propia. Los problemas son de [GSM8K](https://github.com/openai/grade-school-math), de Karl Cobbe y otros, OpenAI, MIT. Que los modelos probados declaraban de más sale de Xiong y otros, [Can LLMs Express Their Uncertainty?](https://arxiv.org/abs/2306.13063), en inglés. Solo enlace y paráfrasis. El asistente de «Decidí» es propio.
