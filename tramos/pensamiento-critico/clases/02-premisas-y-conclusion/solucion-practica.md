# Una reconstrucción de referencia

Compará qué sostiene a qué. Las palabras pueden ser otras.

## 1. Qué se sabe y qué hay que aceptar

El informe da por sabido que el buscador se cayó. Te pide aceptar **por qué**: que fue por dos factores juntos.

Si pusiste «el buscador se cayó» como conclusión, tomaste el hecho que se explica. Nadie lo discute.

## 2. La ficha

| | Renglón | Oración |
|---|---|---|
| P1 | Cuando una búsqueda falla porque la palabra no está en el corpus, el programa pierde un recurso. | 1 |
| P2 | El soneto nuevo tenía una palabra que no aparecía en ninguna obra anterior. | 2 |
| P3 | Esa era la palabra que la gente buscaba. | 2 |
| P4 | La carga fue excepcionalmente alta. | 1 |
| P5 | En condiciones normales, las caídas por ese leak son tan pocas que no se notan. | 3 |
| CI [implícita] | Ese día, muchísimas búsquedas activaron el leak. | |
| C | El cascading failure se debió a la combinación de la carga excepcional y el leak. | 1 |

- P1 + P2 + P3 + P4 → CI
- CI + P4 + P5 → C

A las dos flechas todavía les falta una premisa implícita. Están en el punto 3.

La oración 1 trae la conclusión y dos premisas. Por eso no alcanza con decir «la primera es la conclusión y las otras dos son las premisas».

Partirla así es una lectura nuestra: el informe cuenta una causa, no escribe un argumento. Si dejaste la carga y el leak solo dentro de la conclusión, fijate si tu ficha muestra igual de dónde sale cada uno.

P5 muestra que el leak solo, un día cualquiera, no tira el servicio. Es la mitad de lo que hace falta para hablar de combinación.

Si no escribiste la conclusión intermedia, tu ficha puede estar bien igual. Fijate si explicaste cómo se pasa de «una palabra rara» a «muchas fallas».

## 3. Lo implícito

| Candidata | Si fuera falsa… | Decisión |
|---|---|---|
| Cuando la gente empezó a buscar, el soneto todavía no estaba en el corpus. | La palabra se habría encontrado, y esas búsquedas no habrían activado el leak. Se cae la primera flecha. | Va. |
| Sin el leak, el servicio habría aguantado esa carga. | La carga sola habría alcanzado para tirarlo, y no haría falta hablar de combinación. Se cae la segunda flecha. | Va. |
| Cualquier palabra nueva tira abajo cualquier buscador. | El argumento sigue en pie: habla de este buscador y de ese día. | No va, dice de más. |
| El buscador se usa en varios países. | Nada cambia. | No va. |

La segunda parece la más débil. P5 habla del leak sin carga excepcional, pero las tres oraciones no dicen nada de la carga sin leak. Elegir otra también vale si mostrás qué flecha se cae y qué parte del texto falta.

Que sea débil no la vuelve falsa. Dice qué habría que comprobar.

## 4. La cronología

| Renglón | Línea | Qué no demuestra |
|---|---|---|
| P1, el leak | 15:18. Encuentran en los logs (los registros de los programas) que se agotó un recurso y confirman en el código que el leak existe si se busca una palabra que no está. | Que el leak solo alcance para tirar el servicio. |
| P4, la carga | 14:53. El tráfico aumenta 88 veces. | Que el servicio hubiera aguantado sin el leak. |
| Implícita, el soneto no estaba cargado | 14:53. La misma línea aclara que todavía no lo tenían. A las 15:10 lo suman y empiezan a armar el índice nuevo. | Que todas las búsquedas fueran de esa palabra. |
| Implícita, sin el leak habría aguantado | No consta. A las 15:36 ya está el índice nuevo en todos lados, pero en esos minutos también cambian el reparto del tráfico y la cantidad de instancias. | Cuál de los cambios ayudó, ni cuánto. |

## 5. El vivero

| | Renglón |
|---|---|
| P1 | Al regar al mediodía, el medidor marca 900 litros. |
| P2 | Al regar a las cinco de la mañana, marca 600. |
| P3 | Se riegan los mismos canteros. |
| P4 [implícita] | Con los 600 litros de la madrugada, los canteros reciben toda el agua que necesitan. |
| CI | Al mediodía se pierden 300 litros por riego. |
| P5 | No conviene pagar agua que no le llega a la planta. |
| C | Conviene pasar el riego a la madrugada. |

- P1 + P2 + P3 + P4 → CI
- CI + P5 → C

**La conclusión final está al principio**, como propuesta. «Por lo tanto» marca la intermedia. Si pusiste los 300 litros como conclusión final, preguntá para qué los menciona la encargada.

**Los doce plantines quedan afuera.** «Porque» explica algo que las dos ya aceptan, y la encargada avisa que no lo discute. Tampoco apoya el cambio de horario: una manguera cerrada seca plantas a cualquier hora.

**La pregunta es una premisa.** Afirma que no conviene pagar esa agua.

**La implícita que conviene revisar primero es P4.** Imaginá que a la madrugada los canteros quedan a medio regar. Los tres datos del medidor siguen siendo ciertos, pero los 300 litros de diferencia ya no son agua perdida: son agua que faltó. El medidor cuenta lo que sale, no lo que le llega a la planta.

También vale «a los canteros les llega la misma agua en los dos horarios». Es más modesta y sostiene la misma flecha.

En la segunda flecha también hay una implícita: regar a esa hora no trae un costo que se coma el ahorro.

## Volvé al portón de la pregunta previa

- P1. El portón se trabó dos veces esta semana.
- P2. Las dos veces había llovido.
- P3 [implícita]. Lo que falla con la lluvia es el sensor.
- C. Conviene cambiar el sensor.
- P1 + P2 + P3 → C

Si lo que falla es el motor, P1 y P2 siguen siendo ciertas y dejan de apoyar el cambio de sensor. También sirve «un sensor nuevo aguantaría la lluvia».

> **Fuente:** resolución propia. Los puntos 1 a 4 parafrasean el apéndice D, ficticio, de [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), de Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). La división en premisas, las implícitas y las flechas son una lectura nuestra; el libro no las trae.
