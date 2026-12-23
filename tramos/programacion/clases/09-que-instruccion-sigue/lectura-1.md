# Un salto cambia el PC

Caso ficticio. Una librería cobra 8 de envío si la compra es menor que 50. Desde 50, el envío es gratis. Entra el importe y tiene que salir el costo del envío. Hacen falta dos caminos en un mismo programa.

## Tres instrucciones nuevas

Hasta ahora el program counter (PC) avanzaba de a uno. La máquina lee la instrucción, le suma 1 al PC y recién después la cumple. Un **salto** (*branch*) aprovecha ese último momento: escribe otra dirección en el PC.

| Instrucción | Qué hace |
| --- | --- |
| `BRA 06` | Pone 06 en el PC, siempre |
| `BRZ 06` | Pone 06 en el PC si el acumulador es 0. Si no, no hace nada |
| `BRP 06` | Pone 06 en el PC si el acumulador es 0 o positivo. Si no, no hace nada |

Los nombres vienen de *branch always*, *branch if zero* y *branch if positive*. `BRA` es un salto **incondicional**. Los otros dos son **condicionales**: a veces se toman y a veces no. Cuando un salto no se toma, se sigue con la línea de abajo.

Un salto no cambia el acumulador ni los casilleros. Solo decide qué línea se lee después. El número que lo acompaña es una dirección, igual que en `LDA 06`, pero no se usa para traer un dato: dice dónde seguir leyendo.

## Dos viajes por la misma hoja

```
00  INP
01  SUB 10
02  BRP 05
03  LDA 11
04  BRA 06
05  LDA 12
06  OUT
07  HLT
10  DAT 50
11  DAT 8
12  DAT 0
```

Es la tabla de siempre: en la columna PC va el casillero del que leo. Al lado de cada salto anoto si se toma. Con 30 predigo que sale 8.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 30 | | entra 30 |
| 01 | `SUB 10` | −20 | | |
| 02 | `BRP 05`, no salta | −20 | | |
| 03 | `LDA 11` | 8 | | |
| 04 | `BRA 06`, salta | 8 | | |
| 06 | `OUT` | 8 | | sale 8 |
| 07 | `HLT` | 8 | | |

Con 70 predigo que sale 0.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 70 | | entra 70 |
| 01 | `SUB 10` | 20 | | |
| 02 | `BRP 05`, salta | 20 | | |
| 05 | `LDA 12` | 0 | | |
| 06 | `OUT` | 0 | | sale 0 |
| 07 | `HLT` | 0 | | |

El salto se ve en el PC de la fila **siguiente**. Después de la 02 viene la 03 en un viaje y la 05 en el otro. En la fila del salto, el acumulador queda como estaba.

La línea 04 hace falta. Sin ese salto, con 30 la máquina cumpliría también la 05, que borra el 8 y pone 0. La máquina no sabe que esa línea «era para el otro caso».

## En el simulador

Después de cumplir la línea 02, el PC muestra 03 con la entrada 30 y 05 con la entrada 70. Mientras no para, el simulador muestra la dirección que va a leer. Compará ese número con el PC de tu próxima fila. Después de `HLT` muestra 08, pero ya no la lee.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Los nombres salto condicional e incondicional son una adaptación de [Salto (informática)](https://es.wikipedia.org/w/index.php?title=Salto_(inform%C3%A1tica)&oldid=117920562), de colaboradores de Wikipedia, con la misma licencia. Cambios: traducción, resumen, programa, tablas y ejemplo propios.
