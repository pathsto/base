# Qué muestran las filas

Casos ficticios. Corregiría **J, K, O y Q**.

## Ferretería

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 14 | | entra 14 |
| 01 | `STA 20` | 14 | 20: 14 | |
| 02 | `INP` | 50 | | entra 50 |
| 03 | `STA 21` | 50 | 21: 50 | |
| 04 | `SUB 20` | 36 | | |
| 05 | `OUT` | 36 | | sale 36 |
| 06 | `LDA 21` | 50 | | |
| 07 | `STA 20` | 50 | 20: 50 | |
| 08 | `HLT` | 50 | | |

**K es falsa.** La primera mitad es cierta. La segunda no: la fila 06 cargó 50 después de la salida. Firmaría: «Sale 36 y el acumulador termina en 50». `OUT` copia el número y no lo deja fijo.

**M es correcta:** la fila 07 copia en el 20 lo que ya estaba en el 21. Los dos terminan en 50.

**O es falsa.** El programa resta el primero al segundo. Con 50 y 14, la fila 04 da −36. Firmaría: «Sale −36». En una suma el orden no importaría; en una resta, sí.

**R es correcta:** la máquina suma 1 al PC cuando lee. Leyó el 08, el PC pasó a 09 y recién después paró.

## Panadería

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `LDA 10` | 11 | | |
| 01 | `ADD 11` | 36 | | |
| 02 | `STA 12` | 36 | 12: 36 | |
| 03 | `LDA 12` | 36 | | |
| 04 | `ADD 12` | 72 | | |
| 05 | `OUT` | 72 | | sale 72 |
| 06 | `HLT` | 72 | | |

**J es falsa.** `LDA 10` trae el contenido del casillero 10, que es 11, y ahí termina. La nota hace una segunda visita que nadie pidió. Firmaría: «La línea 00 deja 11».

**N es correcta:** leer no cambia el casillero. En ninguna fila aparece el 11 en la columna de la memoria.

**P es correcta:** la suma entra en el casillero, así que después de `STA 12` el acumulador y el casillero 12 tienen el mismo número. Volver a cargarlo no cambia nada. Es una razón para todos esos pares, no una prueba suelta. Con sumas más grandes este simulador también muestra lo mismo, pero otra versión puede guardar otro número. Sacar la línea 06 de la ferretería no sería lo mismo: ahí el acumulador tiene 36 y el casillero 21 tiene 50.

## Correo

La fila 01 escribe sobre la línea 04 antes de que el PC llegue. La máquina lee lo que hay en ese momento, no lo que decía el papel.

| PC | Con 211 | Con 902 |
| --- | --- | --- |
| 00 | entra 211 | entra 902 |
| 01 | 04: 211 | 04: 902 |
| 02 | acumulador 100 | acumulador 100 |
| 03 | acumulador 140 | acumulador 140 |
| 04 | `SUB 11`: 100 | `OUT`: sale 140 |
| 05 | sale 100 | sale 140 |
| 06 | `HLT` | `HLT` |

**L es correcta:** 211 es `SUB 11`. Suma 40 y después lo resta.

**Q es falsa.** Sale 140 dos veces, por las filas 04 y 05. El 902 entró como dato, pero quedó en un casillero al que llega el PC, y ahí se lee como `OUT`. Firmaría: «Con 902 sale 140 dos veces». Si el número se guardara en el casillero 20, la nota acertaría en que hay una sola salida, que sería 180.

## Qué mirar

La ferretería tiene dos notas falsas y dos correctas; los otros programas, una falsa cada uno. K mezcla una parte cierta con otra que no lo es. Buscar la nota rara no alcanza: hay que llegar hasta la última fila.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: programas, tablas y notas propios.
