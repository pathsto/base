# Compará caso por caso

Si tu total coincide pero tu lista no, buscá la diferencia igual: se puede olvidar un caso y repetir otro, y el total queda bien.

## 1. Lista, tabla y árbol

1. Son 12 resultados: 2 caras de la moneda por 6 del dado. En la lista, cada cara de la moneda tiene que tener seis números. En la tabla, no puede quedar una casilla vacía. En el árbol, de cada rama de la moneda salen seis. Cualquiera de los tres sirve si dijiste cómo se controla.
2. Son 8, con C para cara y S para ceca, que la página llama «sello»: CCC, CCS, CSC, CSS, SCC, SCS, SSC y SSS. La cara se puede repetir y el orden importa, porque cada moneda es distinta: CCS no es CSC. La tabla tiene dos lados, uno para cada elección, y acá hay tres elecciones.
3. Los pares de vegetales son 10: lechuga con tomate, pimiento, cebolla o pepinillo (4), tomate con los tres que siguen (3), pimiento con los dos que siguen (2) y cebolla con pepinillo (1). Con 5 × 4 = 20, cada par está dos veces. Sándwiches: 3 × 4 × 4 × 10 = 480. Se puede multiplicar porque, elijas lo que elijas, quedan las mismas opciones para lo que sigue. Si hubieras supuesto que se puede poner dos veces el mismo vegetal, habría 15 pares y 720 sándwiches. También es una lectura posible de la consigna, pero no la que se pidió acá.
4. Le sirven 3 panes × 4 opciones de queso, contando «sin queso», = 12. La probabilidad es 12/480 = 1/40, o sea 2,5 de cada 100. Supone que cada pan, cada proteína y cada queso tienen la misma chance que los de su grupo, que los 10 pares de vegetales también, y que ninguna elección influye en otra. En un negocio de verdad la gente no elige al azar, así que ese número no sirve para saber cuántos pedidos así va a haber.

## 2. Turnos y menús

| Caso | ¿Se repite? | ¿Importa el orden? | Total | Cómo se llega |
|---|---|---|---|---|
| A | No | Sí | 20 | 5 × 4 |
| B | No | No | 10 | 20 ÷ 2, porque cada pareja está dos veces |
| C | No | No | 9 | 10 menos la pareja Ema y Fede |
| D | No corresponde | No corresponde | 12 | 3 × 2 × 2 |
| E | No corresponde | No corresponde | 10 | pescado 2, pollo 4 y verduras 4 |
| F | Sí | Sí | 9 | 3 × 3 |
| G | Sí | No | 6 | 3 bolsas con dos frutas iguales y 3 con frutas distintas |

- En D y E se elige una cosa de cada grupo, y los grupos son distintos. Por eso las dos preguntas no cambian nada. Si contestaste «no y no», también está bien.
- **B, escrito:** Ema con Fede, Gabi, Hugo o Inés; Fede con Gabi, Hugo o Inés; Gabi con Hugo o Inés; Hugo con Inés. Son 4 + 3 + 2 + 1.
- **E, escrito:** el pescado va con ensalada y fruta, o con ensalada y flan. El pollo y las verduras tienen cuatro menús cada uno.
- **G, escrito:** banana y banana, manzana y manzana, pera y pera, banana y manzana, banana y pera, manzana y pera.
- **Multiplicar alcanza** en A, D y F. En B hay que corregir lo que se contó dos veces; en C, además, sacar una pareja; en E, contar rama por rama; en G, separar las bolsas con frutas iguales.
- **Quien contestó 20 en B** contó, por ejemplo, «Ema y Fede» y «Fede y Ema». Sirve cualquier pareja dada vuelta. El 20 es la respuesta del caso A.
- **Quien dividió 9 por 2 en G** supuso que todas las bolsas aparecen dos veces. Las tres bolsas con dos frutas iguales aparecen una sola vez. De las 9 casillas, 3 son de frutas iguales y 6 de frutas distintas: 3 + 6 ÷ 2 = 6.

## 3. Treinta y seis tiradas

Probabilidades, redondeadas al entero más cercano cuando se dicen de cada 100:

