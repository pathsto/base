# Cómo revisar las cinco hojas

Casos ficticios. En los primeros cuatro tramos, cada par indica primero los treses y después los sietes. En cada fila se prueban cero, uno, dos y más sietes hasta que el siguiente superaría el pedido. El resto tiene que poder completarse con treses. **Cero también sirve.**

## 1. Otra lista del mostrador

| Pedido | Restos por cantidad creciente de sietes | Repartos |
|---|---|---|
| 45 | 45, 38, 31, 24, 17, 10, 3 | (15, 0), (8, 3), (1, 6) |
| 48 | 48, 41, 34, 27, 20, 13, 6 | (16, 0), (9, 3), (2, 6) |

Sumar un tres a cada pago de 45 da la segunda lista completa. Para 48 no hay pago solo con sietes: seis dan 42 y siete dan 49. Puedo quitar un tres a cualquier pago de 48 y volver a 45. Al reponerlo recupero ese pago exacto.

Un pago hecho solo de sietes es precisamente el que no puede venir de agregar un tres. En 49 existe. Esto supone que la lista anterior estaba completa y no había otra restricción.

## 2. Solo se aceptan pagos mixtos

| Pedido | Reparto mixto | Al separar un tres y un siete |
|---|---|---|
| 22 | (5, 1) | 12 |
| 23 | (3, 2) | 13 |
| 24 | (1, 3) | 14 |

Desde cada inicio agrego treses. Los tres vecinos pasan a 25, 26 y 27, y así sucesivamente, sin perder ninguno de los dos valores. Para 53 empiezo en 23 y sumo diez treses: (13, 2), porque 39 + 14 = 53. No afirmé que sea el único pago mixto.

Otra prueba: a cada pago desde 12 le agrego un tres y un siete. Así obtengo uno mixto para cada importe desde 22. Si 21 tuviera uno mixto, al retirar esas piezas quedarían 11. Con cero o un siete faltan 11 o 4, que no admiten treses; dos sietes se pasan. Los pagos de 21 son (7, 0) y (0, 3). Rechazo la extensión, no el pago común.

## 3. Dos maneras de preparar un pedido

Para 42 los restos son 42, 35, 28, 21, 14, 7 y 0. La diferencia está en la última fila:

| Pago de 42 | Exigir mezcla antes de sumar | Sumar y después exigir mezcla |
|---|---|---|
| (14, 0) | Descartado | (15, 0), descartado |
| (7, 3) | (8, 3) | (8, 3) |
| (0, 6) | Descartado | (1, 6) |

El segundo empleado entrega los dos mixtos de 45. El primero entrega uno correcto, pero no los dos. Solo un pago hecho exclusivamente con sietes pasa de no mixto a mixto al agregar un tres.

De 45 a 48 ambos entregan (9, 3) y (2, 6). El único pago no mixto de 45 usa solo treses y sigue sin sietes. Que los empleados coincidan esta vez no vuelve intercambiables sus planes.

## 4. Exactamente siete piezas

| Treses | Sietes | Centavos |
|---|---|---|
| 7 | 0 | 21 |
| 6 | 1 | 25 |
| 5 | 2 | 29 |
| 4 | 3 | 33 |
| 3 | 4 | 37 |
| 2 | 5 | 41 |
| 1 | 6 | 45 |
| 0 | 7 | 49 |

Los totales van de 21 a 49 de cuatro en cuatro, así que el intervalo no se llena. Cada cantidad de sietes de cero a siete obliga a completar de una sola manera. El total 45 admite (1, 6), pero el sobre enviado también pudo ser (8, 3) o (15, 0) si nadie controló el requisito. Para certificar el envío guardaría la marca «exactamente siete: sí o no», comprobada al armarlo. No permite recuperar cualquier otra cantidad.

Sumar un tres a (1, 6) conserva las piezas originales y da 48, pero ahora son ocho. La tabla descarta 48 con siete. Cambiar el único tres por un siete conserva la cantidad y da 49. El cambio requiere que quede un tres; en (0, 7) ya no puedo repetirlo.

## 5. La escalera

Caso ficticio propio. **La cuenta para 20 es correcta. La promesa para todos los destinos desde 2 es falsa.**

| Saltos de 5 | Escalones que faltan para 20 | Saltos de 2 |
|---|---|---|
| 0 | 20 | 10 |
| 1 | 15 | No se completa |
| 2 | 10 | 5 |
| 3 | 5 | No se completa |
| 4 | 0 | 0 |

Cinco saltos de 5 ya pasan de 20. En cada fila el resto fija la cantidad de saltos de 2, si la hay. Conté tres maneras, sin distinguir órdenes. Si importara el orden, por ejemplo, empezar con un salto de 5 o con uno de 2 en la fila mixta daría recorridos distintos.

El 2 se alcanza, pero el 3 no: un salto de 2 deja un escalón pendiente y tanto otro de 2 como uno de 5 se pasan. Eso basta para rechazar la promesa, no para descartar todos los destinos mayores.

**Desde 4 sí se llega a todos.** Al 4 se llega con dos saltos de 2; al 5, con uno de 5. Sumando un salto de 2 a cada subida se obtienen 6 y 7, después 8 y 9, y así cada pareja siguiente sin huecos. Esto asegura una subida para cada destino desde 4, no cuántas hay para cada uno.

Traducción y adaptación de [Manes ©2018, Problem Bank 15](https://pressbooks.oer.hawaii.edu/mathforelementaryteachers/chapter/problem-bank/), [Abelson y G. J. Sussman con J. Sussman, Counting change; versión de Henz y Wrigstad con J. Sussman](https://sicp.sourceacademy.org/chapters/1.2.2.html#h1) y [Levin ©2013–2019, §2.5](https://discrete.openmathbooks.org/dmoi3/sec_seq-induction.html). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablas y pruebas propias. La escalera es un caso propio.
