# Notas sobre una tabla de té

Caso ficticio. Alguien entrenó el programa de la práctica con este texto, con paso 0.1, 100 pasadas y todos los puntajes en 0:

```text
té con leche y té con limón y café con leche <fin>
```

Estas son tres filas, con los puntajes redondeados a 1 decimal y las probabilidades, a 3:

| Fila | té | con | leche | y | limón | café | `<fin>` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `con`, puntajes | −10.0 | −10.0 | 4.1 | −10.0 | 3.1 | −10.0 | −10.0 |
| `con`, probabilidades | 0.0 | 0.0 | 0.667 | 0.0 | 0.333 | 0.0 | 0.0 |
| `leche`, puntajes | −10.0 | −10.0 | −10.0 | 3.6 | −10.0 | −10.0 | 3.6 |
| `leche`, probabilidades | 0.0 | 0.0 | 0.0 | 0.5 | 0.0 | 0.0 | 0.5 |
| `<fin>`, puntajes | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `<fin>`, probabilidades | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 |

El cuaderno tiene **cuatro notas equivocadas**.

- **A.** En la fila `con`, `leche` le lleva 1 punto a `limón`. Por eso sale el doble de probable, aunque 4.1 no sea el doble de 3.1.
- **B.** `té` después de `con` tiene probabilidad 0.0. Con temperatura 1, por más sorteos que se hagan, esta tabla no lo puede elegir.
- **C.** Con la tabla contada, si en un texto nuevo `té` sigue a `con`, la sorpresa promedio de ese texto no se puede calcular. En cambio, con la tabla entrenada sí se puede.
- **D.** Otra corrida empezó con todo en 5 y dejó `leche` en 9.1, `limón` en 8.1 y los demás en −5.0. Le da más probabilidad a `limón` que la primera.
- **E.** La fila `<fin>` le da 0.143 a cada token. No salió de ningún par del texto: es lo que dan siete puntajes iguales.
- **F.** Si se usa temperatura 2, `limón` pasa de 3.1 a 1.55 puntos. Como el puntaje baja, su probabilidad en la fila `con` también baja.
- **G.** Con 100 pasadas más, `té` después de `con` queda todavía más abajo, aunque la salida con 3 decimales muestre lo mismo.
- **H.** La fila `leche` quedó empatada porque faltó entrenar. Con más pasadas, uno de los dos puntajes le gana al otro.
- **I.** Si se suman 10 puntos solo a la fila `con`, la sorpresa promedio del texto no cambia.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobá con calculadora o con `entrenar.py`, cambiando el texto. Para cada error, da la **evidencia que lo refuta**, la prueba más chica que lo muestra, y escribí la nota que sí firmarías. Para cada acierto, decí qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El texto y las notas son propios.
