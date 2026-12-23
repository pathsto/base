# Alcance e impacto (8 min)

Esta es la última clase del tramo. Vas a cerrar tu informe, escribir otro con reloj y ensayar el oral. Lleva unas cinco horas y cuarto. Podés repartirla en cuatro sesiones:

- Hasta el tercer chequeo: 64 minutos.
- El aviso y tu informe: 110 minutos, o 40 y 70 si cortás después del aviso.
- El informe en vivo y el ensayo del oral: 76 minutos, o 45 y 31.
- Las notas con errores, los casos nuevos y la entrega: 65 minutos.

Empezamos por dos preguntas que se mezclan seguido:

- **Alcance** (*scope*): ¿a quién o a qué llega el problema, y en qué condición?
- **Impacto** (*impact*): a quien le llega, ¿qué le pasa?

Un problema puede llegar a mucha gente y molestar poco. Otro puede llegar a tres personas y arruinarles el mes.

## Un caso resuelto

Caso ficticio. Una escuela de música da los turnos con un programa. El lunes 2 de noviembre de 2026 mandó 200 recordatorios para las clases del miércoles 4. Alguien los revisó y encontró dos cosas:

| | Alcance | Impacto |
|---|---|---|
| **Aula equivocada** | 180 de los 200 recordatorios | Quien llega ve el aula correcta en el cartel de la entrada |
| **Turno repetido** | 3 de las 200 personas: su turno ya era de otra | Se quedan sin clase. El próximo turno libre es dentro de tres semanas |

Gema coordina la escuela y hoy tiene tiempo para resolver una de las dos. Le escriben:

> Gema, necesito que decidas qué resolvemos hoy. A 3 de las 200 personas el programa les dio un turno ocupado: si no les avisamos, el miércoles vienen y se quedan sin clase, y el próximo lugar es en tres semanas. Además, 180 recordatorios tienen mal el aula, pero el cartel de la entrada muestra la correcta. Recomiendo llamar hoy a las tres.

Fijate que cada problema trae sus dos respuestas. Con el 180 solo, Gema habría empezado por el aula. Con «se quedan sin clase» solo, podría creer que les pasa a todos.

El orden no sale del número más grande ni de la palabra más fuerte. Sale de juntar las dos cosas con los datos del lugar. Si no hubiera cartel y las aulas estuvieran en otro edificio, el aula equivocada pesaría mucho más.

## La palabra «Impact» en un aviso

Los avisos de seguridad de Mozilla traen un nivel: *critical*, *high*, *moderate* o *low*. Según su clave, el nivel combina **qué permite hacer la falla** y **qué hace falta para que ocurra**. *Moderate*, por ejemplo, es para fallas que serían más graves si no pidieran una configuración poco común o pasos complicados o improbables. *Low* es para fallas menores, como «minor data leaks», fugas chicas de datos.

El nivel no dice:

- **A cuántos de tus equipos llega.** Eso lo averiguás con el producto, la versión y la condición. «Solo en Android» habla del alcance.
- **Qué pasa en tu lugar.** Eso depende de para qué se usa cada equipo.

Por eso «es *high*, así que están todos en riesgo» mezcla las dos preguntas. Y «es *low*, así que no nos importa» contesta sin haber mirado.

> **Fuente:** los niveles salen de [Impact key](https://www.mozilla.org/en-US/security/advisories/), de Mozilla, consultado el 22 de diciembre de 2026, [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, traducción y comentario. La separación entre alcance e impacto, como se usa acá, y el caso son propios.
