# ¿Qué vino antes? (9 min)

Después de los cálculos de riñón, dan ganas de separar siempre. Este caso muestra por qué no.

## Una tabla parecida, otra historia

Caso **ficticio**. Una cadena de peluquerías quiere que la gente no falte al turno. Sortea 2000 turnos entre dos recordatorios. El A trae un botón para confirmar; el B, no, y quien quiere confirmar tiene que llamar.

| | Recordatorio A | Recordatorio B |
|---|---|---|
| Vinieron | 720 de 1000: **72 %** | 540 de 1000: **54 %** |

Alguien separa según si la persona confirmó:

| | Recordatorio A | Recordatorio B |
|---|---|---|
| Confirmaron | 680 de 800: **85 %** | 360 de 400: **90 %** |
| No confirmaron | 40 de 200: **20 %** | 180 de 600: **30 %** |

Otra vez se da vuelta: B gana en las dos filas y A gana en el total. Pero acá hay que creerle al **total**.

## Por qué separar engaña

Confirmar pasó **después** de recibir el mensaje, y el mensaje influyó en eso. Con el botón confirmaron 800; sin él, 400.

- En A confirmó también gente con dudas, que llega un poco menos. Eso baja el porcentaje de la primera fila.
- En A quedaron sin confirmar solo las personas más difíciles de traer. Eso baja la segunda.

Las filas ya no comparan personas parecidas. «Confirmó con un toque» y «confirmó aunque tenía que llamar» son grupos distintos. En cambio, los 1000 de cada columna salieron de un sorteo.

## La pregunta que decide

Las dos tablas tienen la misma forma. Lo que cambia no está en los números, está en la historia:

| | Cálculos de riñón | Peluquería |
|---|---|---|
| ¿Cuándo aparece el tercer dato? | Antes de operar | Después del mensaje |
| ¿En qué influye? | En qué tratamiento se usó y en el resultado | En el resultado |
| ¿Qué influye en él? | El tratamiento, no | El mensaje, sí |
| Para saber qué funciona mejor | Conviene separar | Se mira el total |

Dibujalo con flechas antes de calcular: tamaño → tratamiento y tamaño → resultado; mensaje → confirmación → venir.

Que algo venga antes no alcanza para que convenga separar. También tiene que poder influir en las dos cosas. Eso no lo dice la tabla: hay que saber cómo se hicieron las cosas.

## Cuando la flecha va al revés

Caso **ficticio**. «Las casas con deshumidificador son más húmedas que las otras. Los deshumidificadores humedecen».

El dato puede ser cierto. La explicación más simple es que la gente lo compró **porque** la casa era húmeda. La humedad causó la compra. Eso es **causa invertida** (*reverse causation*).

Se revisa igual: preguntá qué pasó primero. Si la casa ya era húmeda antes de comprarlo, el aparato no pudo ser el origen de esa humedad.

## Te toca completar

Caso **ficticio**. Una tienda en línea sortea dos diseños de página entre quienes entran. Con el diseño nuevo se compra más. Alguien quiere separar según si la persona puso algo en el carrito. Completá: «El carrito se llenó ______ de ver el diseño, y el diseño ______ influir en eso. Para saber si el diseño cambia las compras, miro ______». Escribilo antes del chequeo.

> **Fuente:** que a veces la respuesta razonable está en los datos juntos, y que la tabla sola no alcanza para saberlo, está adaptado de [«Simpson's paradox»](https://en.wikipedia.org/w/index.php?title=Simpson%27s_paradox&oldid=1376978176), de colaboradores de Wikipedia, en inglés, versión del 27 de septiembre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), apartado «Simpson's second paradox». Cambios: resumen, sin notación y con otro caso. La inversión de causa y efecto está en el [§19.3 de Introducción a la ciencia de datos](https://rafalab.dfci.harvard.edu/dslibro/la-correlaci%C3%B3n-no-implica-causalidad.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0: solo enlace. Los casos ficticios son propios.
