# Cotejá la respuesta con el informe (115 min)

**Ayuda permitida: sin ayuda para marcar y decidir.** Para entender el inglés podés usar las tablas de abajo, un diccionario o un traductor. Si traducís, volvé siempre a la oración en inglés: el pasaje se copia de ahí. Podés cortar entre una parte y otra.

La fuente es el informe [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si la página no abre, o si cambió y no encontrás algo, usá la [copia del 22 de junio de 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si tampoco abre, hacé la parte 3, que trae su propia fuente, y volvé a las otras cuando puedas.

| En el informe | Qué quiere decir |
|---|---|
| *outage* | Un corte del servicio. |
| *data center*, *location* | Un lugar con computadoras que atienden pedidos. |
| *online*, *offline* | Funcionando y conectado, o fuera de línea. |
| *deploy*, *rollout* | Poner un cambio en funcionamiento, de a un lugar por vez. |
| *older architecture* | El diseño anterior. |
| *busiest locations* | Los lugares con más actividad. |
| MCP | El nombre interno de los 19 centros de datos con el diseño nuevo. |
| *spines* | Equipos que conectan todo adentro de esos centros. |
| *revert* | Deshacer un cambio. |
| *dry-run* | Un ensayo que muestra qué haría un cambio, sin aplicarlo. |
| *by 10:00* | A las 10:00 o antes. |
| *only*, *other*, *not*, *until* | Solo, otro u otros, no, hasta. |

Para buscar una palabra en la página, usá Ctrl+F (Cmd+F en Mac). En el teléfono, la opción «Buscar en la página» del navegador.

## 1. Tres frases que quedaron pendientes (25 min)

En la clase 10 marcaste una respuesta **ficticia** sobre este corte. Tres de sus frases traían un dato falso, puesto por nosotros. Son estas:

- **Frase 3.** «A las 06:58 ya funcionaban otra vez todos los centros [*Introduction*].»
- **Frase 5.** «El cambio se aplicó sin que otros ingenieros lo revisaran [*Technical description*].»
- **Frase 6.** «Esos 19 centros son la mitad de la red, y por eso el corte afectó a la mitad de los pedidos [*Incident timeline and impact*].»

Para cada una, encontrá el pasaje que la refuta.

| Frase | Dónde buscar | Qué buscar |
|---|---|---|
| 3 | «Introduction», primer párrafo | Las horas |
| 5 | «Technical description of the error and how it happened», segundo párrafo | `review` (revisar) |
| 6 | «Incident timeline and impact», debajo del primer gráfico | `%` |

En papel, copiá **no más de diez palabras** en inglés de cada pasaje, contá qué dice y corregí la frase. En la 6, separá las dos mitades: una está en el informe.

**Para retomar:** guardá los tres pasajes y las tres frases corregidas.

## 2. Una respuesta nueva (60 min)

Tu cooperativa va a cambiar la configuración de todos sus equipos de red. Tiene equipos viejos y equipos nuevos, y mañana tenés que proponer en qué orden se aplica el cambio. Le pediste a un asistente que te cuente el corte de Cloudflare, con la sección de donde sale cada cosa.

La respuesta es **ficticia**. La escribimos para esta clase y **pusimos errores en algunas frases**. No la uses como fuente sobre el corte.

> «(1) El corte no fue un ataque [*Introduction*]. (2) El servicio siguió funcionando en todo el mundo: el informe dice que “Cloudflare continued to operate normally” [*Introduction*]. (3) El cambio llegó primero a los 19 centros con el diseño nuevo y después al resto [*Incident timeline and impact*]. (4) A los ingenieros les costó llegar a los centros afectados, y usaron procedimientos de respaldo [*Incident timeline and impact*]. (5) El primero en avisar del problema fue un cliente [*Incident timeline and impact*]. (6) El pedido de cambio incluía un ensayo previo [*Background*]. (7) Cuando publicó el informe, la empresa ya había terminado las mejoras para que no se repita [*Remediation and follow-up steps*]. (8) Ningún cliente perdió datos [*Introduction*]. (9) Por eso, conviene que tu cooperativa deje los equipos nuevos para el final.»

**Antes de abrir el informe**, anotá para cada frase del 1 al 8 qué marca esperás: lo dice, lo contradice o no lo dice.

Después abrilo y cotejá. Esta tabla te dice por dónde empezar. Si no encontrás algo en la sección citada, buscalo en el resto de la página.

| Frase | Por dónde empezar | Palabras para buscar |
|---|---|---|
| 1 | El tercer párrafo de «Introduction» | `attack` (ataque) |
| 2 | El segundo párrafo de «Introduction» | `normally` |
| 3 | Las tres primeras horas de la lista | `location` |
| 4 | El párrafo anterior a la lista de horas | `engineers` |
| 5 | La lista de horas completa | `customer` (cliente), `alert`, `detect` |
| 6 | La sección citada | `dry-run` |
| 7 | Los tres puntos de la sección y el párrafo de «Conclusion» | `working on`, `will` |
| 8 | La sección citada | `data`, `lost`, `loss` (perdido, pérdida) |

Completá esta tabla:

| Frase | Marca | Pasaje, o dónde busqué | Frase corregida |
|---|---|---|---|

- Copiá solo las palabras que deciden, no más de diez.
- Leé la oración entera antes de marcar.
- Si la sección citada no es la correcta, anotá cuál es.
- En la 5 y la 8, leé lo que haga falta para decidir entre «no lo encontré» y «no lo dice». Podés saltear los bloques de código.

Para terminar:

1. **La frase 9.** ¿En qué dato se apoya? ¿Qué le pasa después de cotejarlo? Buscá en «Process», dentro de «Remediation and follow-up steps», qué dice el informe sobre el orden.
2. **Tu versión.** Escribí la respuesta corregida en cinco o seis líneas, solo con lo que el informe dice, y con la sección de cada dato.

**Para retomar:** guardá la predicción, la tabla y tu versión.

## 3. Un caso nuevo (20 min)

Caso **ficticio**. Querés alquilar un equipo de sonido para un cumpleaños: 60 personas, en un patio, el sábado a la noche. Estas son las condiciones **completas** del negocio:

> 1. El alquiler es por día. Cada día va desde que se retira el equipo hasta las 12 del mediodía siguiente.
> 2. El equipo alcanza para salones de hasta 100 personas. Al aire libre hay que sumar el segundo parlante, que se cobra aparte.
> 3. Se reserva con una seña. La devolvemos si cancelan con más de 48 horas.
> 4. El traslado corre por cuenta de quien alquila.

Un asistente te contesta:

> «(A) El equipo te alcanza, porque es para 100 personas y son 60 [condición 2]. (B) Si lo retirás el sábado a las 17 y lo devolvés el domingo a las 11, pagás un solo día [condición 1]. (C) Si cancelás, te devuelven la seña [condición 3]. (D) Te lo llevan a tu casa [condición 4]. (E) Incluye dos micrófonos [condición 2]. Ya podés pagar la seña.»

Decidí qué hacés antes de pagar. Entregá tus marcas con sus pasajes y tres o cuatro líneas que lo justifiquen.

## 4. Contrastar (10 min)

En el sitio, pegá o resumí tus respuestas de las tres partes, con la predicción. Antes de abrir la resolución, anotá de qué marca estás menos seguro o segura y por qué. Después compará. Donde no coincidan, volvé al informe y leé la oración entera.

> **Fuente:** el [informe de Cloudflare](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) es de Tom Strickx y Jeremy Hartman, sin licencia abierta: se enlaza, se citan frases breves y se cuenta con palabras propias. Las respuestas ficticias, el caso del equipo de sonido y las consignas son propios.
