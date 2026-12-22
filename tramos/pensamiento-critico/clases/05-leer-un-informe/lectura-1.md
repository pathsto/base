# Tres preguntas para cualquier falla (8 min)

Cuando algo falla, muchas organizaciones escriben un informe que cuenta qué pasó. En el oficio se lo llama *postmortem*. Puede ser largo y estar lleno de palabras técnicas. Para empezar a leerlo alcanza con tres preguntas:

- **Impacto** (*impact*): ¿qué les pasó a las personas o a la actividad, a cuántas y durante cuánto tiempo?
- **Causa** (*root cause*): ¿por qué falló?
- **Detección** (*detection*): ¿quién o qué notó primero que algo andaba mal, y cuándo? Puede ser una persona o una alarma.

## Un caso resuelto

Informe **ficticio** de un club:

> El jueves la pileta climatizada amaneció fría. Suspendimos las clases de 7 a 11 y 64 personas se quedaron sin nadar. La caldera estaba apagada desde la tarde anterior: después de cambiar el medidor de gas, nadie volvió a abrir la llave. Nos dimos cuenta a las 7, cuando el primer grupo tocó el agua. A las 8:30 encontramos la llave cerrada.

| Pregunta | Qué dice el informe | Por qué va ahí |
|---|---|---|
| Impacto | 64 personas se quedaron sin nadar, de 7 a 11. | Cuenta qué les pasó a las personas y durante cuánto tiempo. |
| Causa | La llave de gas quedó cerrada después del cambio de medidor. | Explica por qué se apagó la caldera. |
| Detección | A las 7, el primer grupo tocó el agua fría. | Es el primer momento en que alguien nota el problema. |

Quedaron tres cosas afuera de la tabla, y cada una se confunde con una fila:

- **«La pileta amaneció fría»** es la falla. El impacto es lo que esa falla le hizo a la gente. Si la pileta se hubiera enfriado un día sin clases, la falla sería la misma y el impacto, otro.
- **«Desde la tarde anterior»** dice cuándo empezó. En ese momento nadie lo había notado, según el informe.
- **«A las 8:30»** dice cuándo encontraron la causa. A esa hora ya hacía una hora y media que sabían que había un problema.

Fijate que hay una hora para el comienzo, otra para la detección y otra para el hallazgo de la causa. Un informe puede traer las tres, y las tres pueden ser correctas. Para ubicar un dato, preguntá **qué pregunta responde**. No alcanza con que sea una hora o un número.

> **Fuente:** la definición de detección está adaptada de las preguntas de «Detection» en [Incident response/Full report template](https://wikitech.wikimedia.org/wiki/Incident_response/Full_report_template), de la comunidad de Wikitech, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. La idea de impacto como efecto sobre las personas o la actividad se cuenta con palabras propias a partir del [apéndice D de *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es).
