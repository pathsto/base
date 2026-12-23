# Lo que la hoja cuenta y lo que saltea (8 min)

Una hoja de cálculo es una cuadrícula que hace cuentas. En la práctica vas a armar una desde cero. Antes conviene saber cómo se escribe y en qué se puede equivocar sin avisar.

## Cómo se nombra y cómo se calcula

- Las columnas tienen letras y las filas, números. Cada casillero es una **celda**: B3 es la columna B, fila 3.
- `A2:A6` es un **rango**: todas las celdas desde A2 hasta A6.
- Una **fórmula** empieza con `=`. Si escribís `=B3-B2` en una celda, ahí aparece el resultado de la resta.
- Una **función** es una cuenta con nombre. `=PROMEDIO(A2:A6)` calcula la media de ese rango.

Si cambiás un dato, las fórmulas que lo usan se recalculan solas. Por eso la hoja sirve para probar: «¿qué pasa si este valor es otro?».

El nombre de cada función depende del idioma del programa. En español es `PROMEDIO` y en inglés, `AVERAGE`. En la práctica está la tabla con los dos.

## Vacía no es cero

Caso **ficticio**. Un puesto de feria anota cuántos paraguas vendió cada día. El miércoles no hay nada escrito:

| | A |
|---|---|
| 1 | paraguas |
| 2 | 12 |
| 3 | 8 |
| 4 | |
| 5 | 10 |
| 6 | 10 |

`=PROMEDIO(A2:A6)` da **10**: suma 40 y divide por **4**, porque saltea la celda vacía. Si en A4 escribís un **0**, da **8**: suma 40 y divide por **5**.

La hoja no sabe cuál corresponde. Lo sabe quien anotó:

- El puesto abrió y no vendió ninguno. Es un dato: va **0**.
- Vendió, pero se perdió el papel. No sabemos cuánto: va **vacía**. Un 0 inventaría un día sin ventas.

Dejarla vacía tampoco es gratis. El 10 es la media de los cuatro días anotados. Si el que falta era distinto de los otros, por ejemplo un día de tormenta, la media de los cinco pudo ser otra.

## Texto que parece número

Si escribís `8 paraguas` en vez de `8`, la celda pasa a ser texto. `PROMEDIO` y `MEDIANA` la saltean igual que a una vacía, y no aparece ningún error. La unidad va en el título de la columna, no en cada celda.

Para darte cuenta, usá siempre un **control**: contar cuántos números entraron. `=CONTAR(A2:A6)`, en inglés `COUNT`, da 4 con la celda vacía y 5 con el cero. Si cargaste cinco datos y dice 4, uno no entró.

## Para decidir

Caso **ficticio**. Un contador anota solo cuántas personas entran por día a una biblioteca. El jueves se quedó sin batería y guardó un 0. La biblioteca abrió como siempre. ¿Qué dejás en esa celda antes de calcular la media por día, y qué aclararías al lado del resultado? Pensalo y seguí con el chequeo.

## Para llevarte

- Dibujá los datos antes de resumirlos. Dos conjuntos muy distintos pueden tener la misma media y la misma mediana.
- Un solo valor enorme puede mover mucho la media. La mediana se corre, como mucho, un lugar en la lista ordenada.
- Para estimar un total, usá la media por la cantidad. Para prometer un plazo, contá cuántos casos lo cumplen.
- Al lado de cada resumen, anotá cuántos datos entraron y, si hay cuartiles, con qué regla. Una celda vacía no entra en el promedio y un cero sí.

> **Fuente:** que estas funciones ignoran el texto y las celdas vacías de un rango está en la ayuda de LibreOffice: [PROMEDIO y MEDIANA](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html) y [CONTAR](https://help.libreoffice.org/latest/es/text/scalc/01/04060181.html), Mozilla Public License 2.0. Los casos son propios.
