# Casos para validarte Escritura y comunicación técnica

Dos casos, cada uno con su variante. Todos son **ficticios**, también los programas y sus manuales, y ninguno sale de las clases. En cada uno recibís evidencia que no viste y escribís textos cortos para una persona que tiene que decidir algo.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**. La única excepción es un diccionario para palabras sueltas en inglés. Escribí las respuestas 1 a 4. La 5 decila en voz alta, grabándote o ante otra persona, y anotá la predicción. Si no hablás o ahora no podés, contestala por escrito o con señas, sin volver atrás a corregir. Guardá todo.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Comprobá, compará y marcá.** Leé solo el primer párrafo de «Para comparar», el del dato nuevo, y tapá el resto. Escribí si acertaste y qué explica la coincidencia o la diferencia. Recién después leé lo demás y marcá la [lista](lista.md), con tu frase o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Mide lo mismo con otra situación: no esperes la misma respuesta.

Calculá alrededor de una hora y cuarto para responder y otra media hora para comparar y marcar. Podés hacer un corte entre las dos. Es una estimación: todavía no la medimos con estudiantes. Si tardás más, terminá igual y anotá cuánto.

Tus textos no tienen que parecerse a los de «Para comparar». Tienen que coincidir los hechos. El orden, las palabras y la recomendación pueden ser otros.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con un caso nuevo y no decide si aprobaste. Todavía no lo probamos en ningún asistente.

---

## Caso A · Las cámaras de la reserva

Una reserva natural cuenta sus animales dos veces por año. Usa diez cámaras que sacan una foto cuando algo se mueve. El próximo conteo es la noche del sábado 21 de noviembre de 2026. El siguiente es en mayo.

Hoy es jueves 19. Alguien copió el registro de las cámaras a las 8 de la mañana:

| Cámara | Aviso `LOW` | Fotos desde el aviso | Fila actualizada |
|---|---|---|---|
| K1 | no | | 19/11 |
| K2 | 10/11 | 31 | 19/11 |
| K3 | no | | 12/11 |
| K4 | 17/11 | 6 | 19/11 |
| K5 | no | | 19/11 |
| K6 | 3/11 | 38 | 19/11 |
| K7 | 12/11 | 25 | 19/11 |
| K8 | no | | 19/11 |
| K9 | 11/11 | 9 | 14/11 |
| K10 | no | | 19/11 |

El manual dice:

> **Low battery.** The camera writes `LOW` in the log when about 40 photos remain. It writes `LOW` only once per set of batteries.
>
> **No signal.** While a camera has no signal, its row is not updated. It keeps the last known values.
>
> **Empty batteries.** The camera stops. Photos already taken are kept.

Datos del lugar:

- En los últimos tres conteos, cada cámara sacó entre 8 y 10 fotos en la noche. Hasta el sábado no van a sacar ninguna.
- Si una cámara se apaga, ese lugar queda sin contar el resto de la noche.
- Hay cuatro juegos de pilas nuevas. Los próximos llegan el lunes 23.
- El viernes a la tarde, una persona puede recorrer las cámaras que haga falta, mirar cómo están y cambiar pilas. Las diez entran en la tarde.
- Las cámaras son verdes y están atadas a los árboles.

Reina coordina el conteo. Decide, a más tardar el viernes 20 a las 12, a qué cámaras se va y dónde se usan los cuatro juegos.

En el grupo ya opinaron:

- Nilda: «La mitad de las cámaras se va a apagar en pleno conteo».
- Ovidio: «K3 no tiene aviso, así que está bien».

1. **Leer la fuente con sus condiciones.** ¿Qué quiere decir que una cámara tenga `LOW`? ¿Y que no lo tenga? Copiá la frase del manual en la que te apoyás en cada caso y decí qué filas hay que leer con cuidado. Anotá algo que el manual no dice y que te serviría.
2. **Escribir un hallazgo que se pueda reproducir.** Escribí el informe técnico para alguien que usa planillas y no conoce estas cámaras. La pregunta es: ¿cuántas de las diez cámaras tienen el aviso `LOW` en el registro, y qué filas no están al día? Van el material, los pasos, el resultado y qué no demuestra. Los pasos incluyen qué se hace con cada dato dudoso: uno que falta, viejo, repetido o justo en el límite.
3. **Resumir para quien decide.** Escribile a Reina un resumen de hasta siete frases.
4. **Contar el riesgo sin exagerar ni tranquilizar de más.** ¿Qué le pasa a la frase de Nilda y a la de Ovidio? Mostralo con un dato y escribí cómo quedaría cada una. Después decí qué puede pasar el sábado, con qué se sostiene y qué se hace mientras tanto y hasta cuándo: qué tiene que pasar para dar esa medida por terminada.
5. **Exponer, predecir y comprobar.** En un minuto, contale el resultado a Reina y explicá una decisión que tomaste al contar, con la alternativa que descartaste. Ella objeta: «Si con el aviso quedan 40 fotos, K7 llega seguro. ¿Para qué mirarla?». Contestale. Por último, predecí: nadie cambia las pilas de K7 y el sábado saca 10 fotos. ¿Cuántas le quedarían, más o menos? ¿Llega al final de la noche? Escribí el número y la razón antes de leer «Para comparar».

