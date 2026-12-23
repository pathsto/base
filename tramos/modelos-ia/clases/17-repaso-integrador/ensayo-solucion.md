# Una respuesta para el ensayo

No hace falta que hayas usado estas palabras. Fijate si dijiste la idea.

**1. La predicción.** Después de `derecho`: `derecho` 1/2 y `revés` 1/2. Después de `revés`: `derecho` 1/4, `revés` 1/2 y `<fin>` 1/4. En la fila `derecho` hay empate y gana `derecho`, que está primero. Escribe `derecho` ocho veces y lo corta el límite.

**2. La medida.** Las cuatro probabilidades son 1/2, 1/2, 1/2 y 1/4. Las sorpresas son 1, 1, 1 y 2 bits. El promedio es 5 / 4 = 1.25.

**3. Dos causas y una prueba.** La más probable es que la tabla mira solo el último token: su fila `derecho` es la misma para el primero y para el segundo. Otra es que el texto de entrenamiento tenga una línea con tres derechos seguidos. La prueba es buscar `derecho derecho derecho` en el texto. Si no está, la tabla lo armó juntando pares; si está, pudo copiarlo. Acá el texto está a la vista y no está, así que la segunda queda descartada.

También vale proponer una tabla que mire los dos últimos tokens. Con este texto, después de `derecho derecho` da siempre `revés`. Si el texto tuviera un triple derecho, daría a veces `derecho`.

«Fue mala suerte del sorteo» describe qué salió, pero no alcanza: sin sorteo, en el punto 1, también salen derechos de más.

**4. El cambio.** `<fin>` sube, porque la línea nueva suma un `revés` → `<fin>`. También suma un `revés` → `revés`, que queda en 3/6. La fila `derecho` no cambia: la línea nueva no tiene ninguno. El punto 2 mejora: las tres primeras siguen en 1 bit y la última baja de 2 a 1.585, así que el promedio es 1.146. Con la tabla, 1.60 y 1.15 también valen. Con decir hacia dónde se mueve cada cosa y por qué, alcanza.

**5. Tu proyecto.** No hay una respuesta única. Fijate que hayas nombrado una decisión, el motivo y un resultado que te haría cambiarla.

**Repreguntas.**

- No. La sorpresa dice cuánta probabilidad le dio a lo que siguió. Si el borde está bien se decide con la regla de los dos y dos.
- Porque su fila es la misma para el primer `derecho` y para el segundo.
- Que tu explicación sirve para ese cambio. Otra podría haber predicho lo mismo.

## Lista para comparar

| Qué | ¿Lo dijiste? Copiá la frase |
| --- | --- |
| Las dos filas en probabilidades | |
| El empate y cómo se resuelve | |
| Las cuatro sorpresas y su promedio | |
| Dos causas distintas para el mismo error | |
| Una prueba con un resultado para cada causa | |
| La predicción del cambio y su razón, **antes** de mirar | |
| Qué fila no cambia y por qué | |
| Una decisión propia y qué la cambiaría | |
| La respuesta a una repregunta, con su razón | |

Los renglones vacíos te dicen qué ensayar de nuevo. Para eso necesitás un caso que no conozcas: pedile a alguien que escriba una línea de ocho palabras con solo dos palabras distintas, y armá la tabla.

Si no tenés a quién, tirá una moneda ocho veces para el entrenamiento y cuatro más para un texto que el modelo no vio. Cerrá los dos con `<fin>`. Si algún par del segundo nunca apareció en el primero, decí por qué no podés promediar. Para el punto 3, usá la regla «nunca tres iguales seguidos» y fijate si la tabla puede romperla, y si el entrenamiento ya la rompía. Para el 4, sumá una línea de dos palabras. Elegí la repregunta con el dado.

Una lista completa tampoco reemplaza el oral.

Todo el material es propio.
