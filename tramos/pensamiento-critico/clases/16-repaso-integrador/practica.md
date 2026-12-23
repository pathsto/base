# Cerrá el dossier y ensayá el oral (130 min)

**Ayuda permitida: sin ayuda para clasificar, decidir y hablar.** Para entender el inglés podés usar las tablas de palabras, un diccionario o un traductor. No hace falta otra persona ni un asistente.

**Dónde cortar:** al final de la parte 2. No leas la parte 3 hasta tener el reloj listo: trae el argumento nuevo.

## 1. Causa y trigger en el apéndice D (20 min)

Volvé al [apéndice D de *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), en inglés. Es un informe **ficticio** que el libro trae como ejemplo. Un buscador de palabras en las obras de Shakespeare deja de funcionar el día en que aparece un soneto desconocido.

| En el informe | Qué quiere decir |
|---|---|
| *trigger*, *triggered by* | Lo que puso en marcha algo; puesto en marcha por. |
| *latent bug* | Un defecto que ya estaba y no se había notado. |
| *resource leak*, *file descriptor leak* | El programa toma algo limitado de la máquina y no lo devuelve. |
| *corpus* | Los textos en los que busca. |
| *load shedding* | Rechazar una parte de los pedidos cuando hay demasiados, para poder atender el resto. |
| *playbook* | Las instrucciones para responder a una falla. |
| *prevent*, *mitigate* | Evitar que pase; achicar el daño. |

1. **Antes de abrirlo**, poné cada hecho donde esperás encontrarlo, en «Root Causes» o en «Trigger»:
   - (a) el programa pierde un recurso cuando busca una palabra que no está;
   - (b) de golpe busca muchísima gente;
   - (c) el soneto trae una palabra que no estaba en ninguna obra.
2. Leé «Root Causes», «Trigger» y la nota al pie de «Root Causes». Anotá en qué renglón aparece de verdad cada hecho. Puede aparecer en los dos.
3. ¿El apéndice explica qué quiere decir con *trigger*? Buscá en las notas del final.
4. Ahora hacé vos las dos preguntas de la clase: qué puso en marcha la falla ese día y qué la hacía posible. ¿Tu reparto coincide con el del informe?
5. En «Action Items», mirá «Update playbook», «Plug file descriptor leak» y «Add load shedding». Escribí sobre qué actúa cada una. ¿Hay alguna acción en toda la lista que intente que la gente busque menos?
6. Con el defecto arreglado, ¿ese aumento de búsquedas habría tirado el servicio igual? Escribí qué dicen «Root Causes» y «Trigger» sobre eso, y qué no dicen.

Si la página no abre, usá el resumen del final y anotá que no la viste.

**Para retomar:** guardá lo que esperabas, tu reparto y las tres acciones.

## 2. Cerrar tu dossier (55 min)

### Reunir (5 min)

Poné juntas tus tres fichas con su veredicto, la objeción más fuerte con tu respuesta, y el hallazgo que elegiste. Si te falta alguna de esas cosas, completala ahora con lo que tengas. **Si no tenés dossier**, copiá el preparado, que está más abajo.

### Revisar (20 min)

Pasale estas preguntas a cada ficha. Corregí al lado, sin borrar lo que había:

1. ¿La afirmación dice una sola cosa y se puede comprobar?
2. ¿El pasaje son palabras de la fuente, con dirección y día de lectura?
3. Tapá el veredicto. ¿Se llega al mismo leyendo solo la afirmación y el pasaje?
4. Si hay dos fuentes, ¿cada una lo observó por su lado y habla de lo mismo?
5. Si no se pudo decidir, ¿dice por qué, dónde buscaste y quién tendría la prueba?
6. ¿Dice hasta dónde llega?

### Escribir el informe de verificación (20 min)

El proyecto pide un informe que detalle la evidencia de cada resultado. Una carilla alcanza:

> 1. **Qué se contrastó:** el incidente, su fecha y de dónde salen las tres afirmaciones.
> 2. **Cada resultado:** la afirmación, el veredicto, el pasaje, la dirección, el día en que se leyó y cómo se llega del pasaje al veredicto.
> 3. **Cuántas fuentes distintas hay,** y qué textos repiten a otro.
> 4. **Qué apareció en contra** y qué se buscó sin encontrar, con el lugar.
> 5. **La objeción más fuerte,** la respuesta y qué cambió.
> 6. **El hallazgo,** a quién le importa y su límite.
> 7. **Ayuda recibida:** qué pedí, qué descarté y por qué, y cómo comprobé lo que acepté. Si no hubo, «no recibí ayuda».
> 8. **Cómo lo validaste:** con qué lo comprobaste y qué no pudiste comprobar.

De los textos sin licencia abierta copiá frases breves, con su enlace. No pongas datos personales de nadie.

### Probar que se puede repetir (10 min)

Cerrá todo y dejá a mano solo el informe. Siguiendo lo que escribiste, abrí cada dirección y encontrá cada pasaje. Si no llegás, falta algo: agregalo. Si una página no abre, probá con su copia en Internet Archive. Si tampoco abre, escribí «no lo pude volver a comprobar» y el día.

### El dossier preparado

Es un borrador que hicimos para la clase, sobre el corte de Cloudflare del 21 de junio de 2022. **Hay cosas para arreglar.** Sirve para aprender a cerrar uno. No reemplaza al tuyo: el proyecto pide tres afirmaciones que hayas contrastado vos.