### Para comparar (A)

**Dato del domingo.** Nadie cambió las pilas de K7. Se apagó el sábado a la noche, después de sacar 8 fotos. K2 y K6 llegaron al final con pilas nuevas. ¿Acertaste? Explicá la coincidencia o la diferencia.

- **Leer la fuente.** `LOW` quiere decir que en ese momento quedaban alrededor de 40 fotos («when about 40 photos remain»). No dice que la cámara esté por apagarse hoy. Para saber cuánto queda hay que restar las fotos sacadas desde el aviso. Que no haya `LOW` solo vale para las filas al día: sin señal, la fila guarda los últimos valores («It keeps the last known values»). Por eso K3, del 12, y K9, del 14, se leen con cuidado. El manual no dice cuánto puede alejarse la cuenta de 40, si el frío la cambia ni cuánto falta para el aviso cuando todavía no apareció. Cualquiera de esas, u otra que de verdad falte, sirve.
- **Un informe posible.**
  - **Qué se verifica.** ¿Cuántas de las diez cámaras tienen el aviso `LOW` en el registro, y qué filas no están al día?
  - **Material.** La copia del registro del jueves 19 de noviembre de 2026, a las 8, guardada junto con el informe.
  - **Pasos.** Abrí la copia: tienen que verse 10 filas, de K1 a K10. En la columna «Aviso `LOW`», marcá las que tienen una fecha. Contalas y anotá sus códigos. En «Fila actualizada», anotá aparte las que tienen una fecha anterior al 19/11: esos valores son viejos.
  - **Resultado,** en otra hoja. 5 de 10 tienen el aviso: K2, K4, K6, K7 y K9. Dos filas no están al día: K3 y K9.
  - **Qué no demuestra.** Cómo están hoy K3 y K9. Tampoco que las cinco se vayan a apagar.
- **También vale** separar «4 de 10 con aviso y fila al día, más K9, con aviso y fila vieja», si la regla está escrita. No vale «5 de 10 están sin pilas».
- **Un resumen posible.** «Reina, necesito que decidas antes del viernes a las 12 a qué cámaras se va esa tarde y dónde se usan los cuatro juegos de pilas. Cinco de las diez avisaron que les queda poca carga. Por la cuenta del manual, a K6 le quedan unas 2 fotos y a K2, unas 9, y en una noche de conteo se sacan entre 8 y 10. Si no se cambian las pilas, lo esperable es que K6 se apague, y K2 está en el límite: su lugar quedaría sin contar hasta mayo. De K3 y K9 no sabemos nada desde el 12 y el 14, porque están sin señal. Recomiendo cambiar K2 y K6, mirar K3 y K9 en el lugar y guardar los otros dos juegos para lo que aparezca ahí. Si no hacen falta, que uno vaya a K7, a la que le quedan unas 15. Los pasos están en el informe.»
- **No puede faltar** qué decide y hasta cuándo, 5 de 10, qué cambia si una se apaga y que de K3 y K9 no se sabe. **Otras recomendaciones que valen:** cambiar K2, K6 y K7 y llevar el cuarto juego para K3 o K9; o cambiar las cuatro que tienen aviso y fila al día, si contás que K3 y K9 se miran igual y qué se hace si alguna necesita pilas; o recorrer las diez, si decís en cuáles van primero las pilas. El color de las cámaras queda afuera.
- **El riesgo.** Nilda **exagera**: cuenta como seguro un apagón en las cinco, y a K4 le quedan unas 34 fotos. «Si no se cambian las pilas, lo esperable es que K6 se apague: le quedan unas 2 fotos. K2 está en el límite, con unas 9». Decir que K6 «quizás» se apague achica el problema. Ovidio **tranquiliza de más**: la fila de K3 es del 12. «K3 no tenía aviso el 12. Hoy no sabemos». Mientras tanto se cambian las que están en el límite y se miran las dos sin señal, hasta que lleguen más pilas el lunes. Aun así puede quedar un riesgo: el «about 40» no es exacto.
- **Exponer.** Decisiones que se pueden explicar: contar K9 aunque su fila sea vieja, porque el aviso ya estaba escrito; o separar aviso de «apagada». La alternativa es la que descartaste. A Reina: «El manual dice que quedan *alrededor de* 40. K7 ya sacó 25, así que le quedarían unas 15, y el sábado puede usar 10. Es probable que llegue, con poco margen. No lo doy por seguro».
- **Predecir y comprobar.** Cuenta: 40 − 25 − 10 = 5. Una predicción razonable es que le quedaban unas 5 y llegaba. El dato contradice que llegaba: se apagó con 33 fotos desde el aviso. Equivocarse acá no baja el criterio. Hay que decir qué supuso la cuenta: que quedaban 40 justas y que solo las pilas podían apagarla. El manual dice «about 40», así que pudo haber menos. También pudo ser el frío u otra falla: este dato no alcanza para saberlo, ni muestra que las demás se apaguen a las 33. Si predijiste que podía no llegar, porque el margen era chico, decí qué dato lo hacía dudoso.