| Qué pasa | Casillas | Probabilidad | Esperado en 36 | En la tanda de la consigna |
|---|---|---|---|---|
| La suma es 7 | 6 | 6/36, unas 17 de cada 100 | 6 | 7 |
| La suma es 9 o más | 4 + 3 + 2 + 1 = 10 | 10/36, unas 28 de cada 100 | 10 | 11 |
| Los dos dados muestran lo mismo | 6 | 6/36, unas 17 de cada 100 | 6 | 6 |
| El más alto es 6 | 11 | 11/36, unas 31 de cada 100 | 11 | 9 |

En «el más alto es 6» la fila del 6 tiene 6 casillas y la columna del 6 también, pero la casilla 6-6 está en las dos. Son 6 + 6 − 1 = 11. Si te dio 12, la contaste dos veces.

Con la lista de 21 pares sin orden, los dobles dan 6/21, unas 29 de cada 100. Esa cuenta no vale: los pares como «3 y 4» salen de dos casillas y los dobles de una, así que los 21 no pesan igual. Vale 6/36, si los dados son parejos y uno no influye en el otro.

**Para retomar.** El 8 sale de 5 casillas: 2-6, 3-5, 4-4, 5-3 y 6-2. Se divide por 36 porque las casillas pesan igual y los 21 pares, no.

**Tu tanda.** En 36 tiradas, con dados parejos, unas 98 de cada 100 tandas tienen entre 2 y 11 sumas de 7, y lo mismo vale para los dobles. Para «9 o más», unas 96 de cada 100 tienen entre 5 y 15. Para «el más alto es 6», unas 97 de cada 100 tienen entre 6 y 17. Los calculamos con un programa. Si uno de tus números quedó afuera, no está mal: pasa a veces, y más si mirás cuatro cosas a la vez. Revisá si contaste bien y, si contaste bien, dejalo como salió.

No ver ninguna suma 2 no es raro: pasa en unas 36 de cada 100 tandas de este tamaño. En la tanda de la consigna salió dos veces, y la suma 8 salió 8 veces, más que el 7. Eso no contradice la tabla. Dice que 36 tiradas son pocas para ver diferencias chicas.

Para saber si el dado tiene algo raro hacen falta muchas más tiradas. Una tanda sola no alcanza para acusarlo ni para asegurar que es parejo.

## 4. Las cajas del depósito

Llamemos V1 y V2 a las vencidas, y B1 y B2 a las buenas.

**Procedimiento original.** Son dos cajas distintas. Con orden hay 4 × 3 = 12 casos.

- Ninguna vencida: B1-B2 y B2-B1. Son 2 de 12, unas 17 de cada 100.
- Una vencida: V1-B1, V1-B2, V2-B1, V2-B2 y las cuatro al revés. Son 8 de 12, unas 67 de cada 100.
- Dos vencidas: V1-V2 y V2-V1. Son 2 de 12, unas 17 de cada 100.

Sin orden hay 6 parejas, y los números son 1, 4 y 1 de 6: las mismas probabilidades. Las dos cuentas valen, porque cada pareja sale de dos casos ordenados. Por el redondeo, las tres cifras suman 101.

El encargado contó bien los tres resultados y les dio el mismo peso. «Una vencida» sale de cuatro parejas y «ninguna», de una sola.

**Si la primera caja vuelve.** Se puede repetir: 4 × 4 = 16 casos. Ninguna vencida: B1-B1, B1-B2, B2-B1 y B2-B2, 4 de 16, 25 de cada 100. **Sube.** Al devolver la caja buena, sigue habiendo dos buenas entre cuatro. En el procedimiento original queda una buena entre tres.

**Una nota posible.**

> Los tres resultados existen, pero no son igual de probables. Si abrimos dos cajas distintas al azar, no sale ninguna vencida en 1 de cada 6 veces, no en 1 de cada 3. El cálculo supone que las cuatro cajas tienen la misma chance de ser elegidas. Si siempre se abren las dos que están cerca de la puerta, contar no sirve: depende de quién las puso ahí y por qué.

**Qué no puede faltar.** Que los tres resultados no pesan igual, el número 1 de 6 (o 2 de 12) y el supuesto de que se elige al azar. Sobre las cajas de la puerta, vale también decir que la cuenta seguiría sirviendo si alguien las hubiera mezclado antes. Lo que no vale es dar el mismo número sin aclararlo.

> **Fuente:** la primera parte resuelve actividades de [Grado 7, unidad 8, lección 8](https://im.kendallhunt.com/MS_ES/students/2/8/8/index.html), de Illustrative Mathematics y Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). La resolución es propia. Las otras partes son propias y ficticias.
