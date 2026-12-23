---
original: 8f5d2e85744e
---
# When is one list inside another?

Go back to the fictional test network from the previous block, with E = {web, vpn, wiki, dev} and S = {vpn, wiki, db, backup}. We add one more list.

- C: the devices that have a backup copy. C = {web, wiki, db, backup, nas}.

In Zach’s words, “if every element of a set A is also an element of B, then we say that A is a **subset** of B, and write A ⊆ B.” It’s a universal with an arrow, as in class 03.

$$
A \subseteq B \quad \text{if and only if} \quad \forall x\,(x \in A \to x \in B)
$$

## A worked case

The office policy says, “Every device with sensitive data has a backup copy.” In sets, that’s S ⊆ C. Work out the arrow for each device in the universe.

| Device | x ∈ S | x ∈ C | x ∈ S → x ∈ C |
|---|---|---|---|
| web | F | T | T |
| vpn | T | F | F |
| wiki | T | T | T |
| dev | F | F | T |
| db | T | T | T |
| backup | T | T | T |
| print | F | F | T |
| nas | F | T | T |

vpn is in S and isn’t in C: it’s a counterexample, and one is enough. The policy isn’t met. Its negation is the one from class 03.

$$
S \not\subseteq C \quad \text{if and only if} \quad \exists x\,(x \in S \land x \notin C)
$$

Put as an operation, S ⊈ C exactly when S \ C isn’t empty. Here S \ C = {vpn}.

The devices outside S don’t put the policy to the test: web, dev, print and nas give T with a false antecedent. That’s why **the empty set is included in every set**. With A = ∅ there’s no element that could be a counterexample.

Watch out for the converse. C ⊆ S is a different claim, and it’s false because of web, which has a backup and doesn’t store sensitive data. If both inclusions hold, A ⊆ B and B ⊆ A, the sets have the same elements: A = B.

Don’t mix up ∈ and ⊆ either. vpn ∈ S says that the device vpn is an element. {vpn} ⊆ S says that every element of the set {vpn} is in S. On the other hand, {vpn} ∈ S is false: the elements of S are devices, not sets.

To decide A ⊆ B, follow this path.

```mermaid
flowchart TD
  accTitle: How to decide whether A is included in B
  accDescr: You check the elements of A one at a time. If one of them isn’t in B, it’s a counterexample and A isn’t included in B. If none is left to check, A is included in B.
  A{Is any element of A left to check?} -->|no| B[A ⊆ B: you checked them all]
  A -->|yes| C{Is that element in B?}
  C -->|yes| A
  C -->|no| D[A ⊈ B: it’s a counterexample]
```

## Complete the case

We add M, the devices with monitoring: M = {web, vpn, wiki, db}. Does M ⊆ E ∪ S hold? From the previous block you know that E ∪ S = {web, vpn, wiki, dev, db, backup}. web, vpn and wiki are already checked: all three are in E. On your sheet, check the missing element, say which list it comes from and decide. Then decide whether E ⊆ M holds and which device decides it.

> **Source.** Adapted from Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 1, §1.2 (Definition 1.5, Examples 1.6 and 1.7, Proposition 1.8 and Definition 1.9), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Fictional network, table by element and our own diagram.