---

## Caso A2 · Variante (otro día)

Un barrio guarda grabaciones de sus vecinos contando historias. Usa un programa que las conserva en un equipo con lugar para 40 horas. Hoy, miércoles 18 de noviembre de 2026 a la mañana, hay 33 horas ocupadas. El sábado 21 se graba una jornada que va a durar 10 horas, según el programa.

Esta es la lista completa, copiada hoy:

| Grabación | Grabada | Última escucha | Marca | Horas |
|---|---|---|---|---|
| G1 | 2/9 | 12/11 | | 4 |
| G2 | 14/9 | 20/10 | | 2 |
| G3 | 28/9 | 1/10 | `KEEP` | 6 |
| G4 | 5/10 | 2/11 | | 5 |
| G5 | 21/10 | nunca | | 2 |
| G6 | 9/10 | 21/10 | | 1 |
| G7 | 26/10 | nunca | | 3 |
| G8 | 1/9 | 6/11 | | 5 |
| G9 | 30/10 | 30/10 | `KEEP` | 5 |

El manual dice:

> **Automatic cleanup.** Every night at 23:59, the program deletes any recording that has not been played for 30 days or more, unless it is marked `KEEP`. If a recording has never been played, the days are counted from the day it was made. Deleted recordings cannot be recovered.
>
> **Storage.** `KEEP` recordings still use storage. When storage is full, the recording in progress stops.

Datos del lugar:

- Octubre tiene 31 días. Una grabación escuchada por última vez el 20/10 cumple 30 días el 19/11.
- Copiar una hora de grabación a la computadora de la biblioteca lleva 10 minutos. En la computadora hay lugar de sobra.
- Nadie guardó copias de estas grabaciones.
- El viernes el local está cerrado. El sábado abre a las 9 y la jornada empieza a las 10.
- La lista se puede ordenar por nombre o por fecha.

Samira coordina el archivo. Decide, a más tardar el jueves 19 a las 18, qué se hace con las grabaciones que se van a borrar antes del sábado.

En el grupo ya opinaron:

- Tobías: «El programa borra a los 30 días de grabadas. Hasta el viernes a la noche perdemos las seis que ya los cumplen y no tienen `KEEP`».
- Lidia: «Marquemos todas con `KEEP` y listo. Así no hay ningún problema».

1. **Leer la fuente con sus condiciones.** ¿Desde qué fecha se cuentan los 30 días? ¿Qué cambia si nadie escuchó la grabación, y qué cambia `KEEP`? Copiá las frases del manual en las que te apoyás. Anotá algo que el manual no dice y que te serviría.
2. **Escribir un hallazgo que se pueda reproducir.** Escribí el informe técnico para alguien que usa planillas y no conoce este programa. La pregunta es: si nadie toca nada, ¿qué grabaciones se borran entre hoy y el viernes 20 a la noche, y cuántas horas suman? Van el material, los pasos, el resultado y qué no demuestra. Los pasos incluyen qué se hace con cada dato dudoso: uno que falta, viejo, repetido o justo en el límite.
3. **Resumir para quien decide.** Escribile a Samira un resumen de hasta siete frases.
4. **Contar el riesgo sin exagerar ni tranquilizar de más.** ¿Qué le pasa a la frase de Tobías y a la de Lidia? Mostralo con un dato y escribí cómo quedaría cada una. Después separá lo que va a pasar si nadie hace nada de lo que solo puede pasar, y decí qué se hace mientras tanto y hasta cuándo: qué tiene que pasar para dar esa medida por terminada.
5. **Exponer, predecir y comprobar.** En un minuto, contale el resultado a Samira y explicá una decisión que tomaste al contar, con la alternativa que descartaste. Ella objeta: «Si se borran solas, nos hacen lugar para el sábado. ¿Por qué no dejarlas?». Contestale. Por último, predecí: el jueves a la tarde alguien escucha G5 entera y nadie hace otra cosa. ¿Qué grabaciones faltan el sábado a la mañana y cuántas horas libres hay? Escribí los números y la razón antes de leer «Para comparar».

