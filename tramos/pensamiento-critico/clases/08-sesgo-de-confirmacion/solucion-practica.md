# Para comparar tus búsquedas

Tus palabras pueden ser otras. Mirá si buscaste donde se notaría el error y si la decisión sale de lo que encontraste.

## 1. Los dos párrafos

1. Buscamos lo que esperaríamos ver si nuestra explicación fuera cierta. Dejamos de lado qué pasaría si fuera falsa.
2. Un «sí» a «¿es impar?» dice que es impar, y un «no», que es par. Con «¿es par?» pasa lo mismo al revés. **Las dos informan igual.** Lo que cambia es que la primera espera un «sí». Después de «es impar», el 3 sigue siendo posible, y también el 1, el 5 y todos los demás impares.
3. Que preferirlas no es, por sí solo, un sesgo: «in itself is not a bias». Da la razón enseguida: esas preguntas pueden informar mucho.
4. Cuando se combina con otras cosas. En la vida real los datos son muchos y mezclados, y casi siempre aparece algo a favor de cualquier idea. Entonces la búsqueda confirma lo que ya creías, sea cierto o no.

Si predijiste que iba a decir que siempre es un error, la oración del punto 3 te contradice.

## 2. El corte

| Frase | A favor | En contra | Decisión |
|---|---|---|---|
| A. Toda la red de una vez | «swiftly took these 19 locations offline». También, «it hit all of our spines». | 03:56, un primer lugar. 06:17, los de más actividad, sin los MCP. 06:27, los MCP. El plan era por etapas («stepped rollout»). | La corrijo |
| B. Encontrar la causa llevó más que deshacer | A las 06:51 todavía estaban verificando la causa. | De 06:27 a 06:58, 31 minutos. De 06:58 a 07:42, 44 minutos. | La corrijo o la dejo |
| C. Lo provocó el cambio | Empezó cuando el cambio llegó a los MCP. Al deshacerlo volvieron. Cuando se pisaron los arreglos, el problema reapareció por momentos. El informe muestra cómo el nuevo orden de las reglas dejó sin conexión a esos data centers. | Busqué en la cronología y en la parte técnica. A las 03:56 el cambio llegó a un lugar y no afectó a ninguno. El informe lo explica: ahí usaban el diseño anterior. | La mantengo |

**La A, corregida:** «Pusieron el cambio por etapas. Los data centers nuevos quedaron todos para el último paso, y por eso no vieron el error antes». En «Process» lo dice así: «not include an MCP data center until the final step».

Mirá tus dos números. Con cinco minutos de buscar a favor, la A ya tenía dos frases del informe. Las dos son reales y encajan. Por eso convencen. El segundo párrafo técnico también nombra las etapas («steps», «stepped rollout»). Si lo viste mientras buscabas a favor, ya tenías un dato en contra. La cronología está unas líneas más arriba y alcanza para corregirla. Fijate también que una parte sobrevive: en esos 19 data centers, el cambio sí entró en un mismo paso.

**La B, corregida:** «Deshacer el cambio llevó más tiempo que encontrar la causa, y se demoró porque unos ingenieros pisaron los arreglos de otros». Si contaste desde las 06:32, cuando declararon el incidente, encontrar la causa llevó 26 minutos y el resultado es el mismo. Esos minutos también alargaron el corte: lo que cae es la comparación. También vale dejarla, si dijiste que la comparación era lo principal de la frase. Un dato que confunde es que a los ingenieros les costó llegar a los data centers afectados. Suena a favor. El informe lo cuenta como una dificultad para **deshacer** el cambio.

**La C se queda.** Era la primera explicación y resistió. Las 03:56 parecen un golpe en contra: el cambio llegó y no pasó nada. Al leer la oración entera, el dato habla de otro diseño, y la parte técnica explica qué hizo el cambio en los data centers nuevos. Eso no es un parche inventado para salvarla: está en el informe, con los renglones del cambio. De las 06:17, el informe no dice si hubo algún efecto y pone el comienzo a las 06:27. Si anotaste eso como un hueco, está bien.

Si dejaste la C porque te pareció demasiado fácil, buscá qué dato te llevó a eso. Desconfiar sin un dato tampoco es buscar en contra.

**El límite.** Todos los datos son de la empresa que tuvo el corte. No vimos los logs de los equipos, que son los datos que sus programas guardan solos, ni una medición hecha desde afuera. La C se mantiene «según el informe».

## 3. Tu explicación

No hay una respuesta única. Revisala con esta tabla:

| Está bien si… | Corregilo si… |
|---|---|
| Cada búsqueda tiene escrito qué verías si te equivocaste. | Solo dice qué verías si tenés razón. |
| La otra explicación podría ser cierta. | La pusiste para que pierda. |
| Lo que decidiste sale de lo que encontraste. | Decidiste antes de mirar. |
| «Todavía no sé» viene con lo que falta mirar. | «Todavía no sé» viene solo. |

**Con el wifi (caso ficticio).** Mi explicación: el microondas. Otra: a la tarde se conecta más gente. Si no es el microondas, el wifi también andaría lento una tarde con el microondas desenchufado y en otro cuarto. Desenchufarlo sin moverlo no alcanza: podría estar tapando la señal. En cambio, preguntar si a alguien se le cortó mientras calentaba comida encuentra casos a favor con facilidad: es lento toda la tarde, coma quien coma.

## 4. El tablero del club (caso ficticio)

- **Las lecturas van en contra.** La suba grande es de febrero a marzo: 230 kWh. El tablero se instaló el 2 de abril. **No pudo causar una suba que ya estaba.** De marzo a abril hay 10 kWh más.
- **Lo de la socia pesa poco.** El medidor gira más rápido con todo lo que está prendido, y un día de torneo hay luces, bufé y gente. No se sabe cuánto era del tablero.
- **Lo de quien lo vendió también pesa poco**, aunque vaya en contra de tu idea. No da un número y le conviene decirlo. Si lo aceptaste porque coincide con las lecturas, fijate que a la socia le pediste más.
- **El acta trae otra explicación.** Los freezers empezaron el 5 de marzo y la suba es de marzo. Encaja. Todavía falta medirlo: que una cosa venga después de la otra no alcanza.

**Decisión:** dejo la explicación de la suba. No sé cuánto gasta el tablero. Los 10 kWh no lo dicen, porque de un mes a otro pudieron cambiar otras cosas. También vale «la corrijo», si tu versión nueva dice que la suba de marzo no fue por el tablero.

> La cuenta subió en marzo y el tablero llegó en abril, así que esa suba no la causó él. En marzo empezaron a funcionar los dos freezers. Puede ser por eso y todavía no lo medimos. Antes de vender nada, propongo leer el medidor durante unas horas con los freezers enchufados y todo lo demás apagado. Después, las mismas horas con los freezers y el tablero. La diferencia nos da una idea de cuánto gasta el tablero.

Si te quedaste en «el tablero no gasta nada», fuiste más lejos que los datos. Si propusiste desenchufar los freezers para medir, revisá antes qué pasa con la comida. También vale medir de otra manera, por ejemplo con un medidor de enchufe, si con eso se sabe cuánto gasta el tablero solo.

> **Fuente:** las citas breves y las horas son de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, sin licencia abierta. La cita del punto 1 es de [Confirmation bias](https://en.wikipedia.org/w/index.php?title=Confirmation_bias&oldid=1392627802), de la comunidad de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las tablas, las decisiones y los casos son de esta clase.
