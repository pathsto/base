# Una resolución para comparar

Tus partes pueden ser otras. Lo que tiene que coincidir es la razón de cada marca.

## Las nueve oraciones

En **Qué tengo**, todas las filas llevan «lo dice el informe»: hasta acá solo leímos. Las palabras sin medida están en negrita.

| N.º | Parte, contada con palabras propias | Marca | Qué miraría | Qué vería si fuera falsa |
|---|---|---|---|---|
| 1 | Hubo un corte el 21 de junio de 2022 que afectó el tráfico en 19 centros de datos. | Comprobable | El tráfico de ese día en cada centro. | Tráfico normal en alguno de los 19, o un corte en otro más. |
| 2 | Es una pena que hayan sido esos. | Opinión (una valoración) | — | — |
| 2 | Esos 19 manejan una parte **importante** del tráfico mundial. | Comprobable cuando tenga medida | Qué porcentaje del tráfico pasa por ellos. | Un porcentaje menor que el que fijemos. |
| 3 | El corte lo causó un cambio. | Comprobable | La lista de cambios y qué pasó al deshacerlo. | El corte empezó antes del cambio, o siguió igual al deshacerlo. |
| 3 | El cambio era parte de un proyecto **largo** para resistir mejor las fallas en los lugares con más actividad. | Comprobable; «largo» pide medida | Los documentos del proyecto y su fecha de inicio. | El cambio no figura en el proyecto, o el proyecto tenía otro fin. |
| 4 | El cambio fue en la configuración de la red de esos lugares. | Comprobable | Qué se modificó y dónde. | Lo modificado fue otra cosa. |
| 4 | El corte empezó a las 06:27 UTC. | Comprobable | La hora en que cae el tráfico. | Una caída a otra hora. |
| 5 | El primer centro volvió a las 06:58 UTC. | Comprobable | La hora en que se recupera cada centro. | Ninguno recuperado a esa hora. |
| 5 | A las 07:42 UTC andaban todos, y **bien**. | Comprobable; «bien» pide medida | El tráfico y los errores de cada centro, comparados con otro día. | Algún centro con más errores que de costumbre. |
| 6 | Según dónde estuvieras, quizá no pudiste entrar a sitios que dependen de Cloudflare. | Comprobable | Pruebas de acceso desde distintos lugares a esa hora. | Acceso sin fallas desde todos lados. |
| 7 | En otros lugares, el servicio siguió **normal**. | Comprobable; «normal» pide medida | Los errores en los demás centros, comparados con otro día. | Más errores que de costumbre. |
| 8 | Piden disculpas. | Otra cosa | — | — |
| 9 | Fue un error de la propia empresa. | Comprobable en parte | Quién hizo el cambio. | Lo hizo alguien de afuera. |
| 9 | No fue un ataque ni algo malintencionado. | Comprobable | Los registros de acceso y quién autorizó el cambio. | Un acceso que nadie autorizó. |

**La cuenta.** Hay una valoración clara, en la oración 2, y una disculpa, en la 8. Si contaste una o dos, está bien si explicaste por qué. Si habías predicho muchas más, quizá esperabas que una empresa se defendiera con opiniones. Acá casi todo se puede comprobar, y todavía no comprobamos nada: tenemos la palabra de Cloudflare.

**Dos marcas discutibles.**

- **La 8.** Que el informe incluye una disculpa se ve leyéndolo. Cuánto lo lamentan no se puede medir. La disculpa no cuenta cómo fue el corte, por eso va en «otra cosa». Si pusiste «opinión» porque expresa un sentimiento, la razón es buena.
- **La 9, «error».** Quién hizo el cambio se comprueba. Llamarlo «error» también dice que se tendría que haber evitado, y eso ya es un juicio. Lo importante es haber separado las dos cosas.

La 9 suele marcarse como opinión porque desde afuera no podemos ver los registros. Eso cambia lo que tenemos, no el tipo de frase.

## Las medidas

- **La parte «importante» del tráfico.** En «Incident timeline and impact», después de la cronología, el informe dice que esos lugares son el 4 % de su red y que el corte afectó al 50 % de los pedidos totales. No mide exactamente lo mismo: habla de los pedidos afectados ese día, y la introducción, de lo que esos centros manejan. Ayuda, y conviene anotar la diferencia.
- **El proyecto «largo».** En «Background» dice que llevaban 18 meses.
- **«Bien» y «normal».** El informe no da una medida en palabras para ninguna de las dos. «No la encontré» también es un resultado.

**La cuenta de ciudades.** Son 19 nombres, y coincide con la primera oración. Eso sí lo comprobaste. Demuestra que el informe es coherente consigo mismo en ese número. No demuestra que esos 19 centros hayan fallado, porque las dos partes las escribió la misma empresa.

## El club El Junco (caso ficticio)

- **15:20.** Comprobable: la planilla de la regata o el aviso enviado.
- **Más de 40 km/h.** Comprobable: el registro de un medidor de viento cercano.
- **«La decisión fue correcta».** Opinión. Está al lado de dos datos y parece uno más, pero ningún registro dice qué es «correcto». Sería comprobable «la decisión cumplió el reglamento», si el reglamento fija un límite de viento.
- **18 de 20 dijeron que el club los cuida bien.** Comprobable: se cuentan las respuestas. Lo que se comprueba es **qué dijeron**. Que el club los cuide bien sigue siendo una valoración, la de ellos.
- **Nadie se lastimó.** Comprobable, aunque diga que algo no pasó. Un solo registro de una lesión la mostraría falsa.

La trampa está en la encuesta. Por la palabra «bien» parece opinión, y por los números parece probar que el club cuida a la gente. No es ninguna de las dos cosas.

> **Fuente:** los datos del corte salen de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, Cloudflare, sin licencia abierta. Se cuentan con palabras propias. Las marcas son de esta clase, no del informe.