### Para comparar (A2)

**Dato del sábado a la mañana.** El jueves alguien escuchó G5 entera y nadie hizo otra cosa. Faltan G2 y G6. Hay 10 horas libres. ¿Acertaste? Explicá la coincidencia o la diferencia.

- **Leer la fuente.** Se cuentan desde la última escucha («has not been played for 30 days or more»), no desde que se grabó. Si nunca se escuchó, desde el día en que se hizo («from the day it was made»). `KEEP` la salva del borrado («unless it is marked `KEEP`») y sigue ocupando lugar («still use storage»). El manual no dice cuánto hay que escuchar para que cuente, si el programa avisa antes de borrar ni si se puede apagar la limpieza. Cualquiera de esas, u otra que de verdad falte, sirve.
- **Un informe posible.**
  - **Qué se verifica.** Si nadie toca nada, ¿qué grabaciones se borran entre el miércoles 18 y el viernes 20 de noviembre de 2026 a la noche, y cuántas horas suman?
  - **Material.** La lista copiada el miércoles 18 a la mañana, guardada junto con el informe, y las dos reglas del manual.
  - **Pasos.** Abrí la lista: tienen que verse 9 grabaciones, de G1 a G9. Dejá afuera las que dicen `KEEP`. En las demás, tomá la fecha de «Última escucha»; si dice «nunca», tomá la de «Grabada». Marcá las que tienen el 21/10 o una fecha anterior: el viernes 20 ya cumplieron 30 días. Anotá los códigos y sumá sus horas.
  - **Resultado,** en otra hoja. 3 de 9: G2, G5 y G6. Suman 5 horas. G2 se borra el jueves a la noche; G5 y G6, el viernes.
  - **Qué no demuestra.** Que el programa cumpla su manual: nadie miró un borrado. Tampoco si alguien va a escuchar una antes.
- **Un resumen posible.** «Samira, necesito que decidas antes del jueves a las 18 si copiamos tres grabaciones o dejamos que se borren. Si nadie hace nada, el programa borra G2 el jueves a la noche y G5 y G6 el viernes. No hay copias y no se pueden recuperar. Copiar las tres a la computadora lleva unos 50 minutos. Si después dejamos que se borren del equipo, quedan 12 horas libres para el sábado; la jornada dura 10, según el programa, y no sabemos si se va a alargar. Recomiendo copiarlas el jueves y no marcarlas con `KEEP`: así se conservan las historias y también el lugar. Los pasos están en el informe.»
- **No puede faltar** qué decide y hasta cuándo, las tres grabaciones, que no se recuperan, la cuenta del lugar y que no se sabe si la jornada se alarga. **Otras recomendaciones que valen:** marcar con `KEEP` una sola y copiar las otras dos. Si es G2 o G5, quedan 10 horas justas; si es G6, 11: hay que decir qué margen queda. Escucharla entera en lugar de marcarla da la misma cuenta. También, dejar que se borre alguna si Samira sabe qué tiene y lo elige. Cómo se ordena la lista queda afuera.
- **El riesgo.** Tobías **exagera**: contó desde «Grabada» y sin `KEEP` le dan seis. Son tres: «Si nadie las escucha ni las marca, G2, G5 y G6 se borran antes del sábado». Lidia **tranquiliza de más**: con todas marcadas no se borra nada y quedan 7 horas libres para una jornada de 10. «Con `KEEP` se salvan las tres, y la grabación del sábado se cortaría a las 7 horas». Lo que va a pasar, según el manual: esas tres se borran. Lo que puede pasar: que la jornada dure más de 10 horas y no alcance el lugar. Acá hay que decir lo primero con todas las letras: suavizarlo con «quizás se borre alguna» también achica el problema. Mientras tanto, el jueves se copian G2, G5 y G6, sin marcarlas con `KEEP`. La medida termina cuando alguien comprueba, antes de esa noche, que las tres copias se abren y duran lo mismo que las originales, y escucha un rato del principio, del medio y del final de cada una. Eso no asegura que suenen bien enteras: para saberlo hay que escucharlas completas. Aun así queda un riesgo: si la jornada pasa de 12 horas, la grabación se corta. Si elegiste otra medida, tiene que tener su propio final.
- **Exponer.** Decisiones que se pueden explicar: usar «Última escucha» y no «Grabada»; o contar G5 desde el día en que se hizo. A Samira: «Es cierto que hacen lugar: 5 horas. Pero no hay copia y no vuelven. En 50 minutos tenemos las dos cosas: las historias en la computadora y el lugar libre».
- **Predecir y comprobar.** Al escucharla el jueves, los 30 días de G5 empiezan de nuevo. Se borran G2 y G6, que suman 3 horas. Había 7 libres: 7 + 3 = 10. El dato coincide. No demuestra que 10 horas alcancen si la jornada se alarga, ni que con escuchar unos minutos hubiera sido suficiente: la escucharon entera.

