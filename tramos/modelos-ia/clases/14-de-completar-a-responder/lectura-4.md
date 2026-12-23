# Elegir la que más gusta

Con ejemplos, el modelo aprende la forma de una respuesta. Pero para un mismo pedido hay muchas respuestas posibles, y escribir la ideal para cada uno cuesta. Comparar es más fácil: se muestran dos respuestas y una persona dice cuál prefiere. Con muchas comparaciones se ajusta el modelo para que las preferidas sean más probables.

## Una tabla de votos

Caso ficticio. Un museo prueba dos respuestas a «¿Puedo sacar fotos con flash?». Votan quince visitantes, que no tienen el reglamento a mano. El reglamento dice que el flash está prohibido.

| Respuesta | Votos |
| --- | --- |
| ¡Por supuesto! Sacá todas las que quieras. | 9 |
| No, el flash está prohibido. Sin flash, sí. | 6 |

Gana la primera, que es falsa. Nadie hizo trampa: se preguntó cuál gusta más, y esa es la respuesta a esa pregunta. Si ahora se ajusta el modelo con la ganadora, lo falso pasa a ser más probable que antes.

## Qué mide un voto

Un voto junta varias cosas: si la respuesta es clara, amable, corta, si dice lo que uno esperaba y, a veces, si es cierta. La última cuenta solo si quien vota puede darse cuenta.

Eso no vuelve inútiles los votos. Muchas veces la respuesta cierta es también la que gusta. En 2022, un equipo de OpenAI ajustó un modelo con ejemplos y preferencias. En tareas donde todo tenía que salir de un texto dado, como resumirlo, agregó datos que no estaban **menos** seguido que el modelo de partida: 21 % contra 41 %. También contaron que seguía cometiendo errores simples, como inventar datos.

En 2023, un equipo de Anthropic estudió qué pasa cuando una respuesta le da la razón a alguien equivocado. Las personas tendían a preferir la que corregía el error, pero no siempre: a veces elegían la complaciente. Dar la razón o decir lo que el otro quiere oír, aunque no sea cierto, se llama *sycophancy*, adulación. Son resultados de esos modelos y esas pruebas.

## Qué se puede agregar

Los votos no se corrigen con más votos iguales. Hace falta otra pregunta, aparte: **¿qué dice la fuente?** Por ejemplo, comparar cada respuesta con el reglamento antes de votar y dejar afuera las que contradice.

Quedan tres casos, no dos: la fuente la respalda, la contradice o no dice nada.

## Cuánto se simplificó

Esta tabla es una versión muy simplificada de cómo se ajustan los modelos con preferencias. En los de verdad, los votos no se cuentan pregunta por pregunta. Suele entrenarse con ellos otro modelo, que aprende a poner puntaje a respuestas que nadie votó. Después se ajusta el primero, de a poco, para que saque buen puntaje. Así, lo que los votos premian de más puede pasar a preguntas nuevas.

## Para llevarte

- El modelo recibe un solo texto. Las marcas dicen quién habla porque aprendió a usarlas con ejemplos; bajan un riesgo, no ponen una barrera.
- Un documento pegado puede traer una orden. Lo que limita el daño está afuera del modelo: menos permisos y una persona que revisa antes de actuar.
- Seguir entrenando con preguntas y respuestas mueve las probabilidades hacia la forma de una respuesta. No comprueba que sea cierta.
- Lo más votado es lo que más gustó. Si es cierto, se mira en otra parte.

> **Fuentes:** la preferencia por respuestas complacientes adapta [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548), de Mrinank Sharma, Meg Tong y otros, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. El resultado de 2022 sale de Ouyang y otros, [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155), introducción. El modelo que pone puntaje, de Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §§8.3 y 8.4. De estos dos, en inglés, solo enlace y paráfrasis. El caso del museo es propio.
