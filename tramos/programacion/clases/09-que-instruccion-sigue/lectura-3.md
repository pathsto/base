# Qué la hace parar

El robot de la clase 5 paraba solo: cumplía cada orden una vez y la tira se acababa. Pasar por la meta no lo frenaba. La máquina tampoco sabe si ya mostró lo que querías. Para cuando lee `HLT`, y un salto hacia atrás puede hacer que nunca llegue.

## Una vuelta con salida

Caso ficticio. Un cartel muestra una cuenta regresiva.

```
00  INP
01  OUT
02  SUB 10
03  BRP 01
04  HLT
10  DAT 1
```

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 1 | | entra 1 |
| 01 | `OUT` | 1 | | sale 1 |
| 02 | `SUB 10` | 0 | | |
| 03 | `BRP 01`, salta | 0 | | |
| 01 | `OUT` | 0 | | sale 0 |
| 02 | `SUB 10` | −1 | | |
| 03 | `BRP 01`, no salta | −1 | | |
| 04 | `HLT` | −1 | | |

Acá se sale de la vuelta cuando el salto **no** se toma. Esa es su **condición de parada**: que la resta dé negativo.

Para saber si un programa para, preguntá:

- **¿Qué abre la salida?** Buscá el salto que decide y con qué acumulador se sale.
- **¿Qué acerca a la salida en cada vuelta?** Acá, el número baja de a 1.
- **¿Se la puede pasar de largo?** Acá no: cualquier negativo sirve para salir.

## Cómo mostrar que no para

Mirar muchas vueltas no alcanza: la próxima podría ser la última. Hay dos maneras.

- **Se repite la situación.** En la máquina, la situación es el PC, el acumulador, los casilleros que el programa usa y las entradas que faltan. Si todo eso coincide, lo que sigue también. Que se repita solo el acumulador no alcanza.
- **La salida es inalcanzable.** Los números son siempre nuevos, pero una razón muestra que ninguno va a abrirla.

En el simulador, usá *Next* y no *Run*. Cuando tengas la prueba, dejá de apretar y abrí la página de nuevo. Si la máquina está en `INP`, no paró: espera una entrada.

## Decidí antes de probar

Caso ficticio. Otro cartel baja de a 3 y tiene que parar después de mostrar 0.

```
00  INP
01  OUT
02  BRZ 05
03  SUB 10
04  BRA 01
05  HLT
10  DAT 3
```

Quien lo escribió lo probó con 6: salieron 6, 3 y 0, y paró. Quiere firmar «para con cualquier número entero de 0 a 999». Decidí si firmarías. Contestá las tres preguntas de arriba para este programa y escribí para qué entradas pondrías tu firma. Guardá tu decisión. En el chequeo vuelve con otras entradas.

## Para llevarte

- Un salto solo cambia el PC. El acumulador y los casilleros quedan como estaban.
- `BRZ` salta con 0. `BRP` salta con 0 y con los positivos. Con un negativo, en este simulador, no salta ninguno.
- Hacé una tabla con el salto tomado y otra sin tomarlo. Compará el PC, no solo el acumulador.
- Que haya parado con una entrada no dice qué pasa con las demás. Buscá qué abre la salida, qué acerca a ella y si se la puede pasar de largo.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, programas, tabla y preguntas propias. Del simulador, con [código GPL-3.0](https://github.com/Wellingborough/LMC), solo se describe el uso.
