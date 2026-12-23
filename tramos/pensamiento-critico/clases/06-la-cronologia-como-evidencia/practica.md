# La cronología de un corte real (155 min)

**Ayuda permitida: sin ayuda para ordenar y decidir.** Para entender el inglés podés usar la tabla de abajo, un diccionario o un traductor. Alcanza con papel y lápiz. Podés cortar entre una parte y otra.

| En los textos | Qué quiere decir |
|---|---|
| *deploy*, *rollout* | Poner un cambio en funcionamiento, de a un lugar por vez. |
| *spines* | Equipos de red que unen las partes de un data center (un lugar con computadoras que atienden pedidos). |
| *router* | Un equipo que decide por dónde va el tráfico. |
| *root cause* | La causa de fondo. |
| *revert*, *rollback* | Deshacer un cambio y volver a lo anterior. |
| MCP | El nombre interno de los 19 data centers con el diseño nuevo. |

## Leer y juntar las horas (35 min)

Abrí el informe [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Leé la introducción y la lista de horas de «Incident timeline and impact». Lo que está antes de la lista es técnico: leelo por arriba.

Antes de armar nada, anotá tu predicción: **¿cuántas de las horas de la introducción están también en la lista, y contando lo mismo?**

Después copiá en una hoja cada hora que encuentres y dónde está. Usá UTC, como el informe.

**Para retomar:** guardá la lista de horas y la predicción.

## Armar la tabla (35 min)

Una fila por cada hecho. Si dos partes del informe dan la misma hora, poné una fila para cada una.

| Hora UTC | Qué pasó, con tus palabras | Dónde lo dice | Qué no dice |
|---|---|---|---|

- En **Dónde lo dice**, poné «introducción» o «cronología».
- En **Qué no dice**, escribí un dato que alguien podría suponer a partir de esa fila y que no está.
- Sumá al menos un hecho **sin hora** y anotá entre qué filas va.

Al final, escribí una línea sobre todas las filas: ¿dice el informe quién o qué guardó cada hora?

**Para retomar:** guardá la tabla sin corregirla. Si después cambiás algo, tachalo y dejá las dos versiones.

## Sumar otra fuente (20 min)

Durante el corte, la empresa publicó avisos en su [página de estado](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). La página puede mostrar las horas de tu zona. Fijate cuál usa y pasalas a UTC.

Agregá a tu tabla los avisos desde *Investigating* hasta *Resolved*. En cada uno separá la hora en que se publicó de la hora del hecho que cuenta, si la da.

Marcá dos lugares donde la página y el informe den horas cercanas pero distintas. Para cada uno, escribí si hablan del mismo hecho.

**Para retomar:** guardá la tabla con las dos fuentes.

## Las 06:58 (15 min)

Poné juntas las filas de las 06:58 y las 06:57. Escribí:

1. Qué dice cada una, sin decidir cuál tiene razón.
2. Dos maneras en que las dos frases del informe podrían ser ciertas.
3. Qué registro lo resolvería.

Después mirá el gráfico *HTTP requests globally*, que está debajo de la lista. Antes de abrirlo, anotá qué esperás ver cerca de las 07:00. Escribí **qué muestra y por qué alcanza o no** para decidir.

**Para retomar:** guardá las tres respuestas y lo que viste en el gráfico.

## Poner a prueba seis frases (20 min)

Para cada frase, escribí si tu tabla **la sostiene**, **la contradice** o **no alcanza**, y con qué fila.

1. «El corte empezó apenas pusieron el cambio en el primer lugar».
2. «Entre el inicio del corte y el final de los reverts pasaron 75 minutos».
3. «La empresa tardó cinco minutos en darse cuenta».
4. «Una vez que empezaron a deshacer el cambio, el problema no volvió».
5. «A las 07:20 ya funcionaban los 19 centros».
6. «El cambio de las 06:27 causó el corte». Decidilo solo con el orden de las horas.

## Un caso nuevo (20 min)

Caso **ficticio**. En la pileta del club Los Ceibos se paró la bomba. Hay tres papeles:

- **El tablero de la bomba** guardó: «09:10, bomba detenida». Pegado al lado hay un papel de ese mismo día: «Ojo, este reloj adelanta 12 minutos».
- **Un mensaje del encargado**, enviado a las 09:05 desde un teléfono en hora: «La bomba está parada, voy para allá».
- **El cuaderno de la guardavidas**, escrito al terminar el turno: «A eso de las 9 el agua se puso turbia. Después se paró la bomba».

El club publicó: «Avisamos antes de que la bomba se detuviera. El agua turbia fue la causa». Armá la cronología y decidí qué se puede decir de cada una de esas dos frases.

## Contrastar (10 min)

En el sitio, pegá o resumí tu tabla, lo que escribiste sobre las 06:58, las seis frases y el caso nuevo. Antes de abrir la resolución, elegí la fila de la que tenés más dudas y escribí por qué. Después compará.

> **Fuente:** el informe es de Tom Strickx y Jeremy Hartman, Cloudflare, y los avisos son de Cloudflare Status. Ninguno tiene licencia abierta. Se enlazan; las consignas son propias.
