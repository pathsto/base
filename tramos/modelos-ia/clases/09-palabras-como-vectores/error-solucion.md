# Qué había que calcular

Corregiría **C, E, F e I**.

**A es correcta.** El producto es 2 × 1 por `la`, 2 × 1 por `crece` y 1 × 1 por `rápido`: 5. Los largos son 3,1623 y 1,7321. `despacio` alarga el vector de `planta` y no aporta al producto.

**B es correcta.** Cada nota aporta sus vecinas dos veces. El producto se multiplica por 4 y cada largo por 2, así que el cociente queda igual. Se duplicaron las cuentas y no hay ni una frase nueva: más apariciones copiadas no son más evidencia.

**C es falsa.** Los productos están bien, pero falta dividir. `manguera` y `riega`: 16 / (4,4721 × 4,6904) = 0,76. `manguera` y `huerta`: 14 / (4,4721 × 4) = 0,78. `riega` gana en el producto porque su vector es más largo. Firmaría: «`manguera` queda apenas más cerca de `huerta`, 0,78 contra 0,76, y con dos notas esa diferencia no dice mucho».

**D es correcta.** Ninguna nota tiene las dos. Se parecen porque comparten `la`, `está`, `húmeda` y `riega`. El producto es 9 + 4 + 1 + 1 = 15, y los largos son 4 y 4,1231.

**E es falsa.** El vector de `planta` en esas tres columnas es `[0, 0, 0]`: su largo es 0 y no se puede dividir. Por la regla del informe corresponde «sin dato». Un 0 diría que se compararon y no comparten nada. Firmaría: «Con esas tres columnas no hay cómo comparar a `planta`».

**F es falsa.** El 0,83 está bien calculado. Lo que muestra es que las dos aparecen después de `está` y cerca de `huerta`. Una huerta seca y una húmeda son lo contrario. Prueba mínima: cambiar una por la otra en `la huerta está seca` y ver si la nota sigue diciendo lo mismo. Firmaría: «`seca` y `húmeda` se usan en lugares parecidos de estas notas».

**G es correcta.** `rápido` tiene a `planta`, `crece` y `maleza`; `seca`, a `huerta`, `está` y `muy`. Las dos tienen vecinas y ninguna coincide. Por eso acá 0 es una medida, y en E no.

**H es correcta.** El producto es 1 × 1 por `planta` y 2 × 1 por `crece`: 3. Los largos son 2,4495 y 1,4142. `maleza` alarga el vector de `rápido` y no aporta al producto. H explica de dónde sale el número; F le agrega un significado que el número no tiene.

**I es falsa.** Con ventana 1, a las dos les queda una sola vecina, `crece`. El parecido sube a 1,00. Prueba mínima: rehacer los dos vectores. Se fue `planta`, que compartían, pero también `maleza`, que las separaba. Firmaría: «Con ventana 1 quedan en 1,00, con una sola columna».

**J es correcta.** Sin `la`, el producto pasa de 5 a 3 y los largos quedan en 2,4495 y 1,4142: 0,87. Con `la` era 0,91.

## Qué mirar

C compara productos sin dividir. E confunde «no hay dato» con «nada en común». F lee significado donde hay uso. I supone el efecto de la ventana sin rehacer la cuenta. Antes de firmar un parecido, preguntá qué columnas lo forman, cuántas notas hay detrás y con qué ventana.

Las notas y las cuentas son propias.
