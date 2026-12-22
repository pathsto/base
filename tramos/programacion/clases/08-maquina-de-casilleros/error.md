# Notas de tres programas

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**. Los tres programas se siguieron en el simulador de la clase.

**Ferretería.** Entran 14 y después 50.

```
00  INP
01  STA 20
02  INP
03  STA 21
04  SUB 20
05  OUT
06  LDA 21
07  STA 20
08  HLT
20  DAT 0
21  DAT 0
```

**Panadería.** No entra nada.

```
00  LDA 10
01  ADD 11
02  STA 12
03  LDA 12
04  ADD 12
05  OUT
06  HLT
10  DAT 11
11  DAT 25
12  DAT 0
```

**Correo.** Entra un número de tres cifras.

```
00  INP
01  STA 04
02  LDA 10
03  ADD 11
04  ADD 11
05  OUT
06  HLT
10  DAT 100
11  DAT 40
```

- **J.** En la panadería, la línea 00 deja 25 en el acumulador, porque en el casillero 10 hay un 11 y en el 11 hay un 25.
- **K.** En la ferretería sale 36, y al terminar el acumulador también tiene 36.
- **L.** En el correo, si entra 211, sale 100.
- **M.** En la ferretería, los casilleros 20 y 21 terminan con el mismo número, porque la línea 07 guarda en el 20 lo que la 06 trajo del 21.
- **N.** En la panadería, el casillero 11 termina con 25, porque sumar un casillero no cambia lo que guarda.
- **O.** En la ferretería, si entran 50 y después 14, también sale 36, porque se restan los mismos dos números.
- **P.** En la panadería, si se saca la línea 03 y las tres que siguen suben un lugar, la salida no cambia con ningún par de números en los casilleros 10 y 11 que sumen 999 o menos.
- **Q.** En el correo, si entra 902, sale 140 una sola vez, porque el 902 es un dato y los datos no se cumplen.
- **R.** En la ferretería, después de cumplir `HLT` el simulador muestra 09 en el PC, aunque nadie leyó el casillero 09.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en el simulador. Para cada error, citá la fila que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué fila lo respalda. Guardá tu dictamen antes de abrir la solución.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: programas y notas propios.
