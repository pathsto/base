# Desafío 1 · Armar un modelo que cuenta y predecir qué va a escribir

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Usa clases para profundizar en todo el desafío:** la 1, la 2, la 3 y la 4. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Vas a armar a mano un modelo que inventa nombres de robots: partís siete nombres en tokens, contás los pares y predecís qué nombres escribe. Después agregás un solo nombre para que cambie lo que escribe. Lo validás con un agente o con la página para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 1 a 4 y una calculadora. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hace falta programar, instalar nada ni tener una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre un paso y otro, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un juego inventa nombres de robots con un modelo que aprendió de esta lista, en este orden:

```text
kamika
lulu
tul
mikami
mika
tumika
luk
```

**Los tokens.** No son palabras ni letras sueltas: salen de unir pares, como en la clase 2.

1. Cada nombre empieza partido en letras.
2. Los pares de vecinos se cuentan **adentro de cada nombre**. La última letra de uno no es vecina de la primera del siguiente.
3. Se une el par con más cuentas, en todos los nombres. Si hay empate, gana el que aparece primero leyendo la lista en orden.
4. Se cuenta de nuevo y se repite. Son **tres uniones** en total.

**La tabla.** Cuenta qué token sigue a cada uno, como en la clase 3, con dos detalles:

- Cada nombre termina con su propio `<fin>`. Después de `<fin>` no se cuenta nada.
- En cada fila, las opciones van en el orden en que aparecieron por primera vez leyendo la lista.

**La escritura.** El modelo recibe el primer token y sigue hasta que sale `<fin>` o hasta tener **6 tokens**, contando el primero. `<fin>` no se cuenta. Las dos reglas son las de la clase 4:

- **La más probable.** En un empate, va la primera de la fila.
- **El sorteo.** Cada elección gasta un número, aunque la fila tenga una sola opción. Sale la primera opción cuya suma acumulada sea **mayor** que el número.

## Qué tenés que hacer

1. **Partir en tokens.** Hacé las tres uniones y escribí cómo queda cada nombre. Después, con esas mismas uniones y sin contar de nuevo, partí un nombre que no está en la lista: `lukamikat`.
2. **Armar la tabla.** Una fila por token, con las cuentas y las proporciones. Fila que no exista, no la inventes.
3. **Predecir.** Escribí los nombres que salen, con el recorrido token por token:

   | Empieza por | Regla | Números |
   | --- | --- | --- |
   | `t` | la más probable | |
   | `t` | sorteo, temperatura 1 | 0,95 · 0,65 · 0,75 · 0,10 |
   | `t` | sorteo, temperatura 1/2 | 0,95 · 0,65 · 0,75 · 0,10 |
   | `l` | sorteo, temperatura 1 | 0,74 · 0,39 · 0,75 · 0,90 · 0,50 |
   | `l` | sorteo, temperatura 1/2 | 0,74 · 0,39 · 0,75 · 0,90 · 0,50 |

   Si el nombre termina antes, los números que sobran no se usan.
4. **Cambiar lo que escribe.** Agregá **un solo nombre** al final de la lista para que, empezando por `t` y eligiendo siempre la más probable, el modelo escriba `tumika` y termine ahí. El nombre tiene hasta 12 letras y puede repetir uno de la lista. Las tres uniones **quedan como están**: no se vuelven a aprender.

## Qué tenés que lograr

1. **Los tokens están bien.** Las tres uniones, en orden, los siete nombres partidos y `lukamikat`.
2. **La tabla está bien.** Todas las filas, con sus cuentas y proporciones, y cada fila suma 1.
3. **Las cinco predicciones salen de la tabla.** Cada paso muestra la fila, las sumas acumuladas si hay sorteo y lo que sale.
4. **Tu nombre cambia lo que escribe el modelo.** Con las filas nuevas a la vista, desde `t` sale `tumika` y `<fin>`.

## Qué entregás

Un solo texto con cuatro partes, una por paso. Escribí las cuentas y no solo los resultados. Las proporciones van como fracción o con 3 decimales. Por ejemplo, así se escribe una fila inventada y un paso del sorteo:

```text
pa: ro 2, <fin> 1 → 2/3 y 1/3
estoy en pa, número 0,70 → sumas 0,667 y 1 → sale <fin>
```

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá el tuyo, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto de tu trabajo. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar todo.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o aprobar de más. No le creas sin mirar:

- Pedile la fila y la cuenta en la que se apoya. Hacelo también cuando diga «logrado».
- **Las uniones y las cuentas** las comprobás marcando cada par en la lista de nombres.
- **Lo que sale en cada paso** lo comprobás con las sumas acumuladas de esa fila.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados de los tres primeros pasos y la manera de comprobar tu nombre. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **todos los objetivos quedan en «logrado»** y comprobaste un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés qué par unir.** Hacé una lista con todos los pares y una rayita por cada aparición. Volvé a la [lectura 1 de la clase 2](../../clases/02-texto-a-tokens/lectura-1.md).
- **La tabla no cierra.** El total de todas las cuentas tiene que ser igual a la cantidad de tokens que quedaron en los siete nombres. Volvé a la [lectura 1 de la clase 3](../../clases/03-contar-para-predecir/lectura-1.md).
- **El número cae justo en un borde.** «Mayor» no es «mayor o igual». Volvé a la [lectura 2 de la clase 4](../../clases/04-elegir-el-proximo-token/lectura-2.md).
- **Las proporciones con temperatura 1/2 no suman 1.** Falta volver a dividir. Volvé a la [lectura 3 de la clase 4](../../clases/04-elegir-el-proximo-token/lectura-3.md).
- **No encontrás el nombre del paso 4.** Mirá qué fila decide el tercer token y cuánto le falta a la opción que querés. Partí en tokens cada nombre que pruebes antes de contar.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los nombres y los números son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
