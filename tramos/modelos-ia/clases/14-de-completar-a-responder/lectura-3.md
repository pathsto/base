# Seguir entrenando con respuestas

Un modelo entrenado solo para continuar texto puede recibir una pregunta y escribir otra pregunta. No está roto: en su texto, eso venía después. Para que conteste se lo sigue entrenando con ejemplos de pedido y respuesta. Eso se llama ***instruction tuning***, y es un caso de ***fine-tuning***: entrenar un poco más, con datos nuevos, un modelo que ya estaba entrenado.

Se ve bien con el modelo más chico, la **tabla de pares**. Cuenta qué token vino después de cada uno, y para seguir un texto mira **solo el último token**.

## Antes

En una biblioteca hay un cuaderno donde la gente anota preguntas, una detrás de otra. Es inventado:

```text
¿dónde está el mapa ? ¿dónde está el libro ? ¿dónde está el mapa ? ¿dónde está el mapa ? <fin>
```

Después de `?` vino tres veces `¿dónde` y una vez `<fin>`. Si elegimos siempre el más probable, después de una pregunta sale otra pregunta. No hay ni una respuesta en el cuaderno.

## Los ejemplos

Ahora sumamos a **la misma tabla** textos como estos, cada uno por separado:

```text
<persona> ¿dónde está el mapa ? <asistente> arriba <fin>
<persona> ¿dónde está el libro ? <asistente> abajo <fin>
```

Cada ejemplo agrega un `<asistente>` a la fila `?`. Si hay empate, la regla elige el que está primero en la fila.

| Fila `?` | `¿dónde` | `<fin>` | `<asistente>` | Más probable |
| --- | --- | --- | --- | --- |
| antes | 3 | 1 | 0 | `¿dónde` |
| con 2 ejemplos | 3 | 1 | 2 | `¿dónde` |
| con 3 ejemplos | 3 | 1 | 3 | `¿dónde`, por el empate |
| con 5 ejemplos | 3 | 1 | 5 | `<asistente>` |

Con 2 y con 3 ejemplos la tabla ya cambió, pero la salida no. Con 5, la proporción de `<asistente>` es 5 de 9, o 0,556, y el modelo contesta. Las preguntas del cuaderno siguen ahí: por sorteo, 3 de cada 9 veces, en promedio, vuelve a salir una pregunta.

## Qué cambia y qué no

- **Suman cuentas** las filas de los tokens que tienen algo detrás en los ejemplos. Sus proporciones pueden moverse o quedar igual.
- **No cambian** las demás filas.
- **No cambia cómo funciona:** el modelo sigue mirando el último token y completando.

Lo que se aprendió es que después de `?` viene la forma de una respuesta. Si la respuesta corresponde a la pregunta es otra cosa.

## Completá la otra fila

Los 5 ejemplos son tres del mapa, que está arriba, y dos del libro, que está abajo. Hacé la fila `<asistente>`. Después decí qué contesta la tabla, con la regla del más probable, si le preguntan por el mapa y si le preguntan por el libro. Guardalo para el chequeo.

## En un modelo grande

La idea es la misma, con tres diferencias. No suma cuentas: parte de los números que ya tenía y los vuelve a mover para que las respuestas de los ejemplos le resulten menos sorprendentes. Suele medir el error solo en la parte de la respuesta. Y no mira un solo token sino todo lo que le entra, así que la respuesta sí puede depender de la pregunta. Eso no asegura que sea cierta.

> **Fuentes:** qué es seguir entrenando y que se cambian los parámetros adaptan [LLMs: Fine-tuning, distillation, and prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning), de Google for Developers, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. La pregunta que se contesta con otra pregunta y el error medido solo en la respuesta se cuentan con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), borrador del 19 de agosto de 2026, §8.1, en inglés. Solo enlace. El cuaderno y las tablas son propios.
