# Notas sobre una red que mira acuerdos

Caso ficticio. Dos personas revisan la misma respuesta de un modelo. A vale 1 si la primera la marca como correcta, y B, si la marca la segunda. Una red de dos capas se enciende cuando las dos coinciden: ninguna marca o marcan las dos. Cada unidad se enciende si su suma es **mayor** que el límite.

| Unidad | Recibe | Pesos | Límite |
| --- | --- | --- | --- |
| P | A y B | 2 y 2 | 1 |
| Q | A y B | 2 y 1 | 2 |
| Salida | P y Q | −2 y 2 | −1 |

El cuaderno tiene **cuatro notas equivocadas**. Una nota está equivocada si falla lo que afirma o si falla la razón que da.

- **A.** Cuando marca una sola persona, a la unidad de salida le llega siempre 1 y 0, sin importar cuál de las dos marcó.
- **B.** Si el límite de P sube de 1 a 2, la salida no cambia en ninguna fila.
- **C.** Si el peso de A en Q sube de 2 a 3, la salida cambia en una sola fila, la de A sola, porque en las demás Q da lo mismo que antes.
- **D.** Con A sola, Q suma 2 y queda apagada, aunque A tenga el peso más grande de los dos.
- **E.** Una sola unidad que reciba A y B no puede hacer esta tabla. Se sabe porque se probaron 343 combinaciones y ninguna sirvió.
- **F.** Si nadie marca, las tres sumas dan 0. Con todo en 0 no hay nada que encienda una unidad, así que las tres quedan apagadas.
- **G.** Si el peso de B en Q sube de 1 a 2, la salida no cambia en ninguna fila, porque Q sigue encendiéndose solo cuando marcan las dos.
- **H.** Si se saca Q y la salida recibe solo P, con el mismo peso y el mismo límite, la red se enciende únicamente cuando nadie marca, porque en las otras tres filas la salida suma −2.
- **I.** El peso de Q en la salida puede bajar de 2 a 1 sin cambiar la tabla, porque sigue siendo positivo.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobá a mano o con `capas.py`. Para cada error, da la **evidencia que lo refuta**, la prueba más chica que lo muestra, y escribí la nota que sí firmarías. Para cada acierto, alcanza con una línea: qué fila o qué suma lo respalda. Guardá tu dictamen antes de abrir la solución.

La red y las notas son propias.
