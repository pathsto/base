# Una fila por instrucción

Caso ficticio. Un medidor de agua marcaba 12 y ahora marca 30. Una máquina recibe las dos lecturas, de a una, y tiene que mostrar cuánto se consumió.

## La máquina

**Little Man Computer** (LMC) es un modelo de computadora hecho para enseñar. Imaginá a una persona encerrada en una oficina, que cumple órdenes al pie de la letra. Tiene:

- **Casilleros** (*mailboxes*), numerados de 00 a 99. Son la memoria. El modelo define que cada uno guarda un número de 000 a 999, es decir, de hasta tres cifras. Un simulador puede aceptar otros.
- Un **acumulador** (*accumulator*): la pizarra de la apertura. Muestra un solo número. Ahí se suma y se resta.
- Un **program counter** (PC, «contador de programa» en español): dice de qué casillero hay que leer la próxima instrucción. Empieza en 00.
- Una **entrada** y una **salida**, para recibir y mostrar números.

El programa también está en los casilleros: una instrucción en el 00, otra en el 01 y así. Estas son las que vas a usar.

| Instrucción | Qué hace |
| --- | --- |
| `INP` | Pone en el acumulador el número que entra |
| `STA 10` | Copia el acumulador en el casillero 10 |
| `LDA 10` | Copia en el acumulador lo que hay en el casillero 10 |
| `ADD 10` | Suma al acumulador lo que hay en el casillero 10 |
| `SUB 10` | Le resta al acumulador lo que hay en el casillero 10 |
| `OUT` | Muestra el acumulador en la salida |
| `HLT` | Para la máquina |

`DAT` no es una orden para la máquina. Escribir `DAT 0` en la línea 10 deja un 0 en ese casillero antes de empezar.

```mermaid
flowchart TD
  accTitle: Qué hace la máquina con cada instrucción
  accDescr: La máquina empieza con el PC en 00. Lee el casillero que marca el PC, suma 1 al PC y pregunta si es HLT. Con sí, para. Con no, cumple la instrucción y vuelve a leer el casillero que marca el PC.
  ini([Empezá con el PC en 00])
  s["Sumá 1 al PC"]
  q{"¿Es HLT?"}
  l["Leé el casillero que marca el PC"]
  fin([Pará])
  e["Cumplí la instrucción"]
  ini --> l
  l --> s
  s --> q
  q -- sí --> fin
  q -- no --> e
  e --> l
```

## El programa del medidor

```
00  INP
01  STA 10
02  INP
03  SUB 10
04  OUT
05  HLT
10  DAT 0
```

Anoto una fila por instrucción. En la columna PC va el casillero **del que la leo**. En las demás, cómo queda todo **después** de cumplirla. Predigo que sale 18.

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | entra 12 |
| 01 | `STA 10` | 12 | 10: 12 | |
| 02 | `INP` | 30 | | entra 30 |
| 03 | `SUB 10` | 18 | | |
| 04 | `OUT` | 18 | | sale 18 |
| 05 | `HLT` | 18 | | |

Mirá la fila 02. El 30 borró el 12 del acumulador. La cuenta se puede hacer porque antes, en la 01, el 12 quedó copiado en el casillero 10.

En una fila cambia, como mucho, un casillero. Solo `STA` escribe en la memoria. Cuando la cumplas, anotá siempre el casillero, aunque ya tuviera ese mismo número.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, la pizarra, tabla de siete instrucciones, diagrama, programa y ejemplo propios.
