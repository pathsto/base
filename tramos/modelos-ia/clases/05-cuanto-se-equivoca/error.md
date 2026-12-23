# Notas sobre tres mediciones

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**. Podés usar la tabla de sorpresas y una calculadora.

**Medición 1.** Un modelo leyó «la» y repartió así: mesa 1/2, silla 1/4, puerta 1/8, ventana 1/8. Siguió «silla».

**Medición 2.** Dos modelos leyeron los mismos cuatro tokens. Esto le daban a cada uno de los que siguieron:

| Token | Modelo R | Modelo T |
| --- | --- | --- |
| 1 | 1/2 | 1/4 |
| 2 | 1/2 | 1/4 |
| 3 | 1/8 | 1/2 |
| 4 | 1/2 | 1/2 |

**Medición 3.** Una tabla de pares usa una lista de 4 tokens: sol, lluvia, viento y `<fin>`. Su fila después de «hay» tiene estas cuentas: sol 3, lluvia 1, viento 0, `<fin>` 0. En el texto de prueba, después de «hay» siguió «viento».

- **A.** En la medición 1, la sorpresa fue de 2 bits. Habría sido la misma si el modelo le daba los 3/4 restantes a una sola opción o si los repartía entre muchas.
- **B.** En la medición 1, si hubiera seguido «puerta», la sorpresa habría sido 1 bit mayor que con «silla».
- **C.** En la medición 1, con 1/2 para «silla» la sorpresa bajaba de 2 a 1: duplicar la probabilidad deja la sorpresa en la mitad.
- **D.** En la medición 2, R predijo mejor el texto: le dio más que T a dos tokens y menos a uno solo.
- **E.** En la medición 2, los dos modelos le daban la misma probabilidad al texto entero: 1/64.
- **F.** En la medición 2, si hubiera un quinto token y los dos le dieran 1, los dos promedios bajarían a 1,2 bits.
- **G.** En la medición 3, si se suma 1 a cada cuenta de la fila, «viento» pasa a tener 1/8.
- **H.** En la medición 3, al sumar 1 a cada cuenta, «sol» baja de 3/4 a 1/2. Donde sigue «sol», la sorpresa aumenta.
- **I.** En la medición 3, sin tocar las cuentas, «viento» tiene probabilidad 0. No se parte nada, así que su sorpresa es de 0 bits.
- **J.** En la medición 3, para medir bien alcanza con sumar 1 a la cuenta de «viento», que es el token que siguió.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobá. Para cada error, escribí la cuenta o el caso que lo refuta y una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los casos y las notas son propios.
