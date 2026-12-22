# Un informe de ejemplo y uno real (155 min)

**Ayuda permitida: sin ayuda para ubicar los datos.** Para entender el inglés podés usar las tablas de palabras, un diccionario o un traductor. Trabajá en papel. Podés cortar entre una parte y otra.

Usá esta ficha en todos los casos:

| Pregunta | Qué dice, con tus palabras | En qué parte está | Cómo lo sabe |
|---|---|---|---|
| Impacto | | | |
| Causa | | | |
| Detección | | | |

En **Cómo lo sabe** poné «muestra de dónde sale», «lo estima», «lo afirma» o «no lo dice». Si una fila tiene dos datos, dividila.

## 1. El informe de ejemplo (45 min)

El [apéndice D de *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/) está en inglés y es **ficticio**: el libro lo trae para mostrar cómo se escribe un *postmortem*. Un buscador de palabras en las obras de Shakespeare deja de funcionar el día en que aparece un soneto desconocido.

| En el informe | Qué quiere decir |
|---|---|
| *outage* | El servicio deja de funcionar. |
| *queries* | Búsquedas que hace la gente. |
| 1.21B | En inglés, *billion* son mil millones: 1210 millones. |
| *revenue* | El dinero que entra. |
| *trigger* | Lo que puso en marcha la falla ese día. |
| *HTTP 500s* | Respuestas de error que manda el servicio. |
| *on-call* | La persona de guardia. |
| *pager*, *paged* | El aparato o la app que avisa a esa persona, y el aviso. |
| *cascading failure* | Cae una parte, las demás reciben su trabajo y caen también. |
| *resource leak* | El programa toma algo limitado de la máquina y no lo devuelve. |

Leé desde «Date» hasta «Detection». Salteá «Action Items» y «Lessons Learned». Después leé «Timeline» desde las 14:51 hasta las 15:18 y buscá más abajo las líneas en mayúsculas. No hace falta entender cada paso.

1. Completá la ficha. El informe pone «Trigger» aparte: anotalo debajo de la causa, sin mezclarlos.
2. En «Timeline» aparecen las 14:54, 14:55, 15:01 y 15:18. Escribí qué pasa en cada una y cuál de las tres preguntas ayuda a responder. Puede haber alguna que no responda ninguna.
3. El resumen dice cuánto duró la caída. Anotá qué dos líneas de «Timeline» usarías para revisarlo y qué resultado esperás. Después hacé la cuenta.

**Para retomar:** guardá la ficha, las cuatro horas y la cuenta.

## 2. Un informe real (60 min)

Volvé al informe de la clase 1: [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Cloudflare es una empresa por la que pasan los pedidos de muchos sitios web. Esta vez vas a leer más que la introducción.

Antes de abrirlo, escribí tu predicción: **¿cuál de los tres datos va a estar mejor respaldado y cuál peor? ¿Por qué?**

| En el informe | Qué quiere decir |
|---|---|
| *data center*, *location* | Un lugar con computadoras que atienden pedidos. |
| *prefix* | Un grupo de direcciones de internet vecinas. |
| *advertise*, *withdraw* | Avisar a las otras redes que a esas direcciones se llega por acá, y dejar de avisarlo. Sin el aviso, nadie encuentra el camino. |
| BGP | El sistema con el que las redes se pasan esos avisos. |
| *policy*, *term* | Las reglas que deciden qué se avisa, y cada renglón de esas reglas. Se leen en orden. |
| *deploy*, *rollout* | Poner en marcha un cambio, muchas veces de a un lugar por vez. |
| MCP, *spines* | MCP es el nombre que le dan a su diseño nuevo de *data center*. *Spines* son los equipos que conectan todo adentro. |
| *revert* | Deshacer un cambio. |

Leé, en este orden:

- «Introduction».
- «Incident timeline and impact», completa, con sus gráficos.
- «Technical description of the error and how it happened»: los dos primeros párrafos. Salteá el código y leé desde «As this term is now before» hasta el final de la sección. No hace falta entender cada término.
- «Remediation and follow-up steps»: solo «Process».

Mientras leés:

1. Completá la ficha.
2. Elegí tres horas de la cronología. Para cada una, escribí qué pregunta ayuda a responder y qué **no** demuestra.
3. Si no encontrás un dato, anotá en qué partes lo buscaste, hasta dónde se puede llegar con lo que sí está y qué preguntarías.
4. Mirá los dos gráficos. Escribí qué parte de la ficha apoyan y qué les falta para revisar las cifras del texto.

Compará el resultado con tu predicción y anotá qué te sorprendió.

**Para retomar:** guardá la predicción, la ficha y las tres horas.

## 3. Los dos, lado a lado (15 min)

Contestá en pocas líneas:

- ¿Qué dato es más fácil de encontrar en uno que en el otro? ¿A qué se debe?
- Alguien quiere mostrar que «los sistemas automáticos detectan las caídas en un minuto» y cita el apéndice D. ¿Qué le dirías?

## 4. Un caso nuevo (25 min)

Informe **ficticio** de un centro de jubilados:

> **Qué pasó.** El contestador donde la gente deja su pedido de turno dejó de grabar.
>
> **Causa.** Por esta falla, unas 30 personas no pudieron pedir turno.
>
> **Detección.** El jueves a las 16:00, el técnico detectó que la memoria estaba llena. El aparato no borra solo los mensajes viejos y nadie del centro lo sabía.
>
> **Solución.** El técnico borró los mensajes. A las 16:20 el contestador volvió a grabar.
>
> **Agradecimientos.** A Norma, que el martes al mediodía vino a decirnos que llamaba y no podía dejar mensaje.

Hacé la ficha y agregá las dos preguntas que le harías al centro.

## 5. Contrastar (10 min)

En el sitio, pegá o resumí las tres fichas y tus respuestas. Antes de abrir la resolución, marcá la fila de la que estás menos seguro o segura y escribí por qué. Después compará. Donde no coincidan, volvé al informe y buscá la frase.

> **Fuente:** el apéndice D es de [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), de Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). El informe de Cloudflare es de Tom Strickx y Jeremy Hartman, sin licencia abierta. Los dos se enlazan y se cuentan con palabras propias. Las consignas y el caso del centro son propios.
