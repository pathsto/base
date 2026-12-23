# Qué sostienen las cuentas

Corregiría **B, E, F e I**.

**A es correcta.** Los puntajes son 1 y −1. Cada punto de diferencia duplica la potencia, y dos puntos la multiplican por cuatro: 2 contra 0.5.

**B es falsa.** Un puntaje negativo da una potencia chica, pero positiva: 0.5. El peso es 0.077 y su vector se **suma**. El segundo número es 0.308 × 1 + 0.077 × 1 + 0.615 × (−1) = −0.231. Lo negativo viene del vector de `puertas`. **Prueba mínima:** hacer esa cuenta término por término. Firmaría: «`cierra` entra en el promedio con un peso chico, 0.077».

**C es correcta.** Esas dos filas no miran el tercer token. Su vector no está en ninguna de las dos cuentas.

**D es correcta.** Quedan los puntajes 1 y 2, con potencias 2 y 4 sobre 6. `puertas` sigue pesando el doble que `luis`: sacar un token agranda los otros pesos y conserva la relación entre ellos.

**E es falsa.** Lo de los pesos es cierto: 5 × 0 + 1 × 1 = 1, y siguen en 0.5 y 0.5. Pero ahora se promedia otro vector. El resultado pasa de (1, 1) a (2.5, 1). **Prueba mínima:** rehacer solo el promedio. Firmaría: «Los pesos de `cierra` no cambian, y su resultado sí».

**F es falsa.** Los puntajes son los mismos, pero la misma diferencia separa más. Con *e*, los pesos son 0.259, 0.035 y 0.705. **Prueba mínima:** cambiar el 2 de `2 ** puntaje(...)` por 2.718 y correr. Firmaría: «Con otra base y los mismos puntajes, la fila `puertas` se reparte distinto».

**G es correcta.** El puntaje pasa de 1 a 2 y el peso, de 0.308 a 0.471. La potencia sí se duplica, pero el total también crece.

**H es correcta.** Se cambió una sola cosa, y el programa elige siempre la palabra más probable, sin sorteo. El puntaje de (0, −1) con `puertas` es 1, igual que antes, y por eso los pesos no se mueven. El resultado sí: pasa a (0.615, −0.846). Vale para esta frase y este reemplazo.

**I no tiene respaldo.** El peso dice que el vector de `puertas` entra en el promedio multiplicado por 0.615. No dice qué hicieron las cuentas siguientes, que no se muestran, ni qué habría salido con otra palabra. **Prueba mínima:** cambiar cada palabra por separado y comparar las probabilidades de `despacio`. Firmaría: «`puertas` es la que más pesa en este promedio. Falta probar cuál influyó más en la salida».

## Qué mirar

B confunde el signo del puntaje con el signo del aporte. E mira el peso y se olvida del promedio. F mira el puntaje y se olvida de la base. I pasa de un peso a una causa. H también habla de qué influyó, pero viene de una prueba: cambiar una sola cosa y volver a correr.

La frase y las notas son propias.
