# Desafío 1 · Comunicar un hallazgo técnico que otra persona pueda reproducir

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Los pasos para Bettina, el control y que sirvan para las dos copias usan las clases 2 y 4, para profundizar: podés saltearlos. Entregá de dónde sale cada regla, el resultado con lo que no demuestra y la nota para Oscar, y validá con «esencial».

Recibís un registro, un pedazo de manual en inglés y una frase que nadie comprobó. Escribís un informe que otra persona pueda seguir sin preguntarte nada y una nota corta para quien decide. Después validás tu trabajo con un agente, que hace de lector nuevo, o con los casos para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y un diccionario para palabras sueltas en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. Sin cuenta y sin instalar nada.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un taller de cerámica tiene un horno que comparten varias personas. Nidia, que va los martes, escribió en el grupo: «La mitad de las cocciones se corta».

El horno guarda un registro. Esta es la copia `cocciones.csv`, hecha el domingo 22 de noviembre de 2026 a las 20:00:

| Fila | Cocción | Día | Inicio | Programa | Estado |
|---|---|---|---|---|---|
| 1 | 301 | Lunes 16 | 09:10 | P2 | END |
| 2 | 302 | Lunes 16 | 18:30 | P1 | STOP |
| 3 | 302 | Lunes 16 | 19:05 | P1 | END |
| 4 | 303 | Martes 17 | 08:20 | P2 | END |
| 5 | 304 | Martes 17 | 20:15 | P3 | STOP |
| 6 | 305 | Miércoles 18 | 10:00 | T0 | STOP |
| 7 | 306 | Miércoles 18 | 19:40 | P1 | STOP |
| 8 | 306 | Miércoles 18 | 20:10 | P1 | STOP |
| 9 | 306 | Miércoles 18 | 20:50 | P1 | END |
| 10 | 307 | Jueves 19 | 09:30 | P2 | END |
| 11 | 308 | Viernes 20 | 18:00 | P3 | STOP |
| 12 | 308 | Viernes 20 | 18:45 | P3 | STOP |
| 13 | 309 | Sábado 21 | 11:00 | P1 | END |
| 14 | 310 | Sábado 21 | 17:20 | P2 | STOP |
| 15 | 311 | Domingo 22 | 10:15 | P1 | END |
| 16 | 312 | Domingo 22 | 19:30 | P2 | |

El manual dice:

> **Status.** `END`: the firing reached the end of its program. `STOP`: the firing was interrupted before that, for any reason. While a firing is running, the status is empty.
>
> **Power cuts.** When the power comes back, the kiln continues the firing, unless the door was opened. When it continues, the log adds a new row with the same firing number.
>
> **Programs.** `P1`, `P2` and `P3` fire pieces. `T0` is a service test, run with no pieces inside.
>
> **Start.** Start times are rounded to the nearest five minutes.

*Kiln* es el horno para cerámica; *firing*, cada cocción, y *power cut*, corte de luz.

**La pregunta:** ¿cuántas cocciones de piezas quedaron sin terminar, y sobre cuántas?

**Quién va a repetir la cuenta.** Bettina, que coordina otro taller. Usa planillas todas las semanas. Nunca vio este registro, no va a tener el manual y no puede preguntarte.

**Quién decide.** Oscar, que administra el taller. Tiene hasta el martes 24 a las 12 para pedir la visita de un técnico. No va a leer el informe.

**Hay otra copia.** La semana siguiente, Bettina va a seguir los mismos pasos con otra copia del registro. Tiene otras filas y puede traer combinaciones que en esta no aparecen. El manual es el mismo. Escribí pasos que sirvan para las dos. Si un control nombra una cantidad de filas, para la otra copia se cambia ese número y nada más.

## Qué tenés que lograr

1. **Tus reglas salen del manual.** Qué cuenta como una cocción de piezas, cuándo quedó sin terminar y qué se hace con cada fila rara coinciden con lo que dice el manual.
2. **Bettina llega sola.** Quien sigue tus pasos al pie de la letra llega a un solo resultado, con las dos copias, sin adivinar nada.
3. **El resultado se puede comprobar y no dice de más.** Trae la cantidad, el total y los números de cocción. Ningún paso lo adelanta. Decís qué no demuestra.
4. **La nota para Oscar cuenta lo mismo.** Puede decidir con ella, no contradice el informe y no le falta el límite que podría hacerlo decidir otra cosa.

## Qué entregás

Un solo texto con tres partes:

- **El informe para Bettina:** qué se verifica, material, pasos, resultado y qué no demuestra. El resultado va separado, para que ella pueda contar sin verlo.
- **De dónde sale cada regla:** la frase del manual, copiada en inglés, y qué decidiste con ella. Esta parte no la recibe Bettina.
- **La nota para Oscar,** de hasta cuatro frases.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** trae la otra copia del registro.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá las tres partes, sin datos personales.
3. El agente hace de Bettina: sigue tus pasos con las dos copias y te dice dónde se trabó y a qué llegó. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial). Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo.

**El agente puede equivocarse**, también cuando suena seguro. Puede contar mal, completar por su cuenta algo que tus pasos no dicen o aprobar de más. No le creas sin mirar:

- Pedile, para la cocción de la que habla, **qué palabras tuyas siguió**. Buscalas en tu texto. Si no están, las agregó él.
- Contá vos esa cocción con la tabla y con la frase del manual.
- Si dice que un paso tiene dos lecturas, pedile a qué número llega con cada una. Si las dos dan las mismas cocciones en las dos copias, no hace falta corregirlo.
- Hacelo también cuando diga «logrado».
- Si no coincide con lo que comprobaste, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae la otra copia del registro, a qué número lleva cada error frecuente y un informe posible. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste, para cada uno, la frase o la cocción que lo muestra. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. No cuentan el estilo ni el largo. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés qué contar.** Buscá dos filas con el mismo número de cocción y leé *Power cuts*. ¿Son dos cocciones o una? Volvé a la [lectura 2 de la clase 1](../../clases/01-leer-documentacion/lectura-2.md).
- **Tu resultado da la mitad, como dice Nidia.** Fijate si contaste filas o cocciones, y qué hiciste con las que siguieron después del corte.
- **No imaginás qué puede traer la otra copia.** Tomá dos frases del manual y juntalas: ¿puede pasar lo que dice una y también lo que dice la otra en una misma cocción?
- **Un paso te parece claro y el agente se traba.** Preguntate cómo se ve en la tabla cada palabra que usaste. Volvé a la [lectura 2 de la clase 2](../../clases/02-reproducir-hallazgo/lectura-2.md).
- **La nota para Oscar parece el informe resumido.** Escribí primero qué tiene que hacer él después de leer. Volvé a la [lectura 1 de la clase 3](../../clases/03-dos-publicos/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, el registro, el manual y las preguntas son propios.