| Renglón | Ficha 1 | Ficha 2 | Ficha 3 |
|---|---|---|---|
| Afirmación | Según la empresa, el cambio llegó a todos sus *data centers* a la misma hora. | Según la medición de Kentik, el volumen de tráfico hacia Cloudflare cayó cerca de la mitad. | Una alarma avisó del corte antes que ninguna persona. |
| Fuente | [Informe de Cloudflare](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) ([copia](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/)), cronología. | [Medición de Kentik](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/) ([copia](https://web.archive.org/web/20230131112123/https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/)), otra empresa. | Informe de Cloudflare. |
| Pasaje | 03:56, «We deploy the change to our first location»; 06:27, «The rollout reached the MCP-enabled locations». | «52% drop in traffic volume to Cloudflare» | |
| Veredicto | Se descarta. | Se sostiene. | No se pudo decidir. |
| Por qué | Hay dos horas y media entre el primer lugar y los del diseño nuevo, que llaman *MCP*. | El informe de Cloudflare dice que el corte afectó al 50 % de los pedidos. Dos fuentes dan casi el mismo número. | No está. |
| Hasta dónde llega | Las horas son de la empresa. No vimos los logs. | | |

Para la ficha 3, buscá vos, diez minutos como mucho: en la cronología del informe y en los [avisos de la página de estado](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). Anotá solo los lugares que miraste. Si una página no abre, anotá eso.

Faltan además estas dos cosas:

- **Objeción, sin contestar:** «Kentik no ve todo internet. ¿Cómo sabés que cayó a la mitad?».
- **Hallazgo:** «El corte se vio desde afuera de la empresa». Falta a quién le importa y su límite.

**Para retomar:** guardá las fichas corregidas y el informe. Este es el mejor lugar para cortar.

## 3. Ensayar el oral (35 min)

### Preparar (5 min)

Necesitás un reloj, una hoja y un lugar donde puedas hablar. Si querés, grabate: es solo para vos. Copiá la tabla de los 20 minutos de «Decirlo en voz alta».

- **Con otra persona:** dale esta parte y el dato del final de la página. Ella lee el caso, mira el reloj y te hace dos de las repreguntas. No hace falta que conozca el tramo. No te dice si está bien hasta el final.
- **Sin otra persona:** hablá igual en voz alta, como si le explicaras a alguien. No lo escribas antes. Al terminar, contestá en voz alta una repregunta.
- **Si no hablás o ahora no podés hacerlo en voz alta:** hacelo como te comunicás siempre: con señas, con un lector de texto o escribiendo de corrido. Usá el mismo reloj de 20 minutos y no vuelvas atrás a corregir. Donde dice «en voz alta», seguí por tu vía.

### El argumento (20 min)

Poné el reloj y recién ahí leé.

Caso **ficticio**. Un museo presta audioguías, unos aparatos que cuentan la visita por el auricular. Hay de dos modelos, el gris y el azul. La encargada del préstamo le escribe a la dirección:

> «En octubre volvieron 20 audioguías rotas, y 15 eran grises. Las grises salen malas. Que las 40 que vamos a comprar sean todas azules.»

Un guía agrega: «Yo lo digo desde el primer día. El sábado se rompió otra gris; ahí tienen».

La dirección le pregunta a un asistente de IA, que contesta: «Según el cuaderno del préstamo, las grises se rompen tres veces más que las azules».

El cuaderno anota cada préstamo y el estado del aparato al volver. En octubre:

| Modelo | Préstamos | Volvieron rotas |
|---|---|---|
| Gris | 900 | 15 |
| Azul | 300 | 5 |

En voz alta, siguiendo el reparto:

1. Desarmá el argumento de la encargada.
2. Decí si sus razones justifican la conclusión y, si no, cuál es la falla.
3. Para «las grises se rompen más que las azules», decí si se puede comprobar o es una opinión, qué fuente sirve, si es primaria para esa pregunta, qué puede decir y qué no, qué la descartaría y cuánta certeza hay.
4. Decí qué hizo el guía con el dato del sábado y qué hacés con la respuesta del asistente.
5. Decidí qué le recomendás a la dirección. Después predecí: en noviembre cambia el reparto, con **300 préstamos de grises y 900 de azules**. ¿Cuántas rotas de cada modelo esperás? ¿Qué esperaría la encargada si tuviera razón?
6. En el minuto 17, leé «El dato de noviembre», al final de la página. Decí si acertaste y qué no demuestra.

**Repreguntas:** «¿Qué tendría que mostrar el cuaderno para que cambies de idea?». «Las grises las usan más las escuelas. ¿Eso cambia algo?». «¿Qué parte de tu respuesta es la más floja?».

Si te trabás más de un minuto, anotá dónde y pasá a lo siguiente. Si se terminan los 20 minutos, pará ahí: lo que quedó afuera también es un resultado.

### Anotar enseguida (10 min)

Sin corregirlo, escribí en una línea lo que dijiste en cada punto y dónde te trabaste. Poné al lado tu confianza, de 1 a 5.

**Para retomar:** guardá esas líneas.

## 4. Contrastar (20 min)

En el sitio, pegá tu reparto del apéndice D, tu informe de verificación y las líneas del oral. Antes de abrir la resolución, anotá cuál de las tres partes te parece más floja. Después compará. Si algo del dossier no pasa los criterios, corregilo hoy.

## Si el apéndice no abre

Resumen con palabras nuestras. «Root Causes» cuenta que varias partes del servicio cayeron en cadena por una combinación: una carga excepcional y un recurso que se perdía al fallar una búsqueda porque la palabra no estaba en las obras. Agrega que el soneto traía una palabra nueva, justo la que la gente buscaba, y que en un día normal esas pérdidas no se notan. Su nota al pie dice que ahí van las circunstancias en que ocurrió el incidente. «Trigger» dice que un aumento repentino del tráfico activó un defecto que ya estaba. No tiene nota. «Action Items» reúne nueve acciones. Entre ellas: actualizar las instrucciones para responder, arreglar la pérdida del recurso, poder rechazar pedidos si hay demasiados, repartir mejor la carga, ensayar una caída en cadena y sumar pruebas.

## El dato de noviembre

No lo leas antes de decir tu predicción. Con 300 préstamos de grises volvieron 6 rotas. Con 900 de azules volvieron 14.

> **Fuente:** el apéndice D es de [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), de Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). El [informe](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) es de Tom Strickx y Jeremy Hartman, Cloudflare, y la [medición](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), de Doug Madory, Kentik; ninguno de los dos tiene licencia abierta. Se enlazan, se citan frases breves y se cuentan con palabras propias. El dossier preparado, el caso del museo y las consignas son propios.
