# El informe de la huerta

Caso ficticio. Una huerta comunitaria comparó las palabras de nueve notas con vectores de vecinas. Las notas son inventadas. El informe tiene **cuatro afirmaciones equivocadas**.

```text
la planta crece rápido
la planta crece despacio
la maleza crece rápido
la huerta está seca
la huerta está húmeda
la tierra está húmeda
hoy la tierra está muy seca
la manguera riega la huerta
la manguera riega la tierra
```

Ventana 2, con una columna por cada palabra del texto, salvo donde se dice otra cosa. Los parecidos están redondeados a dos decimales. Si un vector es todo cero, la regla del informe es escribir «sin dato».

El informe dice:

- **A.** El 0,91 entre `planta` y `maleza` sale de tres columnas: `la`, `crece` y `rápido`.
- **B.** Si las nueve notas se copian otra vez al final, todas las cuentas se duplican y los parecidos no cambian.
- **C.** `manguera` se parece más a `riega` que a `huerta`: los productos son 16 y 14.
- **D.** `huerta` y `tierra` no comparten ninguna nota y su parecido es 0,91.
- **E.** Con solo las columnas `seca`, `húmeda` y `riega`, el parecido entre `planta` y `huerta` es 0.
- **F.** El 0,83 entre `seca` y `húmeda` muestra que significan algo parecido.
- **G.** `rápido` y `seca` tienen parecido 0. Eso no muestra que signifiquen lo contrario.
- **H.** El 0,87 entre `rápido` y `despacio` sale de dos columnas: `planta` y `crece`.
- **I.** Con ventana 1, `rápido` y `despacio` quedan menos parecidas que con ventana 2.
- **J.** Sin la columna `la`, el parecido entre `planta` y `maleza` baja, y sigue por encima de 0,80.

Anotá tu veredicto para cada afirmación antes de volver a las lecturas. Podés usar calculadora. Para cada error, mostrá la cuenta o la nota que lo refuta y escribí una frase que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Las notas y el informe son propios.
