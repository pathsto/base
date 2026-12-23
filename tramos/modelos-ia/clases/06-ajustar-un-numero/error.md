# Notas sobre una fila de «está»

Caso ficticio. En un texto, después de «está» vino «lejos» 2 veces y «cerca» 3. p es la probabilidad de «lejos» y la proporción contada es 0,4. Alguien usó la función `ajustar` de la lectura 3 y guardó esto:

```text
ajustar(0.9, 0.2, 2, 3)   da [0.5, 2]
ajustar(0.9, 0.05, 2, 3)  da [0.4, 10]
ajustar(0.4, 0.2, 2, 3)   da [0.4, 0]
```

| p | 0,3 | 0,35 | 0,4 | 0,45 | 0,5 | 0,7 | 0,9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa promedio | 1,004 | 0,979 | 0,971 | 0,978 | 1,000 | 1,248 | 2,054 |

Las tres salidas y la tabla están bien. De las ocho notas que siguen, **tres están equivocadas**.

- **A.** Con paso 0,2, p pasó de 0,9 a 0,7 y de 0,7 a 0,5. Frenó ahí porque 0,3 y 0,7 dan más sorpresa promedio que 0,5.
- **B.** 0,3 y 0,5 están a la misma distancia de 0,4, así que dan la misma sorpresa promedio.
- **C.** Con paso 0,05, al frenar en 0,4, los dos vecinos que se midieron fueron 0,35 y 0,45, y los dos dan más.
- **D.** La sorpresa promedio terminó en 0,971 y no en 0. Con un paso más chico y más movimientos se acercaría a 0.
- **E.** En la tercera corrida hubo 0 movimientos, así que el cuerpo del `while` no se cumplió ninguna vez.
- **F.** Si «lejos» hubiera venido las 5 veces, con paso 0,05 p frenaría en 0,95 y no en 1, porque el 1 no se prueba.
- **G.** Si se borra la condición `vecino > 0 and vecino < 1`, la primera corrida se detiene con un `ValueError`, porque prueba 1,1 y a «cerca» le tocaría un número negativo.
- **H.** En la primera corrida, si la lista de vecinos se escribe al revés, primero el de abajo y después el de arriba, el resultado es el mismo.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobalo con la tabla, con lápiz o con el programa. Para cada error, citá el valor o la línea que lo refuta, decí cuál es la prueba más corta que lo muestra y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los datos y las notas son propios.
