# El número de afuera y el de adentro

Cada casillero tiene dos números. El de afuera dice **cuál** es y se llama **dirección** (*address*): no cambia. El de adentro es su **contenido** y puede cambiar. En `ADD 11`, el 11 es siempre una dirección. La máquina hace lo que hizo Beto: va al casillero 11 y suma lo que encuentra.

Se nota más cuando el contenido de un casillero parece otra dirección.

```
00  LDA 10
01  ADD 11
02  STA 12
03  LDA 11
04  OUT
05  HLT
10  DAT 11
11  DAT 30
12  DAT 0
```

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `LDA 10` | 11 | | |
| 01 | `ADD 11` | 41 | | |
| 02 | `STA 12` | 41 | 12: 41 | |

`LDA 10` trae el 11 que está adentro del casillero 10. No sigue viaje hasta el casillero 11: hace una sola visita.

## Copiar no vacía, escribir borra

- Leer un casillero con `LDA`, `ADD` o `SUB` lo deja como estaba.
- `STA` copia: después, el número está en el casillero **y** en el acumulador.
- Todo lo que llega a un lugar borra lo que había. `STA` borra el contenido anterior del casillero. `LDA` e `INP` borran el acumulador. `ADD` y `SUB` lo reemplazan por el resultado.

Un número se pierde cuando se borra la **última** copia que quedaba.

## Completá la razón

Hacé en papel las filas 03, 04 y 05. Después completá:

- La salida es ____ y no 41, porque `LDA 11` ____ el acumulador.
- El 41 no se perdió, porque ____.
- Al terminar, el casillero 11 guarda ____, aunque se usó dos veces.

Ahora sacá con el dedo la línea 02, como si no estuviera. ¿Cambia la salida? ¿Qué número ya no quedaría guardado en ningún lado?

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, programa, reglas de copia y ejemplo propios.
