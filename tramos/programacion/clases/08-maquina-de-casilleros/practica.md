# De la fila al programa

**Ayuda permitida: documentación.** La tabla de instrucciones de la clase y la ayuda del simulador. Las filas y los programas van sin ayuda. Necesitás papel, lápiz y el [simulador de LMC](https://wellingborough.github.io/LMC/LMC0.3.html). Si no lo podés abrir, hacé todo en papel y compará con la solución después de guardar tu entrega. Todos los casos son ficticios.

**Antes de apretar *Next*** escribí la fila completa: PC, instrucción, acumulador, memoria que cambia y lo que entra o sale. En la primera fila de cada programa anotá también la salida final que esperás y qué te haría cambiar de idea.

**Al comparar**, marcá la primera fila distinta y escribí qué habías entendido. No borres tu predicción. Después de corregir, volvé a empezar con *Assemble*. Cerrá cada tramo con algo que tus pruebas no demuestran.

Para cambiar un programa, reescribí las filas de instrucciones que se mueven. No uses las teclas de borrar ni de insertar fila del simulador: también corren los `DAT` y cambian sus direcciones.

## 1. Tres entradas (30 min)

Un kiosco anota las ventas de la mañana, la tarde y la noche. El programa muestra el total.

```
00  INP
01  STA 20
02  INP
03  ADD 20
04  STA 20
05  INP
06  ADD 20
07  OUT
08  HLT
20  DAT 0
```

Entran 40, 15 y 30, en ese orden. Copiá la tabla, completá los espacios y seguí hasta `HLT`.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | entra 40 |
| 01 | `STA 20` | ____ | ____ | |
| 02 | `INP` | 15 | | entra ____ |
| 03 | `ADD 20` | ____ | | |
| 04 | ____ | 55 | ____ | |

- Compará con el simulador, fila por fila.
- El dueño abre el casillero 20 al final y dice que el programa sumó mal. ¿Qué número encontró y por qué?
- Agregá una sola instrucción para que el total también quede en el casillero 20. Decí qué líneas se mueven y comprobalo.
- Predecí la salida y el casillero 20 del programa **original** si entran 30, 15 y 40. ¿Cuál de los dos cambia?

**Para retomar:** guardá la tabla con sus correcciones. Abrí de nuevo la página del simulador.

## 2. Direcciones que parecen datos (30 min)

```
00  LDA 12
01  ADD 11
02  STA 10
03  SUB 12
04  OUT
05  LDA 10
06  OUT
07  HLT
10  DAT 12
11  DAT 30
12  DAT 11
```

- Hacé la tabla completa. Después compará.
- Alguien anotó 12 en el acumulador de la primera fila. Escribí qué confundió y con qué fila se lo mostrarías.
- Vas a cambiar **un solo** `DAT` por otro número. Decidí, sin probar, cuáles podés cambiar sin que cambie la primera salida y cuáles sin que cambie ninguna de las dos. Escribí la razón de cada uno.
- Comprobá cada respuesta con un cambio en el simulador. Decí por qué esa prueba sola no alcanza para todos los números y qué parte de tu razón cubre lo que falta.

**Para retomar:** marcá la fila que explica tu respuesta sobre los `DAT`.

## 3. El intercambio (35 min)

Los casilleros 10 y 11 guardan dos números. El pedido es intercambiarlos. Te entregan esto:

```
00  LDA 10
01  STA 11
02  LDA 11
03  STA 10
04  HLT
10  DAT 8
11  DAT 3
```

- Hacé la tabla y señalá la fila exacta en la que se pierde un número.
- Un compañero propone copiar primero el casillero 11 en el 10 y después el 10 en el 11. Predecí cómo quedan los casilleros. ¿Arregla la falla?
- Escribí un programa que cumpla. Podés usar el casillero 12. Hacé su tabla antes de probarlo.
- Probá el programa original y el tuyo con tres pares: 8 y 3, 5 y 5, 0 y 6. Decí qué par no sirve para distinguirlos y por qué.

**Para retomar:** dejá juntos los dos programas y sus pruebas.

## 4. Resta y suma (40 min)

Entran dos números, de a uno. El programa tiene que mostrar primero **el primero menos el segundo** y después **la suma**. Usá casilleros de datos desde el 20.

- Escribí el plan en palabras: qué número necesitás guardar y hasta cuándo.
- Escribí el programa y hacé la tabla con 9 y 4. Después comprobá con 9 y 4, con 4 y 9, y con 6 y 6.
- Repetí la tabla con letras: al primer número llamalo *a* y al segundo, *b*. Usala para decir con qué pares la salida es la pedida, y defendelo.
- Este es el final del programa de otra persona. En el casillero 20 está *a* y en el 21, *b*:

```
04  LDA 20
05  SUB 21
06  OUT
07  LDA 20
08  ADD 21
09  OUT
10  HLT
```

Alguien quiere sacar la línea 07 «porque el 20 ya se cargó en la 04» y subir las que siguen. Predecí las dos salidas con 9 y 4. Buscá un par de entradas con el que el cambio no se notaría.

**Para retomar:** guardá la tabla con letras. Usá una hoja limpia para el último encargo.

## 5. Un casillero menos (25 min)

Una empresa quiere intercambiar los casilleros 10 y 11 sin gastar otro. Una compañera entrega este programa:

```
00  LDA 10
01  ADD 11
02  STA 10
03  SUB 11
04  STA 11
05  LDA 10
06  SUB 11
07  STA 10
08  HLT
10  DAT 8
11  DAT 3
```

Su informe dice: «Lo probé con 8 y 3, con 5 y 5, y con 0 y 6. Queda aprobado para cualquier par de números de 000 a 999, en cualquier LMC».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen firmado antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: programas, datos, pruebas y encargos propios.
