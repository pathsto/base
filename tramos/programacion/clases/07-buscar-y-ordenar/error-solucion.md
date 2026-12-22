# Qué muestran las cuentas

Casos ficticios. Corregiría **L, N y P**.

## La búsqueda del lunes

**J es correcta.** La 10 es distinta y la 4a es igual: dos comparaciones, lugar 2 y Fin. La 4b quedó tapada. Que el papel diga un solo lugar no significa que haya una sola carta.

**M es correcta.** La 9 no aparece en ninguna de las cinco. Para llegar a la línea 6 hubo que destaparlas todas. La 8 está en el último lugar: también son cinco, pero el viaje termina en la línea 5, con «está».

## El mazo del martes

| Nueva | Comparaciones | Fila |
| --- | --- | --- |
| 8 | 0 | 8 |
| 2a | 1 | 2a, 8 |
| 11 | 1 | 2a, 8, 11 |
| 2b | 3 | 2a, 2b, 8, 11 |
| 5 | 3 | 2a, 2b, 5, 8, 11 |

**K es correcta.** La 2b pasa la 11 y la 8. La 2a es igual, no mayor, y el dedo se frena a su derecha.

**Q es correcta.** La 5 pasa la 11 y la 8 y además se compara con la 2b, que la frena. Esa tercera respuesta es no, pero la comparación se hizo.

**N es falsa.** La fila de la tercera vuelta está bien copiada y estaba ordenada. Aun así, la 8 pasó del lugar 2 al 3 cuando entró la 2b y al 4 cuando entró la 5. La 11 también se corrió. El invariante promete orden entre las cartas de la fila. No promete el lugar final, porque todavía pueden llegar otras más chicas. Firmaría: «Después de la tercera vuelta, esas tres cartas estaban ordenadas entre sí».

**P es falsa.** Con el mazo vacío, la respuesta de la línea 1 es no y se sigue en Fin. La línea 2 no se lee. «Mientras» pregunta antes de la primera vuelta. Firmaría: «Con el mazo vacío termina con la fila vacía y cero comparaciones».

## Los mazos del miércoles

**O es correcta.** Cada carta nueva es menor que todas las anteriores. Con seis cartas son 0 + 1 + 2 + 3 + 4 + 5 = 15 y con doce, 0 + 1 + … + 11 = 66.

**L es falsa.** Con mazos ya ordenados, cada carta después de la primera hace una comparación: 5 con seis cartas y 11 con doce. Es poco más del doble. Los registros del miércoles son ciertos y no se pueden trasladar a otro tipo de mazo. Firmaría: «Con esos dos mazos al revés, la cuenta pasó de cuatro veces la anterior. Con mazos ordenados habría pasado apenas el doble».

## Qué mirar

Las dos notas del lunes son correctas y el martes tiene dos correctas y dos falsas. Buscar un error por día no funciona. N y L parten de un dato cierto y le hacen decir algo que no dice.

Las cuentas para mazos ordenados y al revés adaptan [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), «Best, worst, and average cases», de colaboradores de Wikipedia, en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: registros y cuentas propios.
