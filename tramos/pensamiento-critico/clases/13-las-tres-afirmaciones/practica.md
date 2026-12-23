# Elegí las tres afirmaciones de tu dossier (120 min)

**Ayuda permitida: sin ayuda para elegir y escribir las fichas.** Para entender el inglés podés usar las tablas de abajo, un diccionario o un traductor. Podés cortar entre una parte y otra.

El proyecto del tramo es un **dossier**: una carpeta donde revisás tres afirmaciones sobre un incidente público. Hoy las elegís y escribís qué prueba pediría cada una. Todavía no busques pruebas ni decidas si son ciertas.

La fuente es el informe [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si la página no abre, o si cambió y no encontrás algo, usá la [copia del 22 de junio de 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si tampoco abre, hacé la parte 4, que no la necesita, y volvé a las otras cuando puedas.

| En el informe | Qué quiere decir |
|---|---|
| *outage* | Un corte del servicio. |
| *data center*, *location* | Un lugar con computadoras que atienden pedidos. |
| *requests* | Pedidos: cada vez que una página o una app pide algo. |
| *change request* | El pedido formal para hacer un cambio. |
| *peer reviewed* | Revisado por otras personas del mismo oficio. |
| *stagger*, *stepped rollout* | Aplicar un cambio por etapas. |
| *revert* | Deshacer un cambio. |
| *reliability* | Qué tan poco falla algo. |
| *would have* | Habría: algo que no pasó y que se supone. |

## 1. Juntar seis candidatas (30 min)

Buscá seis afirmaciones, de **tres secciones distintas** por lo menos. Esta tabla te dice dónde hay de cada tipo. Para buscar una palabra en la página, usá Ctrl+F (Cmd+F en Mac).

| Sección | Qué vas a encontrar | Palabras para buscar |
|---|---|---|
| «Introduction» | Qué falló, a qué hora, de quién fue el error | `19`, `started`, `error` |
| «Background» | Qué dicen de su diseño nuevo | `converted`, `improvements` |
| «Incident timeline and impact» | Horas y alcance | `offline`, `delayed`, `impacted` |
| «Technical description of the error and how it happened» | Cómo se preparó el cambio y qué hizo | `dry-run`, `stopped` |
| «Remediation and follow-up steps» | Qué faltó y qué habría ayudado | `final step`, `would have` |
| «Conclusion» | Valoraciones y promesas | `invested`, `ensure` |

Anotalas así. Si una frase dice dos cosas, cortala y quedate con una.

| N.º | Qué afirma, con tus palabras | Sección | Pasaje en inglés, hasta diez palabras |
|---|---|---|---|

Después escribí tu predicción: **¿de cuántas de las seis podría tener la prueba alguien de afuera de Cloudflare?**

**Para retomar:** guardá la lista y la predicción.

## 2. Filtrar y elegir tres (20 min)

Para cada candidata, escribí en pocas palabras qué resultado la descartaría y quién lo tendría. Después ponele una marca: **sirve**, **hay que reformularla** o **conviene cambiarla**.

- Compará con tu predicción.
- Elegí una que no sirva como está. Escribí una versión que sí, con «medida mía» si la agregaste, o explicá por qué la cambiarías. Si las seis sirven, buscá una en «Background» o en «Conclusion».

Ahora elegí **tres** para el dossier:

- Cada una tiene un resultado que la descartaría.
- Hablan de cosas distintas.
- Son las que más cambiarían tu idea del corte si fueran falsas.

Tratá de que una se pueda contrastar, aunque sea en parte, con algo público que no sea este informe. Las horas suelen servir: en la clase 7 viste una noticia con avisos de usuarios. No busques todavía.

Si las tres dependen de datos internos, también vale: anotalo. El dossier sigue igual. En esas fichas vas a escribir qué dice la empresa, qué prueba falta y quién la tiene, sin darla por cierta ni por falsa.

**Para retomar:** guardá las marcas y tus tres elegidas, con una línea que diga por qué cada una.

## 3. Escribir las tres fichas (40 min)

Esta está resuelta. No la uses como una de las tuyas.

| Renglón | Ficha resuelta |
|---|---|
| Afirmación | Antes de aplicar el cambio, lo revisaron dos o más personas de ingeniería. |
| Dónde está | «Technical description»: «peer reviewed by multiple engineers». |
| La sostendría | El historial del pedido de cambio, con revisiones de al menos dos personas, anteriores a las 03:56 UTC del 21 de junio, cuando el cambio llegó al primer lugar. |
| La descartaría | Que ese historial, si guarda todas las revisiones, tenga una sola anterior a esa hora. |
| No decidiría | Que el cambio haya fallado: algo revisado también puede fallar. |
| Quién tendría la prueba | Cloudflare. No es pública, hasta donde sé. |

1. Escribí una ficha para cada afirmación, con los mismos seis renglones. En el último poné «es pública», «no es pública» o «no sé todavía».
2. En «No decidiría», al menos una vez usá algo que esté **en el propio informe**.
3. Poné a prueba cada ficha. Imaginá que encontraste el resultado que la descarta: ¿la afirmación todavía puede ser cierta? Imaginá que la afirmación es falsa: ¿verías igual el resultado que la sostiene? Corregí y dejá las dos versiones.
4. Marcá el renglón que creés que quedó más flojo.

Si te trabás en «La descartaría», suponé que el informe se equivocó justo en esa frase. ¿Qué mostraría entonces un registro de ese momento? Si no se te ocurre nada, volvé a la parte 2 y elegí otra.

**Para retomar:** guardá las tres fichas. Son el comienzo del dossier.

## 4. Un caso nuevo (20 min)

Caso **ficticio**. Vas a dejar tu bolso una semana en el guardaequipaje de una terminal. El folleto dice:

> (A) «En enero no se perdió ningún bolso.»
>
> (B) «El 14 de enero abrimos al público a las 6.»
>
> (C) «Somos el lugar más seguro de la ciudad. Quien se queja es porque no nos conoce.»

Hay cuatro cosas para mirar:

1. **El libro de quejas de enero.** Ya te lo mostraron y está vacío.
2. **La planilla de bolsos de enero.** El 1 a la mañana no había ningún bolso guardado. Cada bolso que entra recibe un número. Se anota cuándo entra y cuándo lo retiran, siempre. El 31 a la noche anotaron también los números que seguían guardados.
3. **El cartel de la puerta.** Dice «Abierto todos los días desde las 6».
4. **El registro de la cerradura.** Guarda la fecha y la hora de cada apertura de la puerta, que es la única entrada.

Podés pedir **dos**. Decidí cuáles y justificá la decisión con lo que esperás encontrar en cada una. Decí también qué hacés con la frase C.

## 5. Contrastar (10 min)

En el sitio, pegá las tres fichas, la frase que no servía y el caso nuevo. Antes de abrir la resolución, anotá de qué renglón estás menos seguro o segura y por qué. Después compará con los criterios.

> **Fuente:** el [informe de Cloudflare](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) es de Tom Strickx y Jeremy Hartman, sin licencia abierta: se enlaza, se citan frases breves y se cuenta con palabras propias. La ficha resuelta, el caso del guardaequipaje y las consignas son propios.
