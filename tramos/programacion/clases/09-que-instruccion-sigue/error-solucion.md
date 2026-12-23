# Qué muestran los caminos

Casos ficticios. Corregiría **K, L, O y R**.

## Estacionamiento

| PC | Instrucción | Con 80 | Con 95 | Con 60 | Con 580 |
| --- | --- | --- | --- | --- | --- |
| 00 | `INP` | 80 | 95 | 60 | 580 |
| 01 | `SUB 20` | 0 | 15 | −20 | 500 |
| 02 | `BRP 04` | 0, salta | 15, salta | −20, no salta | 500, salta |
| 03 | `LDA 21` | no se lee | no se lee | 500 | no se lee |
| 04 | `OUT` | sale 0 | sale 15 | sale 500 | sale 500 |
| 05 | `HLT` | 0 | 15 | 500 | 500 |

**J es correcta:** la fila 01 deja 0 y `BRP` salta con 0.

**L es falsa.** Con 95, la fila 01 deja 15 y el salto se toma. Firmaría: «Después de la 02, el simulador muestra 04 en el PC». El 03 aparecería con 60.

**O es falsa.** La primera mitad es cierta. La segunda no: un salto no cambia el acumulador, ni cuando se toma ni cuando no. Firmaría: «La 02 no salta y el acumulador sigue en −20».

**Q es correcta:** el 500 de 60 es la señal que cargó la 03; el de 580 es la cuenta 580 − 80. Para distinguirlos hay que mirar el PC después de la 02.

## Vivero

| PC | Instrucción | Con 14 | Con 12 |
| --- | --- | --- | --- |
| 00 | `INP` | 14 | 12 |
| 01 | `SUB 20` | 8 | 6 |
| 02 | `BRP 01` | 8, salta | 6, salta |
| 01 | `SUB 20` | 2 | 0 |
| 02 | `BRP 01` | 2, salta | 0, salta |
| 01 | `SUB 20` | −4 | −6 |
| 02 | `BRP 01` | −4, no salta | −6, no salta |
| 03 | `ADD 20` | 2 | 0 |
| 04 | `OUT` | sale 2 | sale 0 |
| 05 | `HLT` | 2 | 0 |

**K es falsa.** Sale 0, pero las vueltas no se cortan ahí: con 0 `BRP` salta, se resta una vez más y queda −6. Recién entonces no salta. Firmaría: «Sale 0. Las vueltas se cortan con el primer negativo, −6, y la línea 03 le devuelve los 6».

**M es correcta:** la 02 aparece tres veces, con 8, 2 y −4. La última no salta.

**P es correcta:** las vueltas se cortan con el primer negativo. Un paso antes, el número era de 0 a 5, porque restarle 6 lo hizo negativo. La 03 suma esos 6 y lo recupera. Es una razón para todas las entradas y no una lista de pruebas. La nota aclara «en este simulador» con motivo: la descripción de LMC no define qué queda en el acumulador después de una resta negativa, y este programa usa ese número.

## Portería

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 5 | | entra 5 |
| 01 | `OUT` | 5 | | sale 5 |
| 02 | `BRZ 04`, no salta | 5 | | |
| 03 | `BRA 00`, salta | 5 | | |
| 00 | `INP` | 5 | | entra 5 |
| 01 | `OUT` | 5 | | sale 5 |
| 02 | `BRZ 04`, no salta | 5 | | |
| 03 | `BRA 00`, salta | 5 | | |
| 00 | `INP` | 0 | | entra 0 |
| 01 | `OUT` | 0 | | sale 0 |
| 02 | `BRZ 04`, salta | 0 | | |
| 04 | `HLT` | 0 | | |

**N es correcta:** es lo que muestran las cuatro últimas filas. El 0 sale porque `OUT` está antes de la pregunta.

**R es falsa.** Se repiten el PC y el acumulador, pero no las entradas que faltan: la primera vez quedaban un 5 y un 0; la segunda, solo un 0. Firmaría: «Salen 5, 5 y 0, y para». Si se repitiera todo, incluidas las entradas que faltan, no pararía.

## Qué mirar

K acierta la salida y se equivoca en el motivo. O empieza con algo cierto. Comprobar solo lo que sale no alcanza para revisar una nota sobre el camino: hay que mirar qué línea siguió después de cada salto.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). De ahí sale también qué queda sin definir después de una resta negativa. Cambios: programas, tablas y notas propios.
