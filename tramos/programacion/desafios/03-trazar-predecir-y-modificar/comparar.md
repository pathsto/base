<!-- con-niveles
Si hiciste la versión esencial, andá directo a la parte 4.
-->

Si te trabaste en una parte, leé solo esa. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. La tabla con 8

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 8 | | entra 8 |
| 01 | `STA 20` | 8 | 20: 8 | |
| 02 | `LDA 21` | 0 | | |
| 03 | `ADD 22` | 1 | | |
| 04 | `STA 21` | 1 | 21: 1 | |
| 05 | `LDA 20` | 8 | | |
| 06 | `SUB 23` | 3 | | |
| 07 | `STA 20` | 3 | 20: 3 | |
| 08 | `BRP 02`, salta | 3 | | |
| 02 | `LDA 21` | 1 | | |
| 03 | `ADD 22` | 2 | | |
| 04 | `STA 21` | 2 | 21: 2 | |
| 05 | `LDA 20` | 3 | | |
| 06 | `SUB 23` | −2 | | |
| 07 | `STA 20` | −2 | 20: −2 | |
| 08 | `BRP 02`, no salta | −2 | | |
| 09 | `LDA 21` | 2 | | |
| 10 | `OUT` | 2 | | sale 2 |
| 11 | `HLT` | 2 | | |

**El objetivo 1 queda en «logrado»** si tenés las 19 filas, en ese orden y con esos números. Si algo no coincide, pará en la primera fila distinta y corregí desde ahí: las siguientes heredan el error.

## 2. Dónde falla

**Falla con 0, 5, 10, 15, 20, 25 y 30.** Con todas muestra una cabina de más.

| Entra | Se pide | Sale |
| --- | --- | --- |
| 0 | 0 | 1 |
| 5 | 1 | 2 |
| 10 | 2 | 3 |
| 15 | 3 | 4 |
| 20 | 4 | 5 |
| 25 | 5 | 6 |
| 30 | 6 | 7 |

**Por qué con 5, 10 y los demás múltiplos.** Lo decide la línea 08. Cuando la última cabina se llena justo, el acumulador llega a la 08 con 0. `BRP` salta también con 0, así que el programa da otra vuelta y cuenta una cabina para nadie. Con 5 pasa en la primera vuelta; con 30, en la sexta.

**Por qué con 0.** El programa suma una cabina en las líneas 02 a 04, antes de preguntar si queda alguien. Con 0, la 06 deja −5 y la 08 no salta, pero la cabina ya se contó.

**Por qué no con las otras.** Si la última cabina no se llena, el acumulador pasa de un número positivo a uno negativo sin valer 0. Con 1 a 4 ya es negativo la primera vez. Se corta justo después de contar la última que hacía falta. El 8 y el 13 son de esos.

**El objetivo 2 queda en «logrado»** si tenés las siete entradas y ninguna más, dijiste qué sale, y tu razón nombra la línea 08 y el acumulador en 0. También tiene que explicar el 0, que falla por otro motivo. «Los múltiplos de 5, porque es el límite» no alcanza.

## 3. El programa modificado

**Con una línea más.** Antes de contar una cabina, pregunta si no queda nadie:

```
00  INP
01  STA 20
02  BRZ 10
03  LDA 21
04  ADD 22
05  STA 21
06  LDA 20
07  SUB 23
08  STA 20
09  BRP 02
10  LDA 21
11  OUT
12  HLT
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 5
```

A la línea 02 se llega siempre con las personas que faltan en el acumulador. Si son 0, no se cuenta otra cabina. Como la pregunta está antes de contar, también resuelve la entrada 0.

**Otra manera.** Resta 1 al empezar, así una cabina justa deja un negativo y no un 0:

```
00  INP
01  SUB 22
02  BRP 06
03  LDA 21
04  OUT
05  HLT
06  SUB 23
07  STA 20
08  LDA 21
09  ADD 22
10  STA 21
11  LDA 20
12  BRA 02
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 5
```

**Un arreglo que parece bueno y falla:** poner el `BRZ` después de restar, justo antes del `BRP`. Con 5 y con 10 anda, pero con 0 sigue saliendo 1.

**Probá el tuyo** en papel o en el simulador:

| Entra | 0 | 1 | 4 | 5 | 6 | 10 | 11 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tiene que salir | 0 | 1 | 1 | 1 | 2 | 2 | 3 | 6 |

**El objetivo 3 queda en «logrado»** si las ocho salidas coinciden, sale un solo número en cada una, la máquina para, cada casillero de datos tiene su `DAT` y podés decir cuánto vale el acumulador en cada salto cuando la última cabina se llena justo. Ocho pruebas no demuestran que sirva hasta 999: por eso importa la última condición.

## 4. El cartel

| `personas` | `espera` | `personas < 5` | `espera < 10` | Sale | El cartel pide |
| --- | --- | --- | --- | --- | --- |
| 5 | 0 | `False` | `True` | `Salir` | `Salir` |
| 3 | 10 | `True` | `False` | `Salir` | `Salir` |
| 4 | 9 | `True` | `True` | `Esperar` | `Esperar` |
| 0 | 15 | `True` | `False` | `Salir` | `Esperar` |

Falla con 0 personas y 10 minutos o más: manda una cabina vacía.

**La línea 3 corregida:**

```python
if personas < 5 and (espera < 10 or personas == 0):
```

Hay que esperar cuando la cabina no está llena y, además, o esperó poco o no hay nadie. También cumplen:

- `if personas == 0 or personas < 5 and espera < 10:`. Python une primero el `and`.
- `if not (personas == 5 or espera >= 10 and personas > 0):`. Es la condición para salir, negada entera.

Con tu línea 3, el programa tiene que dar esto:

| `personas` | `espera` | Tiene que salir |
| --- | --- | --- |
| 0 | 0 | `Esperar` |
| 0 | 9 | `Esperar` |
| 0 | 10 | `Esperar` |
| 1 | 9 | `Esperar` |
| 1 | 10 | `Salir` |
| 4 | 9 | `Esperar` |
| 4 | 10 | `Salir` |
| 5 | 0 | `Salir` |
| 5 | 10 | `Salir` |

**El objetivo 4 queda en «logrado»** si tu primera tabla coincide y tu línea 3 acierta en las nueve filas. Están los dos lados de cada borde: 0 y 1 personas, 4 y 5, 9 y 10 minutos.

## Cómo seguir

- <!-- con-niveles **Los objetivos de tu versión en «logrado»:** el desafío está cumplido. Son los cuatro en la completa, y el 4 en la esencial.--><!-- sin-niveles -->**Los cuatro objetivos en «logrado»:** el desafío está cumplido.<!-- /sin-niveles --> Guardá tus programas.
- **Alguno en «todavía no»:** corregí y repetí esa parte. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** tomá su entrada, calculá lo esperado con el pedido y seguí el programa en papel o en el simulador. Si coincide con esta solución, se equivocó el asistente.

> **Fuente:** los programas, las tablas y las razones son propios. La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, programas y tablas propios.
