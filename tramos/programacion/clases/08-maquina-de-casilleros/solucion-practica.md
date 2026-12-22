# Qué muestran las tablas

Casos ficticios. Las tablas salen de ejecutar cada programa, instrucción por instrucción, en el simulador de Wellingborough School.

## 1. Tres entradas

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | entra 40 |
| 01 | `STA 20` | 40 | 20: 40 | |
| 02 | `INP` | 15 | | entra 15 |
| 03 | `ADD 20` | 55 | | |
| 04 | `STA 20` | 55 | 20: 55 | |
| 05 | `INP` | 30 | | entra 30 |
| 06 | `ADD 20` | 85 | | |
| 07 | `OUT` | 85 | | sale 85 |
| 08 | `HLT` | 85 | | |

**El dueño encontró 55.** El programa no sumó mal: el último `STA 20` está en la 04, antes de la tercera entrada. El 85 se formó en el acumulador y salió, pero nadie lo guardó.

**El arreglo:** `STA 20` en la 08 y `HLT` en la 09. También sirve ponerlo en la 07 y correr `OUT` y `HLT` un lugar, porque ni `STA` ni `OUT` cambian el acumulador. En los dos casos sale 85 y el casillero 20 termina en 85.

**Con 30, 15 y 40** sale 85 y el casillero 20 queda en 45. La salida suma las tres entradas y el orden no importa. El casillero guarda solo las dos primeras.

No demuestra: que el total entre en tres cifras con ventas más grandes.

## 2. Direcciones que parecen datos

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `LDA 12` | 11 | | |
| 01 | `ADD 11` | 41 | | |
| 02 | `STA 10` | 41 | 10: 41 | |
| 03 | `SUB 12` | 30 | | |
| 04 | `OUT` | 30 | | sale 30 |
| 05 | `LDA 10` | 41 | | |
| 06 | `OUT` | 41 | | sale 41 |
| 07 | `HLT` | 41 | | |

Quien anotó 12 usó la dirección como si fuera el dato. La fila 00 lo muestra: el acumulador queda en 11, que es el contenido del casillero 12.

| `DAT` que cambia | Primera salida | Segunda salida | Por qué |
| --- | --- | --- | --- |
| Casillero 10 | igual | igual | La línea 02 lo borra antes de que alguien lo lea |
| Casillero 12 | igual | cambia | Se suma en la primera cuenta y se resta en la 03 |
| Casillero 11 | cambia | cambia | Es la primera salida y es parte de la segunda |

Pruebas posibles: con 99 en el 10 salen 30 y 41; con 5 en el 12 salen 30 y 35; con 7 en el 11 salen 7 y 18. Que las salidas no cambien con un número no dice qué pasa con los demás. Eso lo cubre la razón: ninguna instrucción lee el 10 antes de la línea 02, y sumar y restar el mismo número deja la cuenta como estaba. Vale mientras la suma entre en tres cifras.

## 3. El intercambio

| PC | Instrucción | Acumulador | Memoria que cambia |
| --- | --- | --- | --- |
| 00 | `LDA 10` | 8 | |
| 01 | `STA 11` | 8 | 11: 8 |
| 02 | `LDA 11` | 8 | |
| 03 | `STA 10` | 8 | 10: 8 |
| 04 | `HLT` | 8 | |

**El 3 se pierde en la fila 01.** Era la única copia. Las filas que siguen no pueden recuperarlo.

**Al revés no se arregla.** Los dos casilleros quedan en 3. Cambia qué número se pierde.

Un programa que cumple:

```
00  LDA 10
01  STA 12
02  LDA 11
03  STA 10
04  LDA 12
05  STA 11
06  HLT
10  DAT 8
11  DAT 3
12  DAT 0
```

| PC | Instrucción | Acumulador | Memoria que cambia |
| --- | --- | --- | --- |
| 00 | `LDA 10` | 8 | |
| 01 | `STA 12` | 8 | 12: 8 |
| 02 | `LDA 11` | 3 | |
| 03 | `STA 10` | 3 | 10: 3 |
| 04 | `LDA 12` | 8 | |
| 05 | `STA 11` | 8 | 11: 8 |
| 06 | `HLT` | 8 | |

