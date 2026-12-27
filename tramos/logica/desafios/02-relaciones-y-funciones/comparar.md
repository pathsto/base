La parte 1 trae controles. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Controles

- |D| = 4, |E| = 3 y |R| = 6. Si contaste 7 pares, hay uno repetido.
- Hay dos piezas que impiden que R sea función, y cada una rompe una condición distinta.
- H tiene 4 piezas.
- El arreglo lleva 2 cambios.

Si algo no coincide, volvé a las planillas antes de seguir.

## 2. La planilla del museo

- D = {ánfora, brújula, campana, daga} y E = {campana, daga, espejo}
- R = {(ánfora, 2), (brújula, 1), (campana, 2), (daga, 4), (daga, 3), (espejo, 1)}

R tiene 4 + 3 − 1 = 6 pares: (campana, 2) está en las dos planillas y cuenta una vez.

**f es una función de D en B y g es una función de E en B.** Cada pieza de D aparece una sola vez en la planilla de Abril, y cada pieza de E, una sola vez en la de Tomás.

**R no es una función de A en B.** Lo impiden dos piezas:

- **daga:** falla la unicidad, porque está en (daga, 4) y en (daga, 3).
- **farol:** falla la existencia, porque no está en ningún par.

La campana no lo impide: las dos planillas dicen lo mismo. Tampoco lo impide que el ánfora y la campana compartan la vitrina 2.

**El objetivo 1 queda en «logrado»** si tus conjuntos y pares son estos, decidiste que f y g sí son funciones y nombraste la daga y el farol, cada una con su condición, y ninguna otra.

## 3. La parte que sirve y el arreglo

**H = {ánfora, brújula, campana, espejo}.** Cada una tiene una sola vitrina. Si se agrega la daga, falla la unicidad. Si se agrega el farol, falla la existencia. No se pueden agregar otras, porque A no tiene más.

| Vitrina | Preimagen |
|---|---|
| 1 | {brújula, espejo} |
| 2 | {ánfora, campana} |
| 3 | ∅ |
| 4 | ∅ |

No es inyectiva: la brújula y el espejo comparten la 1 (o el ánfora y la campana, la 2). No es sobreyectiva: a la 3 no llega ninguna pieza, y a la 4 tampoco.

**El arreglo lleva dos cambios.** Hay dos maneras:

- sacar (daga, 3) y agregar (farol, 3);
- sacar (daga, 4) y agregar (farol, 4).

En las dos, la daga y el farol quedan en las vitrinas 3 y 4, una en cada una, y las otras cuatro piezas cubren la 1 y la 2.

**Con uno no alcanza.** Hay que sacar un par de la daga para la unicidad y agregar uno del farol para la existencia. Son dos piezas distintas, y un cambio toca una sola.

**Ninguna función de A en B es inyectiva.** Son 6 piezas y 4 vitrinas: alguna vitrina recibe dos o más.

**El objetivo 2 queda en «logrado»** si tu H es este, tu arreglo es uno de los dos, explicaste por qué un solo cambio no alcanza y cada respuesta nombra la pieza o la vitrina que la decide. Sacar un par de la daga y poner el farol en la vitrina 1 o en la 2 da una función, pero no sobreyectiva.

## 4. La nota

**Es falsa.** Este museo la refuta: f y g son funciones, y f ∪ g no es una función de D ∪ E en B, porque la daga queda con dos vitrinas. El farol no sirve de contraejemplo, porque no está en D ∪ E.

**Una nota corregida:** «Si f es una función de D en B, g es una función de E en B y **f(x) = g(x) para todo x de D ∩ E**, entonces f ∪ g es una función de D ∪ E en B».

**Demostración.** Sea x un elemento cualquiera de D ∪ E.

- **Existencia.** Si x está en D, el par (x, f(x)) está en f, porque f es función de D en B. Si no, x está en E y el par (x, g(x)) está en g. En los dos casos, x está en un par de f ∪ g.
- **Unicidad.** Supongamos que (x, y) y (x, z) están en f ∪ g. Hay que ver que y = z.
  - Si los dos están en f, y = z porque f es función.
  - Si los dos están en g, y = z porque g es función.
  - Si uno está en f y el otro en g, x está en D y en E. Entonces una vitrina es f(x) y la otra es g(x). Por la condición, f(x) = g(x), así que y = z.

**Otra condición que sirve:** D ∩ E = ∅. La demostración es la misma, y el último caso no puede pasar: x tendría que estar en los dos conjuntos. Es más exigente que la anterior, porque prohíbe que las dos personas anoten la misma pieza.

**Si la tuya es otra,** tiene que alcanzar y respetar los dos límites del punto 4:

- **No repite la conclusión.** «Que f ∪ g cumpla la unicidad» no vale.
- **No obliga a que f y g sean la misma función.** «Que D = E y f(x) = g(x) para todo x de D» no vale.

Para ver si alcanza, usala en el caso de un par en f y el otro en g: de tu condición tiene que salir que y = z, o que ese caso no puede pasar.

**El objetivo 3 queda en «logrado»** si tenés las tres cosas: un contraejemplo, una condición que arregla la nota y respeta los dos límites, y una demostración para un x cualquiera, con las dos partes y con el renglón donde usás la condición.

| Error común | Qué falta |
|---|---|
| Comprobar la nota corregida solo en este museo | Un ejemplo no demuestra algo que vale para todos |
| Demostrar la unicidad y no la existencia | Falta decir de dónde sale el par de cada x |
| Decir «f y g son funciones, así que cada x tiene una sola imagen» | Falta el caso de un par en f y otro en g, que es donde fallaba la nota |
| Pedir que ninguna vitrina se repita | Eso habla de inyectividad. La daga seguiría con dos vitrinas |

## 5. Cómo seguir

- **Los tres objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** pedile la pieza y sus pares y buscalos en las planillas. Si habla de la demostración, pedile el renglón y el caso que falta, y comparalo con la parte 4.

**Para ir más lejos, si querés:** la primera condición es la más débil posible. Si f ∪ g es función y x está en D ∩ E, entonces (x, f(x)) y (x, g(x)) están en f ∪ g, y la unicidad obliga a que f(x) = g(x).

> **Fuente:** el caso, las tablas y la demostración son propios.
