# Tres fichas para comparar

Tus palabras pueden ser otras. Lo que tiene que coincidir es qué pregunta responde cada dato y dónde está.

## 1. El informe de ejemplo

| Pregunta | Qué dice | En qué parte está | Cómo lo sabe |
|---|---|---|---|
| Impacto | Se perdieron unos 1210 millones de búsquedas. | «Impact» | Lo estima, y no explica cómo. |
| Impacto | No afectó los ingresos. | «Impact» | Lo afirma. |
| Impacto | Duró 66 minutos. | «Summary» | Lo afirma, y se puede revisar con «Timeline». |
| Causa | Se juntaron una carga excepcional y un *resource leak* que aparecía al buscar una palabra que no estaba en las obras. | «Root Causes» | Lo afirma. A las 15:18, «Timeline» cuenta que lo encontraron en los logs (los registros de los programas) y lo confirmaron en el código. |
| Detección | El sistema de monitoreo notó muchas respuestas de error y avisó a la guardia. | «Detection». La hora, 14:55, está en «Timeline». | Lo afirma. No muestra el aviso. |

**Trigger:** un aumento repentino del tráfico activó un defecto que ya estaba. Va aparte, porque dice qué puso en marcha la falla ese día.

Si en la causa anotaste «muestra de dónde sale» por la línea de las 15:18, también está bien. Nombra dos cosas que se podrían pedir: los logs y el código.

**Las cuatro horas:**

- **14:54.** Empieza la caída. Sirve para el impacto: desde cuándo.
- **14:55.** La persona de guardia recibe los avisos. Detección.
- **15:01.** Declaran el incidente y se organizan. No responde ninguna de las tres: ya lo habían detectado y todavía no sabían la causa. Sirve para saber cuánto tardaron en coordinarse.
- **15:18.** Encuentran el *resource leak*. Es el hallazgo de una parte de la causa. No es la detección.

**La cuenta.** De las 14:54 a las 16:00, cuando el informe marca el fin de la caída, hay 66 minutos. Coincide. Muestra que el informe es coherente consigo mismo en ese dato. Las 15:36 están en mayúsculas y pueden confundir: a esa hora la caída estaba mitigada, es decir, el daño ya era menor, pero todavía no había terminado.

## 2. El informe real

| Pregunta | Qué dice | En qué parte está | Cómo lo sabe |
|---|---|---|---|
| Impacto | Según dónde estuvieras, quizá no podías entrar a sitios que dependen de Cloudflare. | «Introduction» | Lo afirma. |
| Impacto | El corte afectó al 50 % de los pedidos, aunque los 19 *data centers* que fallaron son el 4 % de la red. | «Incident timeline and impact», después de la cronología | Lo afirma. El gráfico muestra la caída, pero el eje vertical no tiene números. |
| Impacto | Desde las 06:27 hasta, como muy tarde, las 07:42 UTC. En el medio fueron volviendo. | «Introduction» y cronología | Lo afirma. |
| Impacto | Cuántas personas, cuántos sitios y cuánto dinero. | Buscado en las cuatro partes | No lo dice. |
| Causa | Un cambio en las reglas que deciden qué direcciones se avisan a otras redes dejó unos renglones en mal orden. Se dejó de avisar un grupo importante y esos lugares quedaron inaccesibles. | «Incident timeline and impact», antes de la cronología, y «Technical description» | Muestra de dónde sale: publica los renglones del cambio. |
| Causa | El cambio se aplicaba por etapas, pero los *data centers* del diseño nuevo recién entraban en la última. Por eso no vieron el error antes. | «Technical description», segundo párrafo, y «Process» | Lo afirma. |
| Detección | Quién o qué lo notó, y a qué hora. | Buscado en las cuatro partes. Tampoco está en el resto. | **No lo dice.** |

**Los 19 *data centers* fuera de línea** son la falla. El impacto es lo que les pasó a quienes querían entrar a esos sitios. Si los anotaste aparte, o al lado del impacto para mostrar el alcance, está bien.

**El 50 %.** Si pusiste «muestra de dónde sale» por el gráfico, también está bien, siempre que hayas anotado su límite: se ve que hubo una caída, pero sin números en el eje vertical no se puede comprobar la cifra.

