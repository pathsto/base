# Notas sobre luis cierra puertas

Caso ficticio. Alguien calculó la atención de tres tokens con el método de la clase: cada uno mira hacia atrás y a sí mismo, con potencias de 2. Los vectores son inventados. Las cuentas de las dos tablas están bien.

| Lugar | Token | Vector |
| --- | --- | --- |
| 1 | `luis` | (2, 1) |
| 2 | `cierra` | (0, 1) |
| 3 | `puertas` | (1, −1) |

| Fila | Puntajes | Pesos | Resultado |
| --- | --- | --- | --- |
| `luis` | 5 | 1 | (2, 1) |
| `cierra` | 1, 1 | 0.5, 0.5 | (1, 1) |
| `puertas` | 1, −1, 2 | 0.308, 0.077, 0.615 | (1.231, −0.231) |

Con el resultado de la última fila, un programa hizo más cuentas y escribió la palabra más probable: `despacio`. Esas cuentas no se muestran.

El cuaderno tiene **cuatro notas equivocadas**. También es equivocada una nota que asegura algo que estos datos no permiten saber.

- **A.** En la fila `puertas`, `luis` pesa cuatro veces lo que pesa `cierra`, porque sus puntajes se llevan 2 puntos.
- **B.** En la fila `puertas`, `cierra` tiene puntaje −1. Por eso su vector se resta del promedio, y de ahí sale el −0.231.
- **C.** Con cualquier otro vector en el lugar de `puertas`, las filas `luis` y `cierra` quedan como están.
- **D.** Si se saca `cierra` de la frase y se calcula otra vez, en la fila `puertas` los pesos de `luis` y de `puertas` suben a 0.333 y 0.667.
- **E.** Si `luis` pasa a tener el vector (5, 1), su puntaje con `cierra` sigue siendo 1. Los pesos de esa fila no cambian y el resultado tampoco.
- **F.** Si se usan potencias de *e* en lugar de 2, los puntajes son los mismos, así que la fila `puertas` conserva sus pesos.
- **G.** Si los dos números de `luis` se duplican, su puntaje en la fila `puertas` se duplica, pero su peso no llega a duplicarse.
- **H.** Se cambió solo `luis` por un token con vector (0, −1), se corrió todo otra vez y salió `rápido`. En esta frase, ese lugar influyó en lo que se escribió, aunque la fila `puertas` tenga los mismos pesos que antes.
- **I.** `puertas` tiene el peso más alto de la última fila, 0.615. De las tres palabras, es la que más influyó en que saliera `despacio`.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobá con calculadora o con `atencion.py`. Para cada error, da la **evidencia que lo refuta** o el dato que falta, la prueba más chica que lo muestra, y escribí la nota que sí firmarías. Para cada acierto, decí qué lo respalda. Guardá tu dictamen antes de abrir la solución.

La frase y las notas son propias.
