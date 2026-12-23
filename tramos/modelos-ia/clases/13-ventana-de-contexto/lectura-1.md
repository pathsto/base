# Cada pedido lleva todo de nuevo

Caso ficticio. Alguien le escribe a un asistente de una bicicletería: «mi bici hace ruido al frenar». El asistente contesta. Después pregunta: «¿y cuánto cuesta?». Leída sola, esa pregunta no dice qué hay que arreglar.

El modelo del asistente recibe un texto y predice cómo sigue. No guarda la charla entre un pedido y el siguiente. La guarda el **programa de chat**, que arma cada pedido. Al texto que recibe el modelo se lo suele llamar *prompt*. En esta clase el programa hace siempre lo mismo: manda todos los mensajes anteriores, con sus respuestas, y al final la pregunta nueva.

```text
mi bici hace ruido al frenar revisá si las pastillas están gastadas y cuánto cuesta
```

Acá cada palabra es un token. Es una simplificación: los modelos grandes usan también pedazos de palabras. Las marcas que separan quién habla también ocupan tokens; en estas cuentas las dejamos afuera.

## Un caso resuelto

Un **turno** es una pregunta y su respuesta. Esta charla tiene tres. Los tokens son un dato inventado:

| Turno | Pregunta | Respuesta | Pedido que se manda |
| --- | --- | --- | --- |
| 1 | 20 | 50 | 20 |
| 2 | 10 | 40 | 20 + 50 + 10 = 80 |
| 3 | 15 | 30 | 80 + 40 + 15 = 135 |

Cada pedido suma lo que llevaba el anterior, la respuesta que volvió y la pregunta nueva.

De la misma tabla salen tres números distintos:

- **El último pedido:** 135. Es lo que el modelo recibe en el turno 3.
- **La suma de los pedidos:** 20 + 80 + 135 = 235. Es todo lo que se mandó en la charla, con lo repetido.
- **La charla completa:** 135 + 30 = 165. Es lo que quedó escrito, contando cada mensaje una sola vez.

## Para qué sirve cada uno

El último pedido dice si el texto entra en lo que el modelo puede mirar de una vez. Es el tema del próximo bloque.

La suma dice cuánto texto se le dio a leer en total. Crece rápido porque los mensajes viejos se mandan muchas veces. Se puede comprobar contando por mensaje: la primera pregunta va en los tres pedidos, su respuesta en dos, y así.

```text
20 × 3 + 50 × 2 + 10 × 2 + 40 × 1 + 15 × 1 = 235
```

Da lo mismo que sumar por pedido. Las preguntas nuevas, solas, son 45 tokens.

La suma cuenta tokens enviados, no segundos. Hay programas que guardan resultados de lo ya leído para no volver a calcularlos.

> **Fuente:** guardar resultados para no recalcularlos se explica en Dan Jurafsky y James H. Martin, [Speech and Language Processing, capítulo 7, sección 7.8](https://web.stanford.edu/~jurafsky/slp3/7.pdf), en inglés (*KV cache*). Solo enlace. La charla y las cuentas son propias.