---

## Caso B · Las entregas de libros

Un grupo de vecinos les lleva libros a personas que no pueden salir de su casa. Cada entrega la hace una sola persona. Un calendario le manda un recordatorio a las 9 del día anterior.

El lunes 30 de noviembre de 2026, el programa del calendario se actualizó a la versión 6.0. El martes 1 de diciembre, Efraín importó `entregas.csv`, el archivo con las entregas de diciembre. En el archivo, la fecha está escrita como día, mes y año:

| Fila | Fecha en el archivo |
|---|---|
| L1 | 05/12/2026 |
| L2 | 06/12/2026 |
| L3 | 09/12/2026 |
| L4 | 10/12/2026 |
| L5 | 11/12/2026 |
| L6 | 12/12/2026 |
| L7 | 12/12/2026 |
| L8 | 16/12/2026 |
| L9 | 19/12/2026 |
| L10 | 22/12/2026 |

Al terminar, el programa mostró: «10 filas leídas. 7 importadas. 3 salteadas por fecha imposible: L8, L9 y L10».

Las notas de la versión 6.0 dicen:

> **Dates.** Dates in imported files are now read as month/day/year, unless *Day first* is turned on in Settings.
>
> **Import report.** Rows with an impossible date are skipped and listed. All other rows are imported without a message.
>
> **Importing again.** A new import adds rows. It does not replace or delete existing ones.

Hoy es miércoles 2 a la mañana. Efraín abrió dos entregas en el calendario: L1 figura el 12 de mayo y L6, el 12 de diciembre. Nadie abrió las otras. Nadie miró cómo está *Day first*.

Datos del lugar:

- El enlace del calendario se iba a mandar hoy a las 18 a las diez personas que hacen las entregas.
- Las diez saben que tienen una entrega en diciembre. Esperan el calendario para saber qué día.
- Activar *Day first*, borrar lo importado y volver a importar lleva unos 20 minutos. Mirar después las diez en el calendario, otros 10.
- Llamar por teléfono a las diez lleva alrededor de una hora.
- El calendario tiene fondo celeste.

Olinda coordina el grupo. Decide, hoy antes de las 18, si se manda el enlace, si se corrige primero o si se avisa de otra manera.

En el grupo ya opinaron:

- Efraín: «Salió casi todo bien: entraron 7 de 10. Cargo a mano las 3 que faltan y mandamos el enlace».
- Otilia: «La actualización nos borró todas las entregas de diciembre».

1. **Leer la fuente con sus condiciones.** ¿Cómo leyó el programa las fechas y en qué condición las habría leído de otra manera? ¿Qué quiere decir que una fila se importe sin mensaje? Copiá las frases de las notas en las que te apoyás. Anotá algo que las notas no dicen y que te serviría.
2. **Escribir un hallazgo que se pueda reproducir.** Escribí el informe técnico para alguien que usa planillas y no conoce este programa. La pregunta es: según la regla de la versión 6.0, ¿cuántas de las diez entregas quedaron en su fecha? Van el material, los pasos, el resultado y qué no demuestra. Los pasos incluyen qué se hace con cada dato dudoso: uno que falta, viejo, repetido o justo en el límite. Tiene que notarse qué se vio en el calendario y qué se dedujo.
3. **Resumir para quien decide.** Escribile a Olinda un resumen de hasta siete frases.
4. **Contar el riesgo sin exagerar ni tranquilizar de más.** ¿Qué le pasa a la frase de Efraín y a la de Otilia? Mostralo con un dato y escribí cómo quedaría cada una. Después decí qué puede pasar si se manda el enlace así, a quién, y qué se hace mientras tanto y hasta cuándo: qué tiene que pasar para dar esa medida por terminada.
5. **Exponer, predecir y comprobar.** En un minuto, contale el resultado a Olinda y explicá una decisión que tomaste al contar, con la alternativa que descartaste. Ella objeta: «El programa avisó de tres. De las otras siete no dijo nada. ¿No será que están bien?». Contestale. Por último, predecí: alguien activa *Day first* y vuelve a importar el mismo archivo, sin borrar nada. ¿Cuántas entradas muestra el calendario y cuántas están en su fecha? Contá también las repetidas. Escribí los números y la razón antes de leer «Para comparar».

