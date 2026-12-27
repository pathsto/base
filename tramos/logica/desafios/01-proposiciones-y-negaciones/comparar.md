La parte 1 trae controles. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Controles

- **La regla.** Con S = F, tu fórmula de la regla tiene que dar V en las cuatro filas: si la lancha no sale, no se rompió nada. Con S = V, tiene que dar V en una sola fila.
- **La negación.** Calculá el informe y tu negación en estas tres planillas. En cada una tienen que dar valores opuestos.

| Planilla | Salidas | El informe vale |
|---|---|---|
| I | una: N = V, L = V, C = F | F |
| II | tres: la primera con N = V, L = V, C = V; la segunda con N = F, L = V, C = F; la tercera con N = F, L = F, C = V | F |
| III | una: N = V, L = F, C = F | V |

Si una no coincide, corregí antes de seguir.

## 2. Las notas

- Regla: S → (P ∧ ¬B)
- Nota 1: (¬P ∨ B) → ¬S
- Nota 2: ¬B → (S → P)

| S | P | B | Regla | Nota 1 | Nota 2 |
|---|---|---|---|---|---|
| V | V | V | F | F | **V** |
| V | V | F | V | V | V |
| V | F | V | F | F | **V** |
| V | F | F | F | F | F |
| F | V | V | V | V | V |
| F | V | F | V | V | V |
| F | F | V | V | V | V |
| F | F | F | V | V | V |

**La nota 1 dice lo mismo que la regla.** Coinciden en las ocho filas. Sin tabla: la regla falla solo si la lancha sale y, además, falta el piloto o hay bandera roja. La nota 1 falla solo si falta el piloto o hay bandera roja y, además, la lancha sale. Es la misma situación.

**La nota 2 no dice lo mismo.** Difiere en dos filas, VVV y VFV: la lancha sale con bandera roja. La regla vale F y la nota 2 vale V, porque la nota solo pide algo cuando no hay bandera.

**El objetivo 1 queda en «logrado»** si tus tres fórmulas dan estas columnas, decidiste lo mismo, cubriste las ocho filas para la nota 1 y nombraste las dos filas de la nota 2. Tus fórmulas pueden escribirse de otra manera: lo que cuenta son las columnas.

## 3. La negación

- Informe: ∃x N(x) → ∀x (L(x) → C(x))
- Negación: ∃x N(x) ∧ ∃x (L(x) ∧ ¬C(x))
- En palabras: «Alguna salida fue de noche y alguna salida con pasajeros, esa misma u otra, no tuvo chalecos para todos».

Lo que manda en el informe es la flecha. Una flecha falla cuando el antecedente es V y el consecuente es F. El antecedente queda igual. El consecuente es un universal, y falla si hay una salida con pasajeros y sin chalecos para todos.

**El objetivo 2 queda en «logrado»** si la tuya da lo opuesto al informe en cualquier planilla, no tiene ningún ¬ delante de un cuantificador ni de un paréntesis, y las palabras dejan en claro que las dos salidas pueden ser distintas. Usar x e y en lugar de x dos veces es lo mismo.

**Si la tuya está escrita de otra manera,** tiene que valer V justo cuando pasan las dos cosas: hay una salida de noche y hay una con pasajeros y sin chalecos para todos, esa misma u otra. Buscá una planilla en la que eso pase y la tuya valga F, o en la que no pase y valga V. Si la encontrás, queda en «todavía no».

| Error común | Por qué no es la negación |
|---|---|
| ∃x N(x) → ∃x (L(x) ∧ ¬C(x)) | Con una sola salida, de día, esta frase y el informe valen V las dos |
| ∃x N(x) ∧ ∀x (L(x) → ¬C(x)) | Pide que fallen todas las salidas con pasajeros. Con una de noche, con pasajeros y con chalecos, y otra igual sin chalecos, esta frase y el informe valen F las dos |
| ∀x ¬N(x) ∧ … | Niega el antecedente. Para que una flecha falle, el antecedente tiene que valer V |

## 4. Las planillas

**La planilla de la semana.** El informe vale V. Ninguna salida fue de noche: N es F en las cuatro, así que el antecedente vale F y la flecha, V. El consecuente es F, por la salida 2, pero no cambia el resultado. La negación vale F, porque no hay ninguna salida de noche.

**Una celda.** Hay que cambiar N a V en una salida, cualquiera de las cuatro. Esa salida hace verdadero el antecedente, y la 2 hace falso el consecuente. Ningún cambio en L o en C sirve: sin una salida de noche, el informe sigue valiendo V.

**La propuesta.** Es ∃x (N(x) ∧ L(x) ∧ ¬C(x)) y no dice lo mismo que la negación. Pide que una misma salida cumpla todo. Con dos salidas alcanza para verlo:

| Salida | N(x) | L(x) | C(x) |
|---|---|---|---|
| a | V | F | V |
| b | F | V | F |

La negación vale V: a fue de noche y b llevó pasajeros sin chalecos para todos. La propuesta vale F: ninguna salida cumple las tres condiciones. Sirve cualquier planilla de dos salidas en la que una sea de noche y no tenga «pasajeros sin chalecos», y la otra sea de día y sí lo tenga.

**Con una sola salida no se puede.** Las dos frases hablan entonces de la misma salida, y las dos piden lo mismo de ella: de noche, con pasajeros y sin chalecos para todos.

**El objetivo 3 queda en «logrado»** si tus valores son estos, nombraste las salidas que los deciden y tu planilla del punto 5 tiene dos salidas, con los dos valores calculados y la razón por la que una sola no alcanza.

## 5. Cómo seguir

- **Los tres objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** pedile una fila o una planilla concreta y calculala con las fórmulas de esta página. Si tu cuenta no da lo que dijo, se equivocó el asistente.

> **Fuente:** el caso, las tablas y las planillas son propios.
