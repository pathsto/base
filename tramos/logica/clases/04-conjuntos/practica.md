**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel y esta consigna. Al cerrar cada bloque, documentación: las secciones de *Discrete Mathematics* de Levin y de *Sets, Logic, Computation* que se indican, en inglés, recién después de anotar qué esperás encontrar.

# ¿Qué elementos quedan en cada lista?

Antes de calcular, anotá qué esperás. Antes de abrir una solución o la corrección del libro, anotá qué esperás que confirme. Conservá los intentos aunque los corrijas. En cada bloque dejá escrito cómo comprobaste cada resultado y qué elemento lo decide.

## La notación del libro (35 min)

Abrí [Discrete Mathematics: An Open Introduction, §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html), de Oscar Levin, y leé las subsecciones *Notation* y *Relationships between Sets*. El libro escribe $\overline{A}$ para el complemento. Para «es subconjunto de» usa ⊆ y también ⊂, que en su tabla de símbolos indica un subconjunto distinto del conjunto entero. En el ejemplo 5.1.4 podés leer ⊂ como ⊆.

1. En el ejemplo 5.1.4 hay nueve afirmaciones. Para cada una, decidí si es verdadera, falsa o si no tiene sentido (*meaningless*), y escribí por qué en una línea. Recién después abrí *Solution* y compará.
2. Leé *Operations on Sets*. En el ejemplo 5.1.7, calculá los nueve conjuntos en tu hoja antes de abrir la solución.
3. Resolvé los ejercicios 1 y 8 de §5.1. Anotá tu respuesta en papel, después tocá *Activate*, escribila en el libro y usá la corrección automática. Si tocás *Randomize*, el libro cambia los números; trabajá con los que muestra.

En el ejemplo 5.1.4, ¿qué afirmación usa ⊂ con un número a la izquierda? Escribí dos versiones de ella que sí tengan sentido, una con ∈ y otra con ⊆.

**Para retomar**, guardá tus decisiones del ejemplo 5.1.4 con su razón. Al volver, explicá sin mirar por qué el vacío es subconjunto de cualquier conjunto pero no elemento de cualquier conjunto.

## Operaciones en una red de diez nodos (45 min)

Caso ficticio. Una red de prueba tiene diez nodos, numerados del 1 al 10. El universo es U = {1, 2, …, 10}.

- A: nodos con SSH abierto. A = {1, 2, 4, 7, 9}.
- B: nodos con contraseña por defecto. B = {2, 3, 7, 8}.
- Z: nodos de la red de invitados. Z = {3, 4, 7, 10}.

Antes de calcular, predecí cuántos elementos va a tener cada resultado.

1. Calculá A ∩ B, A ∪ B, A \ B, B \ A y U \ A.
2. Comprobá con tus resultados que |A ∪ B| = |A| + |B| − |A ∩ B|.
3. Escribí con conjuntos y calculá «nodos con SSH abierto y contraseña por defecto que no están en la red de invitados». Hacé lo mismo con «nodos con SSH abierto que no tienen contraseña por defecto ni están en la red de invitados». Para la segunda, calculá también (A \ B) \ Z y compará.
4. Armá un cuadro de pertenencia con una fila por nodo y columnas para x ∈ A y x ∈ B. Agregá columnas para U \ (A ∪ B), (U \ A) ∩ (U \ B) y (U \ A) ∪ (U \ B). ¿Qué dos columnas coinciden? ¿Con qué equivalencia de la clase 01 se corresponde?
5. Calculá A ∩ (B ∪ Z) y (A ∩ B) ∪ (A ∩ Z). ¿Coinciden? Explicá con conectores por qué.

**Para retomar**, guardá el cuadro y las cinco respuestas. Al volver, reescribí sin mirar la condición de pertenencia de U \ (A ∪ B) con conectores.

## Inclusiones que valen siempre (40 min)

Ahora los conjuntos son cualesquiera, no los de un caso. Para demostrar A ⊆ B, tomá un elemento cualquiera x de A y mostrá que está en B. Para demostrar A = B, demostrá A ⊆ B y B ⊆ A. Antes de cada demostración, probá la afirmación con los conjuntos del bloque anterior y anotá si esperás que valga siempre.

1. Si A ⊆ B, entonces A ∪ B = B.
2. Si A ⊆ B, entonces A ∩ B = A.
3. Si A ⊆ B y A ≠ B, entonces B \ A ≠ ∅.
4. Si A ⊆ B y B ⊆ C, entonces A ⊆ C.
5. Refutá con el ejemplo más chico que encuentres: «Si A ∪ B = A ∪ C, entonces B = C».

En la 3, decí qué hipótesis usaste en cada paso. En la 5, explicá qué información se pierde al hacer la unión.

Las afirmaciones 1 a 3 son los problemas 1.4, 1.5 y 1.7 de [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 1. El libro no publica sus soluciones: comprobá cada paso probando con conjuntos concretos y después contrastá con la resolución de esta clase. La 4 es la primera parte del ejercicio 25 de [Levin, §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html). Leé la pista que trae el libro recién si te trabás.

**Para retomar**, guardá las cuatro demostraciones y el contraejemplo. Al volver, rehacé la 2 sin mirar.

## Un dictamen sobre las listas de la red (45 min)

Volvé a la red de prueba ficticia de las lecturas, con sus ocho equipos. Sumamos I, los equipos que figuran en el inventario.

| Equipo | E: responde desde internet | S: datos sensibles | C: tiene un backup | M: monitoreo | I: en el inventario |
|---|---|---|---|---|---|
| web | V | F | V | V | V |
| vpn | V | V | F | V | V |
| wiki | V | V | V | V | V |
| dev | V | F | F | F | F |
| db | F | V | V | V | V |
| backup | F | V | V | F | V |
| print | F | F | F | F | V |
| nas | F | F | V | F | V |

Un compañero preparó estas afirmaciones para la responsable de sistemas.

- (i) «Todos los equipos que responden desde internet figuran en el inventario.»
- (ii) «En la lista de prioridad, E ∩ S, solo vpn no tiene ningún backup.»
- (iii) «(E ∪ S) \ M = (E \ M) ∪ (S \ M), y vale para cualquier E, S y M.»
- (iv) «E \ (S ∩ C) = (E \ S) ∩ (E \ C), y vale para cualquier E, S y C.»

La responsable propone sacar dev de la red. Así, dice, todos los expuestos quedan inventariados y monitoreados, y la política «todo equipo con datos sensibles tiene un backup» se cumple.

Redactá un dictamen. Para cada afirmación, escribila con conjuntos, decidí si es verdadera en este cuadro y, en (iii) y (iv), si vale siempre. Justificalo con conectores o con un contraejemplo. Para (i), decí qué conjunto habría que mostrar no vacío para sostener que falla. Incluí tu opinión sobre la propuesta, con evidencia. Otra persona tiene que poder reproducir cada conjunto que des con el cuadro.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese cálculo. Si todo coincide, cambiá una sola celda del cuadro para que (i) pase a ser verdadera y explicá qué otra afirmación cambia.

> **Fuentes de los cuatro bloques.** El primero remite a Oscar Levin, [Discrete Mathematics: An Open Introduction, 4.ª ed., §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): solo se enlaza y no se copian sus ejemplos ni sus ejercicios. El tercero adapta los problemas 1.4, 1.5 y 1.7 de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): traducción y reformulación de la 3 sin el símbolo ⊊. La afirmación 4 sigue la idea del ejercicio 25 de Levin, con redacción propia. El segundo bloque, el contraejemplo de la 5 y el cuarto bloque son casos propios y ficticios.
