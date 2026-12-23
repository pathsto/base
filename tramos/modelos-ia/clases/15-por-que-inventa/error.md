# Notas sobre el asistente de una huerta

Caso ficticio. Una huerta comunitaria prueba un modelo de pares, que mira solo la última palabra y sortea según las proporciones. Este es todo su texto:

```text
Eva cuida la huerta <fin>
Raúl cuida la fuente <fin>
Eva riega la huerta <fin>
```

La planilla de tareas está completa: Eva cuida la huerta y la fuente, y riega la huerta. Raúl cuida la fuente.

Aparte, miden otro asistente, que contesta preguntas y declara su *confidence*. Un error descuenta 2 y «no sé» suma 0. Estos son sus resultados:

| Declaró | Respuestas | Correctas |
| --- | --- | --- |
| 90 | 30 | 21 |
| 60 | 20 | 13 |

El cuaderno tiene **cuatro notas equivocadas**.

- **A.** El modelo de pares puede escribir «Eva cuida la fuente». No está en el texto y es cierta según la planilla.
- **B.** También puede escribir «Raúl riega la huerta», porque las cuatro palabras están en el texto.
- **C.** «Raúl cuida la huerta» es falsa y sale más seguido que «Raúl cuida la fuente», que está en el texto.
- **D.** En un tipo de pregunta acierta 60 de cada 100. Ahí le conviene contestar, porque pasa de la mitad.
- **E.** Si el descuento fuera 1/2, convendría contestar aun acertando 40 de cada 100, porque eso es más que 1 de cada 3.
- **F.** Donde declaró 90 acertó el 70 %. En ese grupo declaró de más.
- **G.** Donde declaró 60 acertó el 65 %. En ese grupo declaró un poco de menos.
- **H.** Con el descuento de 2 conviene que conteste las 50: así suma 34 aciertos, y solo con las de 90 suma 21.
- **I.** Desde que el examen descuenta errores, el modelo de pares va a escribir «Raúl cuida la huerta» menos seguido.

Anotá tu veredicto para cada nota. Para cada error, da la **evidencia que lo refuta**, la prueba más chica que lo muestra y la nota que sí firmarías. Para cada acierto, decí qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El texto, las tablas y las notas son propios.