**La detección.** A las 06:32 la empresa declaró un incidente interno. Para declararlo ya tenía que saber que algo andaba mal. Entonces, si las horas están bien, lo notaron entre las 06:27 y las 06:32. Hasta ahí se puede llegar. El informe no dice si avisó una alarma, alguien del equipo o un cliente. Preguntaría: ¿quién o qué avisó primero, y a qué hora?

Dos respuestas tientan y no sirven:

- **«06:32, detección».** Es la hora en que lo declararon. En el informe de ejemplo viste que esos momentos pueden estar separados: 14:55 y 15:01.
- **«06:58, porque ahí lo descubrieron».** A las 06:58 encontraron y entendieron la causa. A las 06:51 ya habían hecho un cambio para confirmarla. En la cronología, las dos horas hablan de la causa. La introducción agrega otro hecho a las 06:58, la vuelta del primer *data center*, y ese dato sirve para el impacto.

**Tres horas posibles.** Si elegiste otras, revisá que la razón sea del mismo tipo.

- **06:27.** Impacto: empieza el corte. También apoya la causa, porque es cuando el cambio llega a esos lugares. Que las dos cosas coincidan no la demuestra por sí solo. La explicación del orden de las reglas es la que une una con otra.
- **06:32.** Pone un límite a la detección. No demuestra que lo hayan notado en ese minuto ni cómo.
- **07:42.** Impacto: terminan de deshacer el cambio y, según la introducción, a esa hora ya andaban todos los *data centers*. No dice cuándo volvió cada uno.

**Los gráficos.** Apoyan el impacto: se ve cuándo bajan los pedidos y cuándo vuelven. No alcanzan para comprobar el 50 % ni dicen por qué bajaron. Que el segundo tenga marcada la hora del cambio ayuda a comparar, y esa marca la puso la empresa.

**La predicción.** No hay una correcta. Si esperabas que lo más flojo fuera la causa, por ser lo más técnico, acá es lo más detallado, y falta algo que parece sencillo. Que una parte esté muy bien explicada no dice nada de las otras.

## 3. Lado a lado

- La detección. El informe de ejemplo tiene un renglón para ella y el de Cloudflare no. Cuando hay un renglón propio, el hueco queda a la vista si nadie lo completa. También vale otra diferencia si la mostrás en los dos textos.
- El apéndice D es ficticio. Sirve para aprender a leer y no prueba qué pasa en la realidad. Aunque fuera real, sería un solo caso.

## 4. El centro de jubilados (caso ficticio)

| Pregunta | Qué dice | En qué parte está | Cómo lo sabe |
|---|---|---|---|
| Impacto | Unas 30 personas no pudieron pedir turno. | «Causa» | Lo estima, y no explica cómo. |
| Impacto | Hasta el jueves a las 16:20. No dice desde cuándo. Como muy tarde, el martes al mediodía, porque a Norma ya le había pasado. | «Solución» y «Agradecimientos» | El final lo afirma. El comienzo no lo dice. |
| Causa | Se llenó la memoria: el aparato no borra solo los mensajes viejos y nadie lo sabía. | «Detección» | Lo afirma. Lo vio el técnico. |
| Detección | Norma avisó el martes al mediodía que no podía dejar mensaje. | «Agradecimientos» | Lo afirma. |

**Los títulos engañan.** Debajo de «Causa» está el impacto. Debajo de «Detección» está la causa, y hasta usa el verbo *detectó*. La detección quedó en los agradecimientos.

**Importa para decidir.** Si la detección fuera el jueves a las 16:00, el problema se habría resuelto en veinte minutos. Con el aviso de Norma, pasaron más de dos días. Leído del primer modo, el centro reaccionó enseguida. Leído del segundo, hay que revisar qué pasa cuando alguien avisa.

**Dos preguntas que ayudan:**

- ¿De dónde salen las 30 personas? Si el contestador no grababa, sus llamadas no quedaron ahí. Quizá las contó la telefónica o se quejaron después.
- ¿Qué hicieron con el aviso de Norma entre el martes y el jueves?

También sirve preguntar cuándo se grabó el último mensaje: así sabrían desde cuándo falló.

> **Fuente:** los datos del ejemplo salen del [apéndice D de *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Los del caso real, de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, sin licencia abierta. Se cuentan con palabras propias. Las fichas son de esta clase, no de los informes.
