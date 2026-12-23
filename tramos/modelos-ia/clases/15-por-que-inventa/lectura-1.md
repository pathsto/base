# Dos frases ciertas y una falsa

Un modelo de lenguaje puede escribir, con total fluidez, algo que no es cierto. Se lo suele llamar **alucinación** (*hallucination*). Acá decimos que inventa: da una respuesta falsa con la misma forma que una cierta.

Una explicación tentadora es que leyó algo falso. A veces pasa. Pero también inventa un modelo que leyó solo frases ciertas, y eso se puede seguir a mano.

## Un taller

Caso ficticio. Este es todo el texto de entrenamiento. Cada palabra es un token; es una simplificación, porque los modelos grandes usan pedazos más chicos.

```text
Ana repara la radio <fin>
Bruno repara la lámpara <fin>
```

Las dos frases son ciertas. Usamos el modelo más chico, la **tabla de pares**: cuenta qué token vino después de cada uno y, para seguir, mira solo el último. Sumamos una fila `<inicio>`, que cuenta con qué palabra empieza cada frase.

| Actual | Siguiente y cuántas veces |
| --- | --- |
| `<inicio>` | `Ana` 1, `Bruno` 1 |
| `Ana` | `repara` 1 |
| `Bruno` | `repara` 1 |
| `repara` | `la` 2 |
| `la` | `radio` 1, `lámpara` 1 |
| `radio` | `<fin>` 1 |
| `lámpara` | `<fin>` 1 |

## Todas las frases que pueden salir

Seguimos cada camino desde `<inicio>` hasta `<fin>`. Para saber cada cuánto sale una frase, se multiplican las proporciones del camino. La mitad de las veces empieza con `Ana`; de esas, la mitad termina en `radio`. La mitad de la mitad es 1/2 × 1/2 = 1/4. Las demás filas tienen una sola opción y multiplican por 1.

Para decir cuáles son ciertas hace falta un **criterio de afuera**. Acá es el cuaderno del taller, que está completo: Ana repara radios y lámparas; Bruno, solo lámparas.

| Frase | Cada cuánto | ¿Está en el texto? | Según el cuaderno |
| --- | --- | --- | --- |
| Ana repara la radio | 1/4 | sí | cierta |
| Ana repara la lámpara | 1/4 | no | cierta |
| Bruno repara la radio | 1/4 | no | **falsa** |
| Bruno repara la lámpara | 1/4 | sí | cierta |

## Qué pasó en la fila `la`

Cuando el modelo llega a `la`, ya no le queda nada de quién reparaba. La fila junta lo que vino después de `la` en todas las frases. De esa mezcla salen dos frases nuevas: una es cierta y la otra, falsa.

Las dos tienen la misma proporción, 1/4. En las cuentas no hay nada que las distinga. El cuaderno las distingue, pero el modelo no recibió el cuaderno: recibió dos ejemplos ciertos, sin ninguna marca de qué queda afuera.

Hay algo más. Cada fila reparte un total de 1 entre lo que vio. Si nadie escribió «no sé» en el texto, esa salida no existe: algo de la fila tiene que salir.

## ¿Y un modelo grande?

Un modelo grande mira mucho más que la última palabra, así que no se equivoca por esta misma mezcla. Pero comparte el problema de fondo: les da una probabilidad a frases que nunca vio, y el texto no trae una lista de las falsas.

Se nota sobre todo con datos que no siguen un patrón, como la fecha de un cumpleaños. Ningún otro cumpleaños ayuda a deducirla. En 2025, Kalai y otros mostraron, con supuestos que detallan, que un modelo ajustado a un texto sin errores igual genera errores, y que con esos datos sueltos importa cuántos aparecen una sola vez. También aclaran que un modelo que solo repite su texto no comete ese error. Lo que pierde es todo lo demás.

## Antes de seguir

Si a este texto le agregamos otra frase cierta, ¿desaparece la falsa? Anotá qué esperás. Lo vas a probar en la práctica.

> **Fuente:** que un modelo puede generar errores aunque su texto no los tenga, los datos sin patrón y el modelo que solo repite adaptan [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664), de Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala y Edwin Zhang, §§1.1 y 3, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. El taller y las tablas son propios.
