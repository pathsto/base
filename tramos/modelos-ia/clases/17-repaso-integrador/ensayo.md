# El ensayo del oral

**Ayuda permitida: sin ayuda.** Podés usar papel, calculadora y la tabla de sorpresas de la clase 5. No leas «El caso» hasta tener el reloj listo. Es ficticio.

Es un ensayo. Te muestra dónde te trabás y no vale como oral del tramo, aunque lo hagas con otra persona. Tampoco incluye los desafíos ni las preguntas de otros dos tramos. Para esas, otro día, elegí una pregunta de la autoevaluación final de dos tramos que ya cursaste y contestala en voz alta.

## Preparar (5 min)

Elegí cómo lo vas a hacer:

- **Con otra persona.** Abran esta página los dos. No bajes vos hasta el final: ahí está el resultado del cambio. La otra persona mira el reloj, te lee ese resultado recién cuando dijiste tu predicción y te hace una de las repreguntas. No hace falta que sepa del tema.
- **Sin otra persona.** Hablá en voz alta igual, como si se lo explicaras a alguien. No lo escribas antes. Si podés, grabate para comparar después, y borrá la grabación al terminar. Al final contestá una repregunta.
- **Si no hablás o ahora no podés hacerlo en voz alta.** Elegí una de las dos de arriba y hacelo como te comunicás siempre: en señas, con una aplicación que lea lo que escribís o escribiendo de corrido. Si tu forma lleva más tiempo, seguí hasta terminar y anotá cuánto usaste.

Este reparto del tiempo es nuestro. Quien tome tu oral puede usar otro.

| Minutos | Qué hacés |
| --- | --- |
| 0 a 4 | Punto 1: predecís |
| 4 a 8 | Punto 2: medís |
| 8 a 13 | Punto 3: proponés causas y prueba |
| 13 a 17 | Punto 4: predecís el cambio y mirás el resultado |
| 17 a 20 | Punto 5 y una repregunta |

## El caso (20 min)

Poné el reloj y recién ahí leé.

Un taller de tejido entrena un modelo de pares con las instrucciones de un borde elástico. En ese punto van **siempre dos derechos y dos revés, nunca tres iguales seguidos**. Este es todo el texto:

```text
derecho derecho revés revés derecho derecho revés revés <fin>
```

| Actual | `derecho` | `revés` | `<fin>` |
| --- | --- | --- | --- |
| `derecho` | 2 | 2 | 0 |
| `revés` | 1 | 2 | 1 |

Si hay empate, gana la opción que está primero. Se corta a las 8 palabras, contando la primera.

1. Decí las probabilidades de cada fila. Empezá en `derecho` y elegí siempre la más probable: ¿qué escribe?
2. Un tejido que el modelo no vio dice `derecho derecho revés revés <fin>`. Calculá la sorpresa promedio desde el primer `derecho`: son cuatro predicciones.
3. Sorteando, el modelo escribió `derecho derecho derecho revés`. Decí una causa probable y otra que explicaría lo mismo. Decí una prueba y qué esperás con cada una.
4. Se agrega al entrenamiento otra línea: `revés revés <fin>`. Predecí qué le pasa a la probabilidad de `<fin>` después de `revés`, si cambia la fila de `derecho` y si el punto 2 mejora o empeora. Recién ahí mirá el resultado, al final de la página.
5. Contá una decisión de tu proyecto y qué te haría cambiarla. Si no lo empezaste, decí qué texto usarías y qué parte dejarías sin mostrarle.

**Repreguntas, para elegir una.** Si estás sin otra persona, elegí con un dado: 1 o 2, la primera; 3 o 4, la segunda; 5 o 6, la tercera. «¿Una sorpresa más baja quiere decir que el tejido está bien?». «¿Por qué una tabla de pares no puede contar hasta dos?». «Acertaste la predicción. ¿Qué prueba eso?».

Si te trabás más de un minuto, anotá dónde y pasá al siguiente. A los 20 minutos pará, salvo que tu forma lleve más tiempo. Lo que quedó sin hacer también es un resultado.

## Anotar y comparar (15 min)

1. Sin corregir nada, escribí en una línea qué dijiste en cada punto y dónde te trabaste. Al lado, tu seguridad de 1 a 5.
2. Pegá esas líneas en el sitio y recién después abrí la solución. Al lado de cada renglón de su lista, copiá la frase que dijiste. Si no hay frase, ese punto falta.

## El resultado del cambio

No lo leas antes de decir tu predicción. La fila `revés` queda en `derecho` 1, `revés` 3 y `<fin>` 2. `<fin>` después de `revés` pasa de 1/4 a 2/6, 0.333. La fila de `derecho` no cambia. El promedio del punto 2 baja de 1.25 a cerca de 1.15 bits.

El caso y el reparto del tiempo son propios. Lo que pide el oral sale del [plan del tramo](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/tramo.json).
