# Volvé a tu primera predicción

## La notación del libro

El libro trae la solución de los ejemplos 5.1.4 y 5.1.7 debajo de cada uno, y los ejercicios 1 y 8 se corrigen al activarlos. Acá va solo lo que agrega esta clase.

La afirmación con un número a la izquierda de ⊂ es «3 ⊂ C». No tiene sentido porque 3 no es un conjunto, y ⊆ compara dos conjuntos. Dos versiones con sentido son 3 ∈ C, «el número 3 es elemento de C», y {3} ⊆ C, «todo elemento del conjunto {3} está en C». Con el C del ejemplo, las dos son verdaderas.

El vacío es subconjunto de cualquier conjunto porque ∀x (x ∈ ∅ → x ∈ A) no tiene ningún caso con el antecedente verdadero. No es elemento de cualquier conjunto: ∅ ∈ A pide que uno de los elementos de A sea el conjunto vacío, y eso depende de A.

## Operaciones en una red de diez nodos

| Conjunto | Elementos | Cantidad |
|---|---|---|
| A ∩ B | {2, 7} | 2 |
| A ∪ B | {1, 2, 3, 4, 7, 8, 9} | 7 |
| A \ B | {1, 4, 9} | 3 |
| B \ A | {3, 8} | 2 |
| U \ A | {3, 5, 6, 8, 10} | 5 |

La cuenta da 5 + 4 − 2 = 7: los nodos 2 y 7 están en A y en B, y la suma sin restar los contaría dos veces.

- «Con SSH abierto y contraseña por defecto, fuera de la red de invitados» es (A ∩ B) \ Z = {2}. El nodo 7 está en A ∩ B, pero también en Z.
- «Con SSH abierto, sin contraseña por defecto y fuera de la red de invitados» es A \ (B ∪ Z) = {1, 9}, porque B ∪ Z = {2, 3, 4, 7, 8, 10}. (A \ B) \ Z da lo mismo: de {1, 4, 9} se va el 4, que está en Z. Sacar B y después Z es sacar B ∪ Z de una vez.

| Nodo | x ∈ A | x ∈ B | U \ (A ∪ B) | (U \ A) ∩ (U \ B) | (U \ A) ∪ (U \ B) |
|---|---|---|---|---|---|
| 1 | V | F | F | F | V |
| 2 | V | V | F | F | F |
| 3 | F | V | F | F | V |
| 4 | V | F | F | F | V |
| 5 | F | F | V | V | V |
| 6 | F | F | V | V | V |
| 7 | V | V | F | F | F |
| 8 | F | V | F | F | V |
| 9 | V | F | F | F | V |
| 10 | F | F | V | V | V |

Coinciden U \ (A ∪ B) y (U \ A) ∩ (U \ B): las dos dan {5, 6, 10}. Es la ley de De Morgan de la clase 01, ¬(P ∨ Q) ≡ ¬P ∧ ¬Q, aplicada a «x está en A» y «x está en B». La columna de (U \ A) ∪ (U \ B), la última del cuadro, da F solo en 2 y 7: es U \ (A ∩ B), la otra ley de De Morgan.

A ∩ (B ∪ Z) = {2, 4, 7} y (A ∩ B) ∪ (A ∩ Z) = {2, 7} ∪ {4, 7} = {2, 4, 7}. Coinciden porque x ∈ A ∧ (x ∈ B ∨ x ∈ Z) equivale a (x ∈ A ∧ x ∈ B) ∨ (x ∈ A ∧ x ∈ Z), la distributiva de los conectores.

## Inclusiones que valen siempre

