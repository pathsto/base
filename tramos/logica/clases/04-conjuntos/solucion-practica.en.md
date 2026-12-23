---
original: 23b7d69d21a8
---
# Back to your first prediction

## The book’s notation

The book has the solution to Examples 5.1.4 and 5.1.7 right below each one, and exercises 1 and 8 give feedback once you activate them. Here is only what this class adds.

The claim with a number to the left of ⊂ is “3 ⊂ C.” It’s meaningless because 3 isn’t a set, and ⊆ compares two sets. Two versions that make sense are 3 ∈ C, “the number 3 is an element of C,” and {3} ⊆ C, “every element of the set {3} is in C.” With the C of the example, both are true.

The empty set is a subset of every set because ∀x (x ∈ ∅ → x ∈ A) has no case with a true antecedent. It isn’t an element of every set: ∅ ∈ A asks that one of the elements of A be the empty set, and that depends on A.

## Operations on a ten-node network

| Set | Elements | Count |
|---|---|---|
| A ∩ B | {2, 7} | 2 |
| A ∪ B | {1, 2, 3, 4, 7, 8, 9} | 7 |
| A \ B | {1, 4, 9} | 3 |
| B \ A | {3, 8} | 2 |
| U \ A | {3, 5, 6, 8, 10} | 5 |

The count gives 5 + 4 − 2 = 7: nodes 2 and 7 are in A and in B, and adding without subtracting would count them twice.

- “With SSH open and a default password, off the guest network” is (A ∩ B) \ Z = {2}. Node 7 is in A ∩ B, but it’s also in Z.
- “With SSH open, without a default password and off the guest network” is A \ (B ∪ Z) = {1, 9}, because B ∪ Z = {2, 3, 4, 7, 8, 10}. (A \ B) \ Z gives the same: from {1, 4, 9} you drop 4, which is in Z. Removing B and then Z is removing B ∪ Z in one go.

| Node | x ∈ A | x ∈ B | U \ (A ∪ B) | (U \ A) ∩ (U \ B) | (U \ A) ∪ (U \ B) |
|---|---|---|---|---|---|
| 1 | T | F | F | F | T |
| 2 | T | T | F | F | F |
| 3 | F | T | F | F | T |
| 4 | T | F | F | F | T |
| 5 | F | F | T | T | T |
| 6 | F | F | T | T | T |
| 7 | T | T | F | F | F |
| 8 | F | T | F | F | T |
| 9 | T | F | F | F | T |
| 10 | F | F | T | T | T |

U \ (A ∪ B) and (U \ A) ∩ (U \ B) match: both give {5, 6, 10}. It’s De Morgan’s law from class 01, ¬(P ∨ Q) ≡ ¬P ∧ ¬Q, applied to “x is in A” and “x is in B.” The column for (U \ A) ∪ (U \ B), the last one in the table, gives F only for 2 and 7: it’s U \ (A ∩ B), the other De Morgan law.

A ∩ (B ∪ Z) = {2, 4, 7} and (A ∩ B) ∪ (A ∩ Z) = {2, 7} ∪ {4, 7} = {2, 4, 7}. They match because x ∈ A ∧ (x ∈ B ∨ x ∈ Z) is equivalent to (x ∈ A ∧ x ∈ B) ∨ (x ∈ A ∧ x ∈ Z), the distributive law for connectives.

## Inclusions that always hold

1. **If A ⊆ B, then A ∪ B = B.** First, B ⊆ A ∪ B: if x ∈ B, then x ∈ A ∨ x ∈ B. Next, A ∪ B ⊆ B: take x ∈ A ∪ B. If x ∈ B, you’re done. If x ∈ A, by the hypothesis A ⊆ B, x ∈ B. With both inclusions, A ∪ B = B.
2. **If A ⊆ B, then A ∩ B = A.** A ∩ B ⊆ A, because every x in A ∩ B satisfies x ∈ A. For A ⊆ A ∩ B, take x ∈ A. By the hypothesis, x ∈ B. So x ∈ A ∧ x ∈ B, that is, x ∈ A ∩ B.
3. **If A ⊆ B and A ≠ B, then B \ A ≠ ∅.** Suppose B \ A = ∅. Then no x satisfies x ∈ B ∧ x ∉ A, so every element of B is in A: B ⊆ A. Together with the hypothesis A ⊆ B, that gives A = B, which contradicts A ≠ B. So B \ A has some element. Both hypotheses were used: A ⊆ B for the equality and A ≠ B for the contradiction.
4. **If A ⊆ B and B ⊆ C, then A ⊆ C.** Take x ∈ A. By A ⊆ B, x ∈ B. By B ⊆ C, x ∈ C.
5. **Counterexample.** A = {1}, B = {1} and C = ∅. A ∪ B = {1} = A ∪ C, but B ≠ C. The union doesn’t keep track of where each element came from: the 1 in B was already in A.

With the sets from the previous block you can see 2: A ∩ B = {2, 7} is included in A, and (A ∩ B) ∩ A gives {2, 7} again.

## A verdict on the network’s lists

- **(i)** It’s E ⊆ I. It’s false: dev responds from the internet and isn’t listed in the inventory. To argue that it fails, you have to show that E \ I = {dev} isn’t empty.
- **(ii)** E ∩ S = {vpn, wiki} and (E ∩ S) \ C = {vpn}. It’s true: wiki has a backup copy and vpn doesn’t.
- **(iii)** In the table, E ∪ S = {web, vpn, wiki, dev, db, backup} and (E ∪ S) \ M = {dev, backup}. Also, E \ M = {dev} and S \ M = {backup}, so their union gives {dev, backup}. It always holds: (x ∈ E ∨ x ∈ S) ∧ x ∉ M is equivalent to (x ∈ E ∧ x ∉ M) ∨ (x ∈ S ∧ x ∉ M), by the distributive law.
- **(iv)** It’s false in the table and, therefore, it doesn’t always hold. S ∩ C = {wiki, db, backup}, so E \ (S ∩ C) = {web, vpn, dev}. On the other hand, E \ S = {web, dev} and E \ C = {vpn, dev}, and their intersection is {dev}. web and vpn refute it. Removing an element of S ∩ C asks for ¬(x ∈ S ∧ x ∈ C), which by De Morgan is x ∉ S ∨ x ∉ C. The correct version is E \ (S ∩ C) = (E \ S) ∪ (E \ C).

| Device | E | S ∩ C | E \ (S ∩ C) | E \ S | E \ C | (E \ S) ∩ (E \ C) |
|---|---|---|---|---|---|---|
| web | T | F | T | T | F | F |
| vpn | T | F | T | F | T | F |
| wiki | T | T | F | F | F | F |
| dev | T | F | T | T | T | T |

(The other four devices aren’t in E and give F in every difference column.)

**On the proposal.** Without dev, E = {web, vpn, wiki}, and E ⊆ I and E ⊆ M become true. But S ⊆ C is still false because of vpn, which has no backup copy, and taking dev off doesn’t touch S or C. The proposal fixes the inclusions about exposed devices by shrinking E, not by adding inventory or monitoring. For vpn’s backup, the only way out is to add vpn to C or take it out of S.

To make (i) true, one cell is enough: list dev in the inventory. It also works if dev stops responding from the internet. In that case E ∪ S and (E ∪ S) \ M change, since they no longer have dev, and E ⊆ M becomes true.

> **Source of the worked solution.** Our own solution. Proofs 1 to 3 solve problems from Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which doesn’t publish solutions: there was nothing to check them against. They were checked with the sets from the second block. The solutions to Levin’s examples stay in the book and aren’t copied.