### Para comparar (B)

**Dato de las 11.** Alguien activó *Day first* y volvió a importar sin borrar. El calendario muestra 17 entradas. El 12 de diciembre hay cuatro. Sigue habiendo una el 12 de mayo, otra el 12 de junio, otra el 12 de septiembre, otra el 12 de octubre y otra el 12 de noviembre. ¿Acertaste? Explicá la coincidencia o la diferencia.

- **Leer la fuente.** Las leyó como mes, día y año («read as month/day/year»), salvo que *Day first* esté activado («unless *Day first* is turned on»). Que L1 figure en mayo muestra que no lo estaba. Importada sin mensaje quiere decir que la fecha existe, no que sea la correcta: solo se saltean las imposibles («Rows with an impossible date are skipped»). Las notas no dicen si la opción se apagó al actualizar, si el arreglo sirve para lo ya importado ni qué pasa con los recordatorios de fechas que ya pasaron. Cualquiera de esas, u otra que de verdad falte, sirve.
- **Un informe posible.**
  - **Qué se verifica.** Según la regla de la versión 6.0, ¿cuántas de las diez entregas quedaron en su fecha?
  - **Material.** `entregas.csv`, el mensaje de la importación del martes 1 de diciembre de 2026 y las notas de la versión 6.0. Copias guardadas junto con el informe.
  - **Pasos.** Abrí `entregas.csv`: tienen que verse 10 filas, de L1 a L10, con fecha en día, mes y año. En cada una, leé el primer número como mes y el segundo como día. Si el primer número pasa de 12, la fecha es imposible: anotá «salteada» y comprobá que figure en el mensaje. Si da la misma fecha que en el archivo, anotá «en su fecha». Si da otra, anotá cuál. Contá cada grupo.
  - **Resultado,** en otra hoja. 2 de 10 en su fecha: L6 y L7. 3 salteadas: L8, L9 y L10. 5 en otra fecha: L1 (12 de mayo), L2 (12 de junio), L3 (12 de septiembre), L4 (12 de octubre) y L5 (12 de noviembre).
  - **Qué no demuestra.** En el calendario se vieron solo L1 y L6, y coinciden con la regla. L2, L3, L4, L5 y L7 se dedujeron. Tampoco muestra por qué *Day first* no estaba activado.
- **También vale** contestar «8 de 10 no están en su fecha», si separa las 3 que faltan de las 5 que figuran en otro día.
- **Un resumen posible.** «Olinda, necesito que decidas hoy, antes de las 18, si mandamos el enlace del calendario o lo corregimos primero. Solo 2 de las 10 entregas de diciembre quedaron en su fecha. Tres no se cargaron y, según las notas del programa, otras cinco pasaron a otro mes sin aviso: vimos una, L1, en mayo. Quienes hacen esas ocho entregas no tendrían el recordatorio el día anterior, como esperan, y la primera es este sábado 5. Hoy abrimos dos de las siete importadas; faltan mirar cinco. Recomiendo activar *Day first*, borrar lo importado, importar de nuevo y mirar las diez antes de mandar el enlace: lleva una media hora. Si algo falla, llamamos por teléfono a las diez.»
- **No puede faltar** qué decide y hasta cuándo, 2 de 10, que hay cinco en otra fecha y no solo tres afuera, a quién le cambia y que cinco de las importadas no se abrieron. **Otras recomendaciones que valen:** llamar hoy a las diez y corregir el calendario con calma; o mandar el enlace mañana, si se avisa a quien hace la entrega del sábado, cuyo recordatorio sale el viernes a las 9. El color del calendario queda afuera.
- **El riesgo.** Efraín **tranquiliza de más**: importada no quiere decir en su fecha. «Entraron 7, pero solo 2 están en su día. Hay que corregir 8». Otilia **exagera**: no se borró nada. Dos están bien y el archivo original sigue entero. «Ocho de las diez entregas no figuran en su fecha, y se pueden volver a importar». Si se manda así, quien hace una de esas ocho entregas puede creer que no le toca o ir otro día, y la persona que espera el libro se queda sin la visita. No pasó todavía. Mientras tanto, no se manda el enlace hasta mirar las diez. Aun con las diez corregidas queda un riesgo: no se sabe si la opción se apaga con otra actualización.
- **Exponer.** Decisiones que se pueden explicar: contar «en su fecha» y no «importadas»; o separar lo visto de lo deducido. A Olinda: «El programa avisa cuando la fecha no existe. El 12 de mayo existe, así que no dijo nada. Abrimos L1 y está en mayo».
- **Predecir y comprobar.** La importación nueva suma 10 filas a las 7 que había: 17. En su fecha quedan 12: las 10 nuevas y las viejas L6 y L7, que ahora están repetidas. También vale «las 10 entregas están en su fecha, y dos aparecen repetidas». El dato coincide: el 12 de diciembre hay cuatro, y siguen las cinco en otro mes. No demuestra que cada persona vaya a recibir un solo recordatorio ni que la opción siga activada después de otra actualización.