1. **Si A ⊆ B, entonces A ∪ B = B.** Primero, B ⊆ A ∪ B: si x ∈ B, entonces x ∈ A ∨ x ∈ B. Después, A ∪ B ⊆ B: tomá x ∈ A ∪ B. Si x ∈ B, listo. Si x ∈ A, por la hipótesis A ⊆ B, x ∈ B. Con las dos inclusiones, A ∪ B = B.
2. **Si A ⊆ B, entonces A ∩ B = A.** A ∩ B ⊆ A, porque todo x de A ∩ B cumple x ∈ A. Para A ⊆ A ∩ B, tomá x ∈ A. Por la hipótesis, x ∈ B. Entonces x ∈ A ∧ x ∈ B, es decir, x ∈ A ∩ B.
3. **Si A ⊆ B y A ≠ B, entonces B \ A ≠ ∅.** Suponé que B \ A = ∅. Entonces ningún x cumple x ∈ B ∧ x ∉ A, así que todo elemento de B está en A: B ⊆ A. Junto con la hipótesis A ⊆ B, queda A = B, y eso contradice A ≠ B. Por lo tanto, B \ A tiene algún elemento. Se usaron las dos hipótesis: A ⊆ B para la igualdad y A ≠ B para la contradicción.
4. **Si A ⊆ B y B ⊆ C, entonces A ⊆ C.** Tomá x ∈ A. Por A ⊆ B, x ∈ B. Por B ⊆ C, x ∈ C.
5. **Contraejemplo.** A = {1}, B = {1} y C = ∅. A ∪ B = {1} = A ∪ C, pero B ≠ C. La unión no guarda de dónde vino cada elemento: el 1 de B ya estaba en A.

Con los conjuntos del bloque anterior se ve la 2: A ∩ B = {2, 7} está incluido en A, y (A ∩ B) ∩ A vuelve a dar {2, 7}.

## Un dictamen sobre las listas de la red

- **(i)** Es E ⊆ I. Es falsa: dev responde desde internet y no figura en el inventario. Para sostener que falla, hay que mostrar que E \ I = {dev} no es vacío.
- **(ii)** E ∩ S = {vpn, wiki} y (E ∩ S) \ C = {vpn}. Es verdadera: wiki tiene un backup y vpn no.
- **(iii)** En el cuadro, E ∪ S = {web, vpn, wiki, dev, db, backup} y (E ∪ S) \ M = {dev, backup}. Además, E \ M = {dev} y S \ M = {backup}, así que la unión de las dos da {dev, backup}. Vale siempre: (x ∈ E ∨ x ∈ S) ∧ x ∉ M equivale a (x ∈ E ∧ x ∉ M) ∨ (x ∈ S ∧ x ∉ M), por la distributiva.
- **(iv)** Es falsa en el cuadro y, por lo tanto, no vale siempre. S ∩ C = {wiki, db, backup}, así que E \ (S ∩ C) = {web, vpn, dev}. En cambio, E \ S = {web, dev} y E \ C = {vpn, dev}, y su intersección es {dev}. web y vpn la refutan. Sacar un elemento de S ∩ C pide ¬(x ∈ S ∧ x ∈ C), que por De Morgan es x ∉ S ∨ x ∉ C. Lo correcto es E \ (S ∩ C) = (E \ S) ∪ (E \ C).

| Equipo | E | S ∩ C | E \ (S ∩ C) | E \ S | E \ C | (E \ S) ∩ (E \ C) |
|---|---|---|---|---|---|---|
| web | V | F | V | V | F | F |
| vpn | V | F | V | F | V | F |
| wiki | V | V | F | F | F | F |
| dev | V | F | V | V | V | V |

(Los otros cuatro equipos no están en E y dan F en todas las columnas de diferencias.)

**Sobre la propuesta.** Sin dev, E = {web, vpn, wiki}, y E ⊆ I y E ⊆ M pasan a ser verdaderas. Pero S ⊆ C sigue siendo falsa por vpn, que no tiene ningún backup, y sacar dev no toca S ni C. La propuesta arregla las inclusiones de los expuestos achicando E, no agregando inventario ni monitoreo. Para que se cumpla la política, la única salida es que vpn tenga un backup y pase a C, o que deje de guardar datos sensibles y salga de S.

Para que (i) pase a ser verdadera alcanza con una celda: anotar dev en el inventario. También sirve que dev deje de responder desde internet. En ese caso cambian E ∪ S y (E ∪ S) \ M, que pasan a no tener a dev, y E ⊆ M se vuelve verdadera.

> **Fuente de la resolución.** Resolución propia. Las demostraciones 1 a 3 resuelven problemas de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), que no publica soluciones: no hubo con qué cotejarlas. Se comprobaron con los conjuntos del segundo bloque. Las soluciones de los ejemplos de Levin quedan en el libro y no se copian.
