# Desafío 2 · Contrastar fuentes e informes de un incidente

Cubre las clases 4 a 7 y se resuelve con lo visto hasta la 7.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte A usa la clase 6; la B, las clases 4 y 5, y la C, la 7. Las cuatro son para profundizar: podés saltearlas. Hacé la parte D, con las cinco frases, y validá con «esencial».

Recibís cinco documentos sobre un mismo incidente. No usan el mismo reloj, no cuentan lo mismo y uno cambió. Armás la cronología, la ficha y la comparación. Después validás tu trabajo con un agente o con una respuesta para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: las lecturas de las clases 1 a 7.** El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo tuyo. Si vas a usar un agente, conviene un archivo, para poder pegarlo.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre una parte y otra, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 8 o con otro tramo aunque no lo hayas terminado.

## El caso

Todo es **ficticio**: el puente, la empresa, el diario, las personas y los cinco documentos. No busques más datos afuera.

El sábado 14 de marzo, un puente levadizo (un puente que se levanta para dejar pasar barcos) se trabó mientras bajaba. Nadie pudo cruzar por un rato. La ciudad usa UTC−3: tres horas menos que UTC. Hay cinco documentos.

**A. Registro del motor del puente.** Lo guarda el motor solo, en UTC.

| Hora | Qué guardó |
| --- | --- |
| 14:02 | temperatura alta |
| 14:20 | motor detenido |
| 15:31 | motor en marcha |

Pegada al registro hay una nota de la técnica, del domingo 15: «Comparé este reloj con la hora oficial. Atrasa 4 minutos».

**B. Registro del teléfono de avisos.** Atiende la oficina de la empresa que maneja el puente. La hora se guarda sola, en hora local, con el reloj en hora.

- 11:26, llamada atendida. Quien atendió anotó en el momento: «Un conductor avisa que el puente está trabado».

**C. Página de la empresa, copia guardada el sábado 14 a las 18:00, hora local.**

> El puente se trabó hoy a las 11:24 por una ráfaga de viento. Unos 20 vehículos no pudieron cruzar. Volvió a moverse a las 12:35.

**D. La misma página, como se lee hoy.**

> Actualizado el martes 17. El sábado 14, el puente se trabó a las 11:24. Nos enteramos a las 11:33. El taller que revisó el motor el domingo encontró una pieza gastada, que lo hizo recalentar y detenerse. No pudieron cruzar 38 vehículos: los contamos en la grabación de nuestra cámara. El puente volvió a moverse a las 12:35 y a las 12:50 reabrimos el paso.

**E. Nota de un diario de la ciudad, sábado 14, 19:30, hora local.**

> Una ráfaga de viento trabó el puente a las 11:24, informó la empresa. Unos 20 vehículos esperaron más de una hora. «Se frenó a mitad de camino y llamé enseguida», contó Alma, que esperaba en su auto.

## Qué tenés que lograr

1. **La cronología está en una sola hora.** Todas las horas del incidente están en hora local y ajustadas, cada una con su documento. Ninguna hora de publicación figura como hora de un hecho.
2. **La ficha distingue quién lo sabe y cómo.** Impacto, causa y detección tienen su dato, de dónde sale y si ese documento es una fuente primaria para ese dato.
3. **La diferencia está contada sin adivinar.** Comparaste la causa que daba la página el sábado con la que da hoy, con dos explicaciones posibles y lo que no se sabe.
4. **Las cinco frases tienen su respuesta.** Cada una está sostenida, contradicha o sin datos que alcancen, con el documento que lo muestra.

## Qué entregás

Un solo texto con cuatro partes:

- **A. La cronología.** Una tabla con hora local, hecho, documento y qué ajuste hiciste. Si dos documentos cuentan el mismo hecho, nombralos a los dos. Si no coinciden, dejá las dos versiones.
- **B. La ficha.** Impacto, causa y detección. Para cada uno: qué se sabe, qué documento lo dice, cómo lo sabe (muestra de dónde sale, lo estima, lo afirma o no lo dice) y si ese documento es primario o secundario para ese dato. En la detección, compará todos los documentos que dan una hora en la que alguien o algo lo notó.
- **C. La diferencia.** Sobre la causa, compará C con D en cinco renglones: qué dice cada versión, resultado (coinciden, difieren, son hechos distintos o no alcanza para comparar), dos explicaciones posibles, qué dato apoyaría o debilitaría cada una, y qué no se sabe.
- **D. Cinco frases del grupo del barrio.** Para cada una: los documentos la sostienen, la contradicen o no alcanzan, y cuál lo muestra.
  1. «El diario inventó lo del viento.»
  2. «El registro del motor muestra que el puente se trabó a las 11:20, y no a las 11:24.»
  3. «El viento no tuvo nada que ver.»
  4. «El puente estuvo más de una hora sin moverse.»
  5. «Si alguien hubiera atendido el primer aviso del motor, el puente no se trababa.»

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te lo pida, pegá tus cuatro partes en un solo mensaje, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con la frase tuya que lo muestra. La primera vez te nombra todo lo que falta, con pistas y sin la solución. Corregí y volvé a pegar las cuatro partes.

**El agente puede equivocarse**, también cuando suena seguro: puede leer mal un dato, inventar una frase o aprobar de más. No le creas sin mirar:

- Pedile dos cosas: **tu frase exacta** y **el dato exacto del caso** en que se apoya. Hacelo también cuando diga «logrado».
- Buscá las dos. Si una no está en tu trabajo o en esta página, esa parte de su respuesta no vale.
- **Una hora** la comprobás en papel, con dos cuentas: el huso horario y la nota sobre el reloj.
- **«Los documentos no alcanzan»** lo comprobás leyendo los cinco. Si el agente dice que alguno alcanza, pedile el renglón.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostrale el dato y pedile que revise. Que cambie de opinión solo porque insististe no prueba nada.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae una lista para revisar tu trabajo y después una respuesta explicada. Alcanza para cerrar el desafío, sin cuenta y sin pagar. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, la frase tuya y el dato del caso que lo muestran. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **Las horas del motor no coinciden con las de la empresa.** Fijate si hiciste los dos ajustes. Si un reloj atrasa, marca menos que la hora real. Volvé a la [lectura 1 de la clase 6](../../clases/06-la-cronologia-como-evidencia/lectura-1.md).
- **No sabés qué hora poner en la detección.** Buscá quién o qué notó algo primero y dejá escrito qué notó. Volvé a la [lectura 1 de la clase 5](../../clases/05-leer-un-informe/lectura-1.md).
- **No sabés si un documento es primario.** Escribí la pregunta exacta y buscá quién lo vio, lo midió o lo contó. Volvé a la [lectura 2 de la clase 4](../../clases/04-quien-observo-el-incidente/lectura-2.md).
- **Solo se te ocurre una explicación para el cambio.** Usá la tabla de la [lectura 3 de la clase 7](../../clases/07-que-cambio-entre-dos-versiones/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los documentos y las preguntas son propios. Las fichas y los resultados posibles son los de las clases 4 a 7, que nombran sus fuentes.
