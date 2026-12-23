# Compará con tu primer intento

Los porcentajes van redondeados a un decimal.

## 1. El juicio del libro

1. El total bajó de 52 a 51, porque una carta ya no está. La parte bajó de 4 a 3, porque esa carta era una K. Queda 3/51 ≈ 5,9 %. Sin el dato era 4/52 ≈ 7,7 %.
2. La cuenta es 1/10 × 1/5. Para hacerla habría que saber que, de los hombres con barba, también 1 de cada 5 tiene bigote: que la barba no cambia nada.
3. De 1000 hombres, 100 tienen barba y 200 tienen bigote. El 95 % de los 100 con barba son 95.

| | Con bigote | Sin bigote | Total |
|---|---|---|---|
| **Con barba** | 95 | 5 | 100 |
| **Sin barba** | 105 | 795 | 900 |
| **Total** | 200 | 800 | 1000 |

La cuenta directa anuncia 20 de 1000. Con la condicional son 95 de 1000, es decir, 0,095.

4. P(barba | bigote) = 95/200 = 47,5 %. La otra es 95/100 = 95 %. El mismo 95 arriba, otro total abajo.
5. Depende del 95 %, y el libro lo propone como ejemplo («digamos que…»). La forma de la cuenta es correcta. El 0,095 vale solo si ese 95 % vale. En un juicio de verdad habría que mostrar de dónde sale, igual que el 1/10 y el 1/5.

## 2. Lluvia y ausencias

| | 3 o más ausencias | Menos de 3 | Total |
|---|---|---|---|
| **Llovió** | 6 | 4 | 10 |
| **Seco** | 9 | 21 | 30 |
| **Total** | 15 | 25 | 40 |

Si te dio 8 en total y 4 con lluvia, contaste «más de 3» y dejaste afuera los días con exactamente 3.

| Cuenta | Fracción | Resultado | En una frase |
|---|---|---|---|
| P(A) | 15/40 | 37,5 % | De los 40 días, en 15 faltaron 3 o más. |
| P(B) | 10/40 | 25 % | De los 40 días, llovió en 10. |
| P(A dado B) | 6/10 | 60 % | De los 10 días de lluvia, en 6 faltaron 3 o más. |
| P(B dado A) | 6/15 | 40 % | De los 15 días con 3 o más ausencias, llovió en 6. |
| P(A y B) | 6/40 | 15 % | De los 40 días, en 6 pasaron las dos cosas. |

**Por qué difieren.** Los 6 días son los mismos. P(A | B) divide por los 10 días de lluvia, y P(B | A), por los 15 días con 3 o más ausencias. Hubo menos días de lluvia (10) que días con 3 o más ausencias (15), así que dividir por la lluvia da un número más grande.

**Los dos caminos.** 10/40 × 6/10 = 0,25 × 0,60 = 0,15. 15/40 × 6/15 = 0,375 × 0,40 = 0,15. Los dos llegan a 6 de 40.

**La cuenta directa.** 0,375 × 0,25 = 0,09375, que son 3,75 días de 40. Hay 6. Falló la independencia: P(A) es 37,5 % y con lluvia sube a 60 %.

**La apuesta.** No. De los 15 días con 3 o más ausencias, llovió en 6 y estuvo seco en 9. En los días de lluvia fue más frecuente que faltaran 3 o más, pero hubo el triple de días secos.

La tabla describe esos 40 días. No dice por qué faltó la gente, y con tan pocos días de lluvia no conviene prometer un 60 % para el año que viene.

## 3. Papelitos

1. El primero es R en 4 × 9 = 36 formas. Los dos son R en 4 × 3 = 12. P(segundo R | primero R) = 12/36 = 3/9 ≈ 33,3 %. También sale mirando la bolsa: quedan 9 papelitos y 3 son R.
2. P(segundo R | primero A) = 4/9 ≈ 44,4 %. El primero cambia lo que esperás del segundo: no son independientes.
3. De 20 pares se espera que unos 8 empiecen con R, porque 4 de cada 10 papelitos son R.
4. Se responde solo con el montón que empieza con R.

Tu tanda va a ser distinta de esta y también está bien. Esta es la que da la consigna, sorteada con un programa:

| | Segundo R | Segundo A | Total |
|---|---|---|---|
| **Primero R** | 2 | 7 | 9 |
| **Primero A** | 2 | 9 | 11 |
| **Total** | 4 | 16 | 20 |

Da 2/9 ≈ 22,2 % para P(segundo R | primero R), y 2/11 ≈ 18,2 % para P(segundo R | primero A). Con la cuenta exacta, la segunda tendría que ser la más grande, y en esta tanda salió al revés. No hay nada mal: son muy pocos casos.

5. No alcanza. Lo más común es que entre 5 y 12 pares empiecen con R: pasa en unas 93 de cada 100 tandas. Con un total tan chico, un solo par mueve mucho el porcentaje, y hasta un 0 % aparece en unas 6 de cada 100 tandas. Lo que hay que revisar es que hayas dividido por tu montón y no por 20. La probabilidad exacta sale de contar las formas posibles, y supone que mezclaste bien.
6. Si devolvés el primero, la bolsa vuelve a tener 4 R entre 10. La probabilidad del segundo es 4/10 haya salido lo que haya salido: son independientes. Ahí podés multiplicar 4/10 × 4/10 = 16 %. Sin devolver, es 4/10 × 3/9 ≈ 13,3 %.

## 4. La tienda y los cambios

| | Cambio | Sin cambio | Total |
|---|---|---|---|
| **Regalo** | 27 | 73 | 100 |
| **No regalo** | 33 | 367 | 400 |
| **Total** | 60 | 440 | 500 |

| | Cambio | Sin cambio | Total |
|---|---|---|---|
| **Exprés** | 18 | 132 | 150 |
| **Otro envío** | 42 | 308 | 350 |
| **Total** | 60 | 440 | 500 |

- **(i)** Unos 27 cada 100. El total son los pedidos para regalo: 27/100. Usar el 12 % general dejaría la preparación corta.
- **(ii)** En 27 de los 60 cambios, el 45 %: casi la mitad de las veces. El total son los cambios, porque la persona ya está en el mostrador. También suponés que los cambios de regalos llegan al mostrador igual que los demás y que todos piden comprobante. Si lo anotaste, está bien: los datos no lo dicen.
- **(iii)** No. Multiplicar 20 % × 12 % supone que el regalo no cambia la chance de un cambio, y la tabla muestra que sí: 27 % contra 12 % en general. Fueron 27 de 500, el 5,4 %, y no 12. Sale también con 100/500 × 27/100.
- **(iv)** No. En estos datos, 18 de los 150 exprés terminaron en un cambio: 12 %, igual que en el total (60/500). Saber que fue exprés no agrega nada sobre los cambios.

En las cuatro suponés que la próxima temporada se va a parecer a la pasada: productos, clientela y reglas de cambio similares. Si algo de eso cambió, los números son un punto de partida y conviene decirlo.

**Una pregunta sin respuesta.** Por ejemplo: «¿Qué parte de los pedidos exprés era para regalo?». Falta cuántos pedidos cumplen las dos cosas. Los totales, 100 y 150, no lo dicen, y multiplicarlos daría por hecha la independencia. Sirve cualquier pregunta que pida un cruce que no te dieron o algo que nadie anotó, siempre que digas qué número falta.

> **Fuente de la resolución.** Resolución propia. Las cuentas se rehicieron con un programa. La parte 1 usa los números del ejemplo de Rafael A. Irizarry, [Introducción a la ciencia de datos, §13.5.2](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es), que solo se enlaza.
