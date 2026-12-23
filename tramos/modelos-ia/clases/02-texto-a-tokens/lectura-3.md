# Usar las uniones con otro texto

Hay dos momentos que conviene no mezclar.

- **Aprender las uniones.** Se cuenta en un texto de muestra y se guarda la lista de uniones, en orden.
- **Tokenizar.** Llega un texto cualquiera. Se parte en caracteres y se aplican esas uniones, en el mismo orden. **No se cuenta nada en el texto nuevo.**

Con `banana bandana` aprendiste `a`+`n`, `b`+`an` y `an`+`a`. Mirá qué pasa con `cabana`, que no estaba:

| Unión | Cómo queda |
| --- | --- |
| al empezar | `c a b a n a` |
| `a`+`n` | `c a b an a` |
| `b`+`an` | `c a ban a` |
| `an`+`a` | `c a ban a`, sin cambios: ya no hay un `an` suelto |

Son 4 tokens. El orden importa: si `an`+`a` fuera antes que `b`+`an`, quedaría `c a b ana`.

Lo que las uniones no conocen queda suelto. `¡Ñu!` sigue siendo `¡ Ñ u !`. En nuestro programa, un carácter nunca visto es su propio token. Con la tabla de la apertura, en cambio, `caos` y `taco` no se podían escribir: faltaban la `s` y la `t`. `coco` sí, y de una sola manera: `15 15`.

## Por qué vuelve el texto

Unir solo pega dos vecinos. No borra, no cambia el orden y no agrega. Entonces, después de cada unión, pegar todos los pedazos da el mismo texto que antes. Vale al empezar, con los caracteres sueltos, y sigue valiendo en cada paso. Por eso la vuelta funciona con cualquier texto: espacios repetidos, tildes o signos.

Eso no dice que los pedazos sean *buenos*. Un programa que no une nada también devuelve el texto.

## Lo que recibe el modelo

Cada token distinto tiene un número en una tabla. Al modelo le llega la lista de números. El número 412 puede ser `error`, y nada en ese 412 dice que adentro hay tres `r`. Es lo que pasó en la apertura: el mensaje era `cacao cocoa`, y las cuatro `c` aparecieron recién con la tabla.

Por eso contar letras puede salirle mal a un modelo aunque la pregunta parezca fácil. Puede acertar si en sus ejemplos había datos sobre esa palabra, o si la palabra le llega partida en letras. Que acierte una vez no muestra que las haya contado.

## La misma frase en dos idiomas

Una frase puede ocupar más tokens que su traducción. Un grupo midió varios tokenizers en 2023 y encontró casos en que el mismo texto ocupaba hasta 15 veces más en un idioma que en otro. Importa: hay servicios que cobran por token, y la cantidad de texto que un modelo puede mirar de una vez también se mide en tokens.

¿De dónde sale la diferencia? Una parte puede venir de la muestra: las uniones ahorran donde hay pares que se repetían **en ella**. Otra puede venir del texto mismo: una traducción puede tener más caracteres, y cada carácter puede ocupar más bytes. En ese trabajo, contar caracteres o bytes, sin ninguna unión, también daba diferencias de más de 4 veces entre algunos idiomas.

Antes de culpar al idioma, compará los largos y preguntá con qué texto se armaron las uniones. En la práctica vas a usar dos frases del mismo largo, para que cambie solo la muestra.

## Decidí antes de probar

Caso ficticio. Un tokenizer aprendió sus uniones con recetas de cocina en castellano. Llegan dos mensajes en castellano, con la misma cantidad de letras: uno pide una receta y el otro habla de un partido de fútbol. ¿Cuál esperás que ocupe menos tokens? ¿Qué resultado te haría cambiar de idea? Guardá tu decisión para la práctica.

## Para llevarte

- Un token es un pedazo de texto que se trata como una unidad: un carácter suelto, o varios que se unieron porque se repetían en la muestra. Puede coincidir con una palabra o no.
- Primero se aprenden las uniones. Después se aplican, en orden, a cualquier texto.
- Pegar los tokens devuelve el texto, porque unir no borra ni cambia nada.
- Una cantidad de tokens depende del texto y también de la muestra con que se armaron las uniones.

> **Fuente:** aprender las uniones y aplicarlas después adapta la sección 3.2 de [Sennrich, Haddow y Birch](https://aclanthology.org/P16-1162/), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y ejemplos propios. La medición de 2023 y el cobro por token se cuentan con palabras propias a partir del resumen y la introducción de [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425), de Aleksandar Petrov y colegas, en inglés. Solo enlace. El número 412 es inventado.
