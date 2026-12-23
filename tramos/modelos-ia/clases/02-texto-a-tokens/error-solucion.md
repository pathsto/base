# Qué refuta cada nota

Corregiría **K, N, Q y S**. Las cuentas se comprobaron con el programa completo de la práctica, con Python 3.14.3.

| Unión | Par | Su cuenta | Cómo queda | Pedazos |
| --- | --- | --- | --- | --- |
| al empezar | | | `m o t o r _ r o t o r` | 11 |
| 1 | `o`+`t` | 2 | `m ot o r _ r ot o r` | 9 |
| 2 | `ot`+`o` | 2 | `m oto r _ r oto r` | 7 |
| 3 | `oto`+`r` | 2 | `m otor _ r otor` | 5 |

**J es correcta.** Los tres pares aparecen dos veces, y en `m o t o r` se llega primero a `o`+`t`.

**K es falsa.** `o`+`r` sigue con 2 después de la primera unión, pero ahora empata con `ot`+`o`, que aparece antes. Tener 2 en la primera cuenta no le guarda el turno: se cuenta todo de nuevo. Firmaría: «La segunda unión es `ot`+`o`, que empata con `o`+`r` y aparece primero».

**L es correcta.** `m`, `otor`, el espacio, `r` y `otor`.

**M es correcta.** `m o t o` pasa a `m ot o` y a `m oto`. Son 2 tokens. Las uniones sirven para textos nuevos que comparten esos pares.

**N es falsa.** En el orden inverso, `oto`+`r` y `ot`+`o` no encuentran nada, porque todavía no hay ningún `ot`. Recién actúa `o`+`t`, y queda `m ot o r`: 4 tokens en lugar de 2. Firmaría: «El orden importa, porque cada unión puede necesitar el pedazo que armó otra».

**O es correcta.** `O` y `o` son caracteres distintos. Las uniones se aprendieron en minúscula y no encuentran nada en `MOTOR`.

**P es correcta.** Unir pega vecinos y no borra ni cambia nada. Los caracteres nunca vistos quedan sueltos y también vuelven. O y P hablan de textos distintos a la muestra: cambia cuántos tokens ocupan, no si vuelven.

**Q es falsa.** En `m otor _ r otor` hay cuatro pares y cada uno aparece una vez. El programa para con 5 pedazos, aunque se le pidan diez uniones. Firmaría: «Se detiene en la tercera, porque después ningún par se repite».

**R es correcta.** Los vecinos son cuatro: primera con segunda, segunda con tercera, tercera con cuarta y cuarta con quinta. Al unir de izquierda a derecha quedan `oo oo o`.

**S es falsa.** Los números pueden ser ciertos y la conclusión no se sigue. En la práctica, las mismas dos frases dieron 19 y 8 con uniones de una muestra en inglés, y 8 y 20 con las de una muestra en castellano. Falta saber con qué texto se armaron las uniones. Firmaría: «Con esas uniones, la frase en castellano ocupó más. Con otra muestra puede pasar lo contrario».

## Qué mirar

K y N olvidan lo mismo: cada paso trabaja sobre lo que dejó el anterior. Q pasa por alto cuándo se detiene. S toma una medición y se la atribuye a la causa más visible, sin preguntar qué más cambió.

El texto, las notas y la tabla son propios.
