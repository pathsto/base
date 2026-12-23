# Notas sobre tres saltos

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**. Los tres programas se siguieron en el simulador de la clase.

**Estacionamiento.** Tiene 80 lugares. Entra cuántos autos llegaron. Sale cuántos quedan afuera, o 500 si todavía hay lugar.

```
00  INP
01  SUB 20
02  BRP 04
03  LDA 21
04  OUT
05  HLT
20  DAT 80
21  DAT 500
```

**Vivero.** Arma bandejas de 6 plantas. Entra cuántas plantas hay. Sale cuántas quedan sueltas.

```
00  INP
01  SUB 20
02  BRP 01
03  ADD 20
04  OUT
05  HLT
20  DAT 6
```

**Portería.** Muestra cada número que entra, hasta que llega un 0.

```
00  INP
01  OUT
02  BRZ 04
03  BRA 00
04  HLT
```

- **J.** En el estacionamiento, si entra 80, sale 0. La línea 02 salta y la 03 no se lee.
- **K.** En el vivero, si entra 12, sale 0. Las vueltas se cortan cuando el acumulador llega a 0.
- **L.** En el estacionamiento, si entra 95, el simulador muestra 03 en el PC después de cumplir la línea 02.
- **M.** En el vivero, si entra 14, la línea 02 se cumple tres veces y salta dos.
- **N.** En la portería, si lo primero que entra es 0, sale un 0 y la máquina para sin pedir otro número.
- **O.** En el estacionamiento, si entra 60, la línea 02 no salta y deja otra vez 60 en el acumulador.
- **P.** En el vivero, con cualquier número entero de 0 a 999, en este simulador sale un número de 0 a 5.
- **Q.** En el estacionamiento, con 60 y con 580 sale 500. La salida sola no dice si la línea 02 saltó.
- **R.** En la portería, si entran 5, 5 y 0, el segundo 5 repite la situación y la máquina no para.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en el simulador. Para cada error, citá la fila que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué fila o qué razón lo respalda. Si una comprobación no coincide con tu tabla, buscá la primera diferencia antes de cambiar el veredicto. Guardá tu dictamen antes de abrir la solución.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: programas y notas propios.
