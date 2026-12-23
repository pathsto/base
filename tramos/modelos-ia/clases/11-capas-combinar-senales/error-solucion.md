# Lo que deciden los umbrales

Corregiría **B, E, F e I**. La red del enunciado da esto, con las filas en el orden de siempre:

| A | B | P | Q | Suma de la salida | Salida |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | −2 | 0 |
| 1 | 0 | 1 | 0 | −2 | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 |

**A es correcta.** En las filas 0, 1 y 1, 0, P suma 2 y se enciende. Q suma 1 o 2 y queda apagada.

**B es falsa.** Las sumas de P son 0, 2, 2 y 4. Con umbral 2, el 2 ya no pasa, y P se enciende solo con las dos. En las filas 0, 1 y 1, 0 a la salida le llega 0 y 0, y suma 0, que es mayor que −1. **Prueba mínima:** la fila 0, 1. Firmaría: «Con umbral 2 en P, la salida se enciende en las cuatro filas».

**C es correcta.** Con A sola, Q suma 3 y pasa. A la salida le llega 1 y 1: suma 0 y se enciende. Con las dos, Q ya estaba encendida. En las otras filas A vale 0.

**D es correcta.** 2 no es mayor que 2. B y D dependen del mismo tipo de empate: B se olvida de mirarlo.

**E es falsa por su razón.** Es verdad que una sola unidad no puede. Pero probar 343 combinaciones solo descarta esas. **Prueba mínima:** la búsqueda de 0 a 3 de la práctica dio 0 para «si A, entonces B», y esa tabla sí se puede. Firmaría: «No puede, porque sus cuatro condiciones se contradicen con cualquier número».

**F es falsa.** Las tres sumas dan 0, pero los umbrales no son iguales. 0 no pasa 1 ni 2, y sí pasa −1. **Prueba mínima:** la fila 0, 0 de la salida. Firmaría: «Si nadie marca, P y Q quedan apagadas y la salida se enciende».

**G es correcta.** Las sumas de Q pasan a ser 0, 2, 2 y 4. Con umbral 2 solo pasa 4, igual que antes.

**H es correcta.** Con peso −2, la salida suma 0 si nadie marca y −2 en las otras tres. Solo 0 es mayor que −1.

**I es falsa.** Con las dos, la salida suma −2 + 1 = −1, igual al umbral, y no se enciende. **Prueba mínima:** la fila 1, 1. Firmaría: «Con peso 1, la red deja de encenderse cuando marcan las dos».

## Qué mirar

B e I se descubren al rehacer la suma contra el umbral: no alcanza con ver que un número sube o baja, ni con mirar su signo. F supone que todos los umbrales son 0 o más. E llega a algo cierto con una razón que no alcanza. G también dice que nada cambia, y da una razón, pero ahí las cuentas la respaldan.

La red y las notas son propias.
