# Notas sobre una tabla de puerto

Caso ficticio. El cuaderno tiene **cuatro notas equivocadas**. La tabla es esta:

| Actual | Siguiente y cuántas veces |
| --- | --- |
| `un` | `barco` 2, `tren` 5, `bote` 3 |
| `tren` | `espera` 3, `<fin>` 1 |
| `espera` | `un` 7, `<fin>` 3 |
| `barco` | `<fin>` 1, `espera` 1 |
| `bote` | `<fin>` 3 |

Valen las reglas de la clase: límite de 8 palabras, contando la primera; en un empate va la primera de la fila; se redondea a 3 decimales.

- **J.** Con la regla de la más probable, desde `un` sale «un tren espera un barco» y termina.
- **K.** Con el número 0,2 y temperatura 1, en la fila `un` sale `tren`.
- **L.** Con temperatura 2, la fila `espera` queda en 0,837 y 0,548.
- **M.** Con temperatura 1/2, la fila `espera` queda en 0,845 y 0,155.
- **N.** Con temperatura 2, `barco` sigue siendo la menos probable de su fila.
- **O.** Con el número 0,7 y temperatura 1, en la fila `un` sale `tren`.
- **P.** Con temperatura 2 sigue sin poder salir `<fin>` justo después de `un`.
- **Q.** Con la regla de la más probable, la frase es la misma con temperatura 1/2 que con 2.
- **R.** La lista 0,69 · 0,20 · 0,90 da la misma frase con temperatura 1 que con 2.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después hacelas. Para cada error, mostrá la cuenta que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

La tabla y las notas son propias.
