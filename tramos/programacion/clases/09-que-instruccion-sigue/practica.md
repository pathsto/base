# Dos caminos por programa

**Ayuda permitida: documentación.** Las tablas de instrucciones de esta clase y de la anterior, y la ayuda del simulador. Las predicciones van sin ayuda. Necesitás papel, lápiz y el [simulador de LMC](https://wellingborough.github.io/LMC/LMC0.3.html). Si no lo podés abrir, hacé todo en papel y compará con la solución después de guardar tu entrega. Todos los casos son ficticios.

**Antes de apretar *Next*** escribí la tabla completa: PC, instrucción, acumulador, memoria que cambia y lo que entra o sale. Al lado de cada salto poné «salta» o «no salta». En la primera fila anotá también la salida que esperás y qué te haría cambiar de idea.

**Al comparar**, mirá el PC y el acumulador después de cada *Next*. El PC del simulador tiene que coincidir con el de tu **próxima** fila. La fila de `HLT` no tiene próxima: ahí termina la comparación. Pará en la primera diferencia, escribí qué habías entendido y no borres tu predicción. Después corregí la tabla desde ahí y volvé a empezar con *Assemble*.

Abrí de nuevo la página antes de cada programa. Para probar otra entrada con el mismo, alcanza con *Assemble*; en *Output* siguen las salidas viejas. No cambies los programas: el trabajo es predecirlos y explicarlos. Si uno no carga, revisá que *Label* esté vacío y que cada `DAT` esté en su fila. Cerrá cada parte con algo que tus pruebas no demuestran.

## 1. El mayor de dos (30 min)

Entran dos números de 0 a 999. El pedido es mostrar el mayor.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  SUB 20
05  BRP 08
06  LDA 20
07  BRA 09
08  LDA 21
09  OUT
10  HLT
20  DAT 0
21  DAT 0
```

Entran 35 y después 12. Copiá la tabla, completá los espacios y seguí hasta `HLT`.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 35 | | entra 35 |
| 01 | `STA 20` | 35 | 20: 35 | |
| 02 | `INP` | 12 | | entra 12 |
| 03 | `STA 21` | 12 | ____ | |
| 04 | `SUB 20` | ____ | | |
| 05 | `BRP 08`, ____ | ____ | | |
| ____ | ____ | ____ | | |

- Hacé la tabla con 12 y después 35. Compará las dos con el simulador.
- Escribí qué líneas no se leen en cada viaje.
- Predecí qué camino toma con 7 y 7. ¿La salida alcanza para saber qué camino tomó? ¿Qué mirarías?
- Alguien dice: «`BRP 08` compara los dos casilleros». Corregí la frase.

**Para retomar:** guardá las tres tablas y marcá en cada una la fila donde se separan los caminos.

## 2. Tres hojas para un boleto (30 min)

Un boleto cuesta 30. Entra lo que se pagó. Tiene que salir 1 si alcanza y 0 si no alcanza.

La hoja celeste:

```
00  INP
01  SUB 20
02  BRP 05
03  LDA 22
04  BRA 06
05  LDA 21
06  OUT
07  HLT
20  DAT 30
21  DAT 1
22  DAT 0
```

La hoja ocre es igual, pero en la 02 dice `BRZ 05`. La hoja lila tiene los mismos `DAT` y es más corta:

```
00  INP
01  SUB 20
02  LDA 21
03  BRP 05
04  LDA 22
05  OUT
06  HLT
20  DAT 30
21  DAT 1
22  DAT 0
```

- Antes de probar, completá un cuadro con las tres hojas y las entradas 45, 30 y 10: si el salto se toma y qué sale.
- Comprobá las nueve predicciones. En tres viajes elegidos por vos, uno por hoja, compará la tabla completa.
- Decí qué hojas cumplen el pedido. Para cada una que no, mostrá una entrada que lo pruebe y otra que lo esconda.
- La línea 01 de la hoja lila hace la resta correcta. Explicá por qué no sirve de nada.

**Para retomar:** marcá la predicción que falló, si hubo alguna. Si no falló ninguna, marcá la que más dudaste.

## 3. La cuenta que espera un cero (35 min)

Una caja suma las ventas del día. Quien atiende escribe cada venta y al final escribe 0 para ver el total.

```
00  INP
01  BRZ 05
02  ADD 20
03  STA 20
04  BRA 00
05  LDA 20
06  OUT
07  HLT
20  DAT 0
```

- Hacé la tabla completa con 12, 5 y 0. Compará con el simulador.
- ¿Cuántas veces se cumple `BRZ 05`? ¿Cuántas ventas se suman? Explicá la diferencia.
- Predecí la salida si la primera entrada es 0. Después, si entran 12, −4 y 0. ¿El −4 abre la salida?
- Con 5, 5 y 0, el PC marca 01 y el acumulador vale 5 en dos momentos. ¿Es la misma situación? Escribí todo lo que cambió.
- El robot paraba cuando se acababa su tira. ¿De qué depende que pare este programa? ¿Qué pasa si nadie escribe un 0?

**Para retomar:** guardá tu respuesta sobre las dos veces que aparece el 5. La vas a usar en la parte siguiente.

## 4. ¿Cuál para? (35 min)

El pedido: entra un número entero de 0 a 999, se muestra, se le resta 7 y se sigue mostrando mientras sea 0 o más. Después, el programa para. Hay tres hojas, todas con `DAT 7` en el casillero 10.

| Línea | Hoja 1 | Hoja 2 | Hoja 3 |
| --- | --- | --- | --- |
| 00 | `INP` | `INP` | `INP` |
| 01 | `OUT` | `OUT` | `OUT` |
| 02 | `BRZ 05` | `SUB 10` | `BRZ 05` |
| 03 | `SUB 10` | `BRP 01` | `BRA 01` |
| 04 | `BRA 01` | `HLT` | `SUB 10` |
| 05 | `HLT` | | `HLT` |

- Para cada hoja escribí qué abre la salida, qué acerca a ella en cada vuelta y si se la puede pasar de largo.
- Predecí cómo termina cada una con 14, con 10 y con 0: **cumple**, **termina sin cumplir** o **no para**.
- Comprobá en el simulador con *Next*. Antes de empezar un viaje que creas que no para, escribí qué fila te va a alcanzar como prueba. Ahí dejá de apretar.
- Para cada «no para», decí si se repite una situación o si la salida es inalcanzable. Mostrá las filas o la razón.
- Alguien probó las tres hojas solo con 0. ¿Qué habría firmado? Decí para qué entradas firmarías cada hoja.

**Para retomar:** dejá el cuadro de los nueve finales con su evidencia.

## 5. El puntaje (25 min)

En un concurso clasifica quien suma 60 puntos o más. Entra un puntaje entero de 0 a 100. Tiene que salir **un solo número**: 1 si clasifica y 0 si no.

```
00  INP
01  SUB 10
02  BRP 05
03  LDA 12
04  OUT
05  LDA 11
06  OUT
07  HLT
10  DAT 60
11  DAT 1
12  DAT 0
```

El informe dice: «Lo probé con 60, con 80 y con 95. El 60 es justo el límite. Salió 1 y paró las tres veces. Queda autorizado para cualquier puntaje de 0 a 100».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con una tabla con el salto tomado y otra sin tomarlo. Decí qué tenían en común las tres pruebas del informe.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: programas, datos, pruebas y encargos propios.