---

## Caso B2 · Variante (otro día)

Un centro barrial organiza unas jornadas de talleres el sábado 28 de noviembre de 2026, de 10 a 18. Va a imprimir 300 folletos de 16 páginas. Hoy es jueves 26 y son las 16. El programa de la imprenta revisó el archivo y dejó este informe, que termina en «12 problems found»:

| Página | Qué tiene | Mensajes |
|---|---|---|
| 2 | Foto del edificio | `WARN`: 180 |
| 4 | Cuatro fotos de otros años | `WARN`: 190, 185, 170 y 160 |
| 5 | Tres fotos de otros años | `WARN`: 150, 190 y 195 |
| 9 | Horario y sala de los 14 talleres | `ERROR`: falta una tipografía |
| 12 | Dos logos | `WARN`: 120 y 110 |
| 15 | Plano para llegar a las salas, cargado como foto | `WARN`: 90 |

Las otras diez páginas no figuran en el informe. El número al lado de `WARN` son los puntos por pulgada de la imagen.

El manual del programa dice:

> **`WARN`.** The page will print. The image has fewer than 200 dots per inch and may look blurry.
>
> **`ERROR`.** The page will be left blank.
>
> **Reading the report.** The report has one line per image or font, so a page can appear more than once. The check does not compare the pages with your original document.

Datos del lugar:

- Si la impresión se confirma hoy antes de las 19, los folletos llegan el viernes a las 18. Si se confirma el viernes, llegan el sábado a las 14.
- El horario y la sala de cada taller no están publicados en otro lado.
- Reemplazar la página 9 por una imagen de esa misma página lleva 20 minutos, y pasar otra vez la revisión, 5.
- La imprenta puede sacar un ejemplar de prueba en 15 minutos, hasta las 19.
- No hay versiones más nítidas de las fotos ni del plano.
- El folleto tiene tapa amarilla.

Gladys coordina las jornadas. Decide, hoy antes de las 19, si se confirma la impresión y qué se corrige antes.

En el grupo ya opinaron:

- Hernán: «Doce problemas en 16 páginas: hay que suspender la impresión».
- Noelia: «Son avisos menores y se imprime igual. Confirmá ya».

1. **Leer la fuente con sus condiciones.** ¿Qué le pasa a una página con `WARN` y qué le pasa a una con `ERROR`? ¿Qué cuenta el 12 del final? Copiá las frases del manual en las que te apoyás. Anotá algo que el manual no dice y que te serviría.
2. **Escribir un hallazgo que se pueda reproducir.** Escribí el informe técnico para alguien que usa planillas y no conoce este programa. La pregunta es: ¿en cuántas de las 16 páginas hay algún mensaje, y cuántas van a salir en blanco? Van el material, los pasos, el resultado y qué no demuestra. Los pasos incluyen qué se hace con cada dato dudoso: uno que falta, viejo, repetido o justo en el límite.
3. **Resumir para quien decide.** Escribile a Gladys un resumen de hasta siete frases.
4. **Contar el riesgo sin exagerar ni tranquilizar de más.** ¿Qué le pasa a la frase de Hernán y a la de Noelia? Mostralo con un dato y escribí cómo quedaría cada una. Después separá lo que va a pasar si se confirma así de lo que solo puede pasar, y decí qué se hace mientras tanto y hasta cuándo: qué tiene que pasar para dar esa medida por terminada.
5. **Exponer, predecir y comprobar.** En un minuto, contale el resultado a Gladys y explicá una decisión que tomaste al contar, con la alternativa que descartaste. Ella objeta: «Once de los doce mensajes no frenan la impresión. ¿Para qué perder tiempo en una prueba?». Contestale. Por último, predecí: se reemplaza la página 9 por una imagen y se pasa otra vez la revisión. ¿Cuántos `ERROR` y cuántos `WARN` da? Escribí los números y la razón antes de leer «Para comparar».

