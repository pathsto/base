# La tabla de sorpresas

Guardala a mano: la vas a usar en la práctica, en la autoevaluación y en otras clases del tramo. Todos los valores están en bits y redondeados a dos decimales.

**Si la probabilidad es 1, 1/2, 1/4, 1/8, 1/16, 1/32 o 1/64, no hace falta la tabla:** la sorpresa es 0, 1, 2, 3, 4, 5 o 6.

## De 0,10 a 0,99

La fila da el primer decimal y la columna, el segundo. Si el segundo decimal es 0, 1, 2, 3 o 4, usá la primera tabla; si es 5, 6, 7, 8 o 9, la segunda. Para 0,33: primera tabla, fila 0,3, columna 3, **1,60**.

| | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| **0,1** | 3,32 | 3,18 | 3,06 | 2,94 | 2,84 |
| **0,2** | 2,32 | 2,25 | 2,18 | 2,12 | 2,06 |
| **0,3** | 1,74 | 1,69 | 1,64 | 1,60 | 1,56 |
| **0,4** | 1,32 | 1,29 | 1,25 | 1,22 | 1,18 |
| **0,5** | 1,00 | 0,97 | 0,94 | 0,92 | 0,89 |
| **0,6** | 0,74 | 0,71 | 0,69 | 0,67 | 0,64 |
| **0,7** | 0,51 | 0,49 | 0,47 | 0,45 | 0,43 |
| **0,8** | 0,32 | 0,30 | 0,29 | 0,27 | 0,25 |
| **0,9** | 0,15 | 0,14 | 0,12 | 0,10 | 0,09 |

| | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- |
| **0,1** | 2,74 | 2,64 | 2,56 | 2,47 | 2,40 |
| **0,2** | 2,00 | 1,94 | 1,89 | 1,84 | 1,79 |
| **0,3** | 1,51 | 1,47 | 1,43 | 1,40 | 1,36 |
| **0,4** | 1,15 | 1,12 | 1,09 | 1,06 | 1,03 |
| **0,5** | 0,86 | 0,84 | 0,81 | 0,79 | 0,76 |
| **0,6** | 0,62 | 0,60 | 0,58 | 0,56 | 0,54 |
| **0,7** | 0,42 | 0,40 | 0,38 | 0,36 | 0,34 |
| **0,8** | 0,23 | 0,22 | 0,20 | 0,18 | 0,17 |
| **0,9** | 0,07 | 0,06 | 0,04 | 0,03 | 0,01 |

## De 0,010 a 0,099

La fila da los dos primeros decimales y la columna, el tercero. Con 0 a 4 usá la primera tabla de esta sección; con 5 a 9, la segunda. Para 0,075: segunda tabla, fila 0,07, columna 5, **3,74**.

| | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| **0,01** | 6,64 | 6,51 | 6,38 | 6,27 | 6,16 |
| **0,02** | 5,64 | 5,57 | 5,51 | 5,44 | 5,38 |
| **0,03** | 5,06 | 5,01 | 4,97 | 4,92 | 4,88 |
| **0,04** | 4,64 | 4,61 | 4,57 | 4,54 | 4,51 |
| **0,05** | 4,32 | 4,29 | 4,27 | 4,24 | 4,21 |
| **0,06** | 4,06 | 4,04 | 4,01 | 3,99 | 3,97 |
| **0,07** | 3,84 | 3,82 | 3,80 | 3,78 | 3,76 |
| **0,08** | 3,64 | 3,63 | 3,61 | 3,59 | 3,57 |
| **0,09** | 3,47 | 3,46 | 3,44 | 3,43 | 3,41 |

| | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- |
| **0,01** | 6,06 | 5,97 | 5,88 | 5,80 | 5,72 |
| **0,02** | 5,32 | 5,27 | 5,21 | 5,16 | 5,11 |
| **0,03** | 4,84 | 4,80 | 4,76 | 4,72 | 4,68 |
| **0,04** | 4,47 | 4,44 | 4,41 | 4,38 | 4,35 |
| **0,05** | 4,18 | 4,16 | 4,13 | 4,11 | 4,08 |
| **0,06** | 3,94 | 3,92 | 3,90 | 3,88 | 3,86 |
| **0,07** | 3,74 | 3,72 | 3,70 | 3,68 | 3,66 |
| **0,08** | 3,56 | 3,54 | 3,52 | 3,51 | 3,49 |
| **0,09** | 3,40 | 3,38 | 3,37 | 3,35 | 3,34 |

## Cómo buscar

1. Dividí para tener la probabilidad con decimales. Por ejemplo, 2/7 = 0,2857…
2. Desde 0,10, redondeá a **dos** decimales. Debajo de 0,10, a **tres**. Si el decimal que sigue es 5 o más, subí: 0,2857 pasa a 0,29 y 0,375 pasa a 0,38. Si al redondear a tres te queda 0,100, buscá 0,10.
3. Buscá la tabla, la fila y la columna. Para 0,29 da 1,79.

**Si es menor que 0,010**, duplicala hasta entrar en la tabla y sumá 1 bit por cada vez que duplicaste. Por ejemplo, 0,006 → 0,012. La tabla da 6,38 para 0,012. Con una duplicación, son 7,38.

**Si redondea a 1**, son 0 bits. **Si es 0**, no hay nada que buscar. De eso se ocupa la lectura 3.

## Cuánto puede variar

Redondear antes de buscar mueve un poco el resultado. Para 1/3 la tabla da 1,60 y la cuenta con más decimales da 1,58. En un solo token la diferencia puede llegar a 0,08 bits. No es un error tuyo.

Al comparar dos modelos, uno puede quedar redondeado para abajo y el otro para arriba, y las dos diferencias se suman. **Si los promedios quedan separados por menos de 0,15, con esta tabla no se puede decidir.** Si tenés el programa de la práctica, repetí la cuenta ahí. Si trabajás solo con papel, esa es la respuesta.

Tabla propia, calculada con un programa. La práctica trae otro que da los mismos valores.
