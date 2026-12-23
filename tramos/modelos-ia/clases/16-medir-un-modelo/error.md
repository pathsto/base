# El informe de las sesenta consultas

Caso ficticio. Una biblioteca quiere un modelo que conteste consultas de sí o no. Probó dos con las mismas 60 y guardó las respuestas. Los datos son inventados; los sorteos salen de correr el programa de la práctica con la semilla 16 y los casos en el orden de la tabla. El informe tiene **cuatro afirmaciones equivocadas**.

En 38 de las 60 consultas, la respuesta correcta es «sí».

| Consultas | Los dos | Solo el 1 | Solo el 2 | Ninguno | Total |
| --- | --- | --- | --- | --- | --- |
| Horarios, nuevas | 14 | 3 | 4 | 3 | 24 |
| Horarios, repetidas | 7 | 5 | 0 | 0 | 12 |
| Préstamos, nuevas | 9 | 3 | 5 | 4 | 21 |
| Préstamos, repetidas | 2 | 1 | 0 | 0 | 3 |

- «Repetidas» son las que aparecieron, iguales después de limpiar, en el texto con que se entrenó el **modelo 1**. El del modelo 2 no está publicado y no se pudo revisar.
- La regla, fijada antes: preferir al que gana si deja de ganar en 25 o menos de 1000 sorteos.

| Qué se sorteó | Gana el 1 | Empatan | Gana el 2 |
| --- | --- | --- | --- |
| Las 60, 1000 sorteos | 707 | 72 | 221 |
| Las 60, 10.000 sorteos | 7105 | 731 | 2164 |
| Las 45 nuevas, 1000 sorteos | 169 | 67 | 764 |

El informe dice:

- **J.** En las 60, el modelo 1 acierta 44 y el modelo 2, 41. Los dos superan a contestar siempre «sí».
- **K.** Sin las 15 repetidas, el modelo 1 pasa de 44 a 29 aciertos y queda detrás del modelo 2, que acierta 32.
- **L.** Al modelo 2 las 15 repetidas también lo favorecen: ahí acierta una proporción más alta que en las 45 nuevas.
- **M.** Con 10.000 sorteos el modelo 1 gana 7105 veces y no 707: hacer más sorteos reforzó la evidencia a su favor.
- **N.** En las 60, el modelo 1 deja de ganar en 293 de 1000 sorteos: con la regla fijada, no alcanza para preferirlo.
- **O.** El modelo 1 acertó las 15 repetidas. En las 45 nuevas acierta 29, cerca del 64 %.
- **P.** En las 45 nuevas gana el modelo 2, pero deja de ganar en 236 de 1000 sorteos: tampoco alcanza para preferirlo.
- **Q.** Con las 60 consultas no hace falta mostrar los grupos por separado: en horarios y en préstamos va adelante el mismo modelo.
- **R.** Las 45 nuevas son consultas que ninguno de los dos modelos había visto, así que ahí la comparación es pareja.

Anotá tu veredicto para cada afirmación antes de volver a las lecturas. Para cada error, mostrá la cuenta o el dato que lo refuta y escribí una frase que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El caso y las cuentas son propios.