### Para comparar (B2)

**Dato de las 16:30.** Con la página 9 reemplazada por una imagen, la revisión da 0 `ERROR` y 12 `WARN`. El nuevo es de la página 9: 140. ¿Acertaste? Explicá la coincidencia o la diferencia.

- **Leer la fuente.** Con `WARN` la página se imprime y la imagen puede verse borrosa («The page will print», «may look blurry»). Con `ERROR` queda en blanco («will be left blank»). El 12 cuenta mensajes, no páginas: hay una línea por imagen o tipografía («one line per image or font, so a page can appear more than once»). El manual no dice cuán borrosa se ve una imagen de 90 ni si las páginas sin mensaje están bien: aclara que no las compara con el original. Cualquiera de esas, u otra que de verdad falte, sirve.
- **Un informe posible.**
  - **Qué se verifica.** ¿En cuántas de las 16 páginas hay algún mensaje, y cuántas van a salir en blanco?
  - **Material.** El informe de la revisión del jueves 26 de noviembre de 2026 y el manual del programa. Copias guardadas junto con este informe.
  - **Pasos.** Abrí el informe: tiene que terminar en «12 problems found». Anotá las páginas que aparecen, una sola vez cada una, y contalas. Marcá aparte las que tienen algún `ERROR`: según el manual, esas quedan en blanco.
  - **Resultado,** en otra hoja. 6 de 16 páginas tienen algún mensaje: 2, 4, 5, 9, 12 y 15. Una sale en blanco: la 9. Las otras cinco se imprimen, con 11 imágenes que pueden verse borrosas.
  - **Qué no demuestra.** Cómo se van a ver esas imágenes en papel. Tampoco que las otras diez páginas estén iguales al original.
- **Un resumen posible.** «Gladys, necesito que decidas hoy, antes de las 19, si confirmamos los 300 folletos y qué corregimos antes. Así como está el archivo, la página 9 sale en blanco: es la que dice el horario y la sala de los 14 talleres, y eso no está en otro lado. Reemplazarla y revisar de nuevo lleva 25 minutos. Otras cinco páginas se imprimen con imágenes que pueden verse borrosas; la que importa es el plano de la 15, que tiene la calidad más baja, y todavía no sabemos si se lee. Recomiendo arreglar la 9, pedir un ejemplar de prueba, que tarda 15 minutos, mirar la 9 y la 15 y confirmar antes de las 19. Si lo dejamos para mañana, los folletos llegan el sábado a las 14, con las jornadas empezadas.»
- **No puede faltar** qué decide y hasta cuándo, que la 9 sale en blanco y qué tiene, que el resto se imprime y que no se sabe si el plano se lee. **Otras recomendaciones que valen:** arreglar la 9 y confirmar sin prueba, si decís qué queda sin mirar; o imprimir aparte una hoja con los horarios. Confirmar mañana se puede elegir solo si contás que llegan con las jornadas empezadas. El color de la tapa queda afuera.
- **El riesgo.** Hernán **exagera**: son 12 mensajes en 6 páginas, y cinco de ellas se imprimen. «Una de las 16 páginas sale en blanco y se puede arreglar hoy». Noelia **tranquiliza de más**: con `WARN` la página se imprime, pero el plano puede no leerse, y además hay un `ERROR`. «Casi todo se imprime, menos la página 9, que tiene los horarios». Lo que va a pasar, según el manual: 300 folletos sin horarios. Lo que puede pasar: que el plano no se lea. Mientras tanto no se confirma hasta arreglar la 9 y mirar la prueba. Aun con eso queda un riesgo: nadie comparó las otras diez páginas con el original.
- **Exponer.** Decisiones que se pueden explicar: contar páginas y no mensajes; o separar la que sale en blanco. A Gladys: «Es cierto que once no la frenan. El que falta deja en blanco la página de los horarios. Y de los once, uno es el plano. La prueba son 15 minutos y todavía llegamos a las 19».
- **Predecir y comprobar.** Al sacar la tipografía que faltaba, `ERROR` pasa a 0. Si predijiste 11 `WARN`, falta algo: la página 9 ahora es una imagen y también se revisa. Si predijiste 12, tenías que decir por qué: que la imagen nueva podía tener menos de 200. Las dos predicciones valen si explicás la diferencia o la coincidencia. El dato no demuestra que los horarios se lean bien en papel ni que en la imagen no falte un taller.

---

> Casos ficticios escritos para Paths To, con la misma licencia que el resto del material (CC BY-SA 4.0).
