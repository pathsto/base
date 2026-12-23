# El cero y los negativos

Una resta puede dar tres clases de resultado. Esto hace cada salto condicional en el simulador de la clase:

| El acumulador es | `BRZ` | `BRP` |
| --- | --- | --- |
| positivo | no salta | salta |
| 0 | salta | salta |
| negativo | no salta | no salta |

El nombre de `BRP` engaña: dice «positivo», pero **también salta con el cero**. Con el cero saltan los dos.

Después de una resta que da negativo no pasa nada especial. La máquina no para ni avisa. `BRP` no salta, el PC se queda con la dirección siguiente y el número negativo sigue en el acumulador.

Eso es lo que hace este simulador. La descripción de LMC es más corta: después de una resta negativa asegura que `BRP` no salta, pero no define qué número queda en el acumulador ni qué hace `BRZ`. Otra versión puede comportarse distinto.

## Dos preguntas seguidas

Caso ficticio. Un micro tiene 40 asientos. Entra cuántas personas esperan. Si sobran personas, sale cuántas sobran. Si es justo, sale 500, la señal de «completo». Si quedan asientos libres, no sale nada.

```
00  INP
01  SUB 20
02  BRZ 05
03  BRP 06
04  HLT
05  LDA 21
06  OUT
07  HLT
20  DAT 40
21  DAT 500
```

Con 55, la resta da 15.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 55 | | entra 55 |
| 01 | `SUB 20` | 15 | | |
| 02 | `BRZ 05`, no salta | 15 | | |
| 03 | `BRP 06`, salta | 15 | | |
| 06 | `OUT` | 15 | | sale 15 |
| 07 | `HLT` | 15 | | |

Las dos preguntas miran el mismo número, porque un salto no lo cambia.

## Completá la razón

Hacé en papel la tabla con 40 y la tabla con 25. Después completá:

- Con 40, la fila 01 deja ____. `BRZ 05` ____ y sale ____.
- Con 40, la línea 03 ____ se lee.
- Con 25, la fila 01 deja ____. No salta ninguno de los dos, porque ____.

Ahora mirá otra versión de la hoja. Es igual, pero en la 02 dice `BRP 06` y en la 03 dice `BRZ 05`. Predecí qué sale con 40. ¿Con qué número tendría que llegar el acumulador a la 03 para que ese `BRZ` salte? Guardá tu respuesta para el chequeo.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). De ahí sale también qué queda sin definir después de una resta negativa. Cambios: traducción, resumen, tabla de los tres casos, programa y ejemplo propios.