También vale guardar primero el 11 en el 12 y seguir en el otro orden.

| Par | Original: 10 y 11 al final | Corregido: 10 y 11 al final |
| --- | --- | --- |
| 8 y 3 | 8 y 8 | 3 y 8 |
| 5 y 5 | 5 y 5 | 5 y 5 |
| 0 y 6 | 0 y 0 | 6 y 0 |

El par 5 y 5 no distingue nada: intercambiar dos números iguales y perder uno dejan lo mismo.

## 4. Resta y suma

En este programa, los dos números hacen falta hasta la última cuenta. Si el segundo se queda solo en el acumulador, se pierde al cargar el primero.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  LDA 20
05  SUB 21
06  OUT
07  LDA 20
08  ADD 21
09  OUT
10  HLT
20  DAT 0
21  DAT 0
```

| PC | Instrucción | Con 9 y 4 | Con *a* y *b* | Memoria que cambia | Sale |
| --- | --- | --- | --- | --- | --- |
| 00 | `INP` | 9 | *a* | | |
| 01 | `STA 20` | 9 | *a* | 20: *a* | |
| 02 | `INP` | 4 | *b* | | |
| 03 | `STA 21` | 4 | *b* | 21: *b* | |
| 04 | `LDA 20` | 9 | *a* | | |
| 05 | `SUB 21` | 5 | *a* − *b* | | |
| 06 | `OUT` | 5 | *a* − *b* | | *a* − *b* |
| 07 | `LDA 20` | 9 | *a* | | |
| 08 | `ADD 21` | 13 | *a* + *b* | | |
| 09 | `OUT` | 13 | *a* + *b* | | *a* + *b* |
| 10 | `HLT` | 13 | *a* + *b* | | |

Con 4 y 9 salen −5 y 13. Con 6 y 6 salen 0 y 12. La tabla con letras vale para cualquier par cuyas cuentas entren en tres cifras. Los negativos dependen del simulador: este los muestra.

Hay otros programas correctos. Por ejemplo, después de la primera salida se puede sumar dos veces el casillero 21, sin volver a cargar: *a* − *b* + *b* + *b* es *a* + *b*.

**Sin la línea 07** salen 5 y 9. El 20 se había cargado, pero la 05 ya cambió el acumulador: suma *b* a *a* − *b* y vuelve a dar *a*. No se nota si el segundo número es 0. Con 7 y 0, los dos programas muestran 7 y 7.

## 5. Un casillero menos

Pondría una condición. El intercambio está bien razonado. Con letras:

| PC | Acumulador | Memoria que cambia |
| --- | --- | --- |
| 00 | *a* | |
| 01 | *a* + *b* | |
| 02 | *a* + *b* | 10: *a* + *b* |
| 03 | *a* | |
| 04 | *a* | 11: *a* |
| 05 | *a* + *b* | |
| 06 | *b* | |
| 07 | *b* | 10: *b* |
| 08 | *b* | |

El límite está en la fila 02: la suma tiene que entrar en un casillero. Las tres pruebas suman 11, 10 y 6, así que ninguna lo pone en duda. Con 600 y 500 la suma es 1100, que tiene cuatro cifras. **En este simulador igual funciona**: muestra 1100, lo guarda y termina con 500 y 600. Pero la descripción de LMC no define qué pasa con una suma de más de tres cifras, así que otra versión puede hacer otra cosa.

Firmaría cualquiera de estas tres:

- «Vale si la suma de los dos números es 999 o menos. En este simulador también anduvo con 600 y 500, pero eso no asegura que ande en otros».
- «Para cualquier par, uso el programa del tramo 3 con el casillero 12». Nunca suma: solo copia números que ya entraban.
- «Autorizado para cualquier par de 000 a 999, solo en este simulador». Lo sostienen la tabla con letras y una prueba con 999 y 999, la suma más grande: llega a 1998 y el intercambio sale bien. No dice nada de otras versiones.

Rechazarlo también se defiende, porque el informe promete cualquier par en cualquier LMC. Lo que no se sostiene es rechazarlo diciendo que el intercambio está mal hecho, ni aprobar la frase completa por tres pruebas con números chicos.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). De ahí sale que una suma de más de tres cifras no está definida. Cambios: programas, tablas y dictámenes propios.
