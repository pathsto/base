---
original: 52f346dc8df5
---
**Allowed help:** none on your first attempt at each block, with paper and these instructions. When you close each block, documentation: the indicated sections of Levin’s *Discrete Mathematics* and of *Sets, Logic, Computation*, only after you write down what you expect to find.

# Which elements end up on each list?

Before calculating, write down what you expect. Before opening a solution or the book’s feedback, write down what you expect it to confirm. Keep your attempts even if you correct them. In each block, write down how you checked each result and which element decides it.

## The book’s notation (35 min)

Open [Discrete Mathematics: An Open Introduction, §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html), by Oscar Levin, and read the subsections *Notation* and *Relationships between Sets*. The book writes $\overline{A}$ for the complement. For “is a subset of” it uses ⊆ and also ⊂, which its symbol table describes as a subset that isn’t the whole set. In Example 5.1.4 you can read ⊂ as ⊆.

1. Example 5.1.4 has nine claims. For each one, decide whether it’s true, false or *meaningless*, and write why in one line. Only then open *Solution* and compare.
2. Read *Operations on Sets*. In Example 5.1.7, work out the nine sets on your sheet before opening the solution.
3. Solve exercises 1 and 8 of §5.1. Write your answer on paper, then click *Activate*, type it into the book and use the automatic feedback. If you click *Randomize*, the book changes the numbers; work with the ones it shows.

In Example 5.1.4, which claim uses ⊂ with a number on the left? Write two versions of it that do make sense, one with ∈ and one with ⊆.

**To pick up again**, save your decisions on Example 5.1.4 with their reasons. When you come back, explain without looking why the empty set is a subset of every set but not an element of every set.

## Operations on a ten-node network (45 min)

Imagine a test network with ten nodes, numbered 1 to 10. The universe is U = {1, 2, …, 10}.

- A: nodes with SSH open. A = {1, 2, 4, 7, 9}.
- B: nodes with a default password. B = {2, 3, 7, 8}.
- Z: nodes on the guest network. Z = {3, 4, 7, 10}.

Before calculating, predict how many elements each result will have.

1. Work out A ∩ B, A ∪ B, A \ B, B \ A and U \ A.
2. Check with your results that |A ∪ B| = |A| + |B| − |A ∩ B|.
3. Write with sets and work out “nodes with SSH open and a default password that aren’t on the guest network.” Do the same with “nodes with SSH open that have neither a default password nor a place on the guest network.” For the second, also work out (A \ B) \ Z and compare.
4. Build a membership table with one row per node and columns for x ∈ A and x ∈ B. Add columns for U \ (A ∪ B), (U \ A) ∩ (U \ B) and (U \ A) ∪ (U \ B). Which two columns match? Which equivalence from class 01 does that correspond to?
5. Work out A ∩ (B ∪ Z) and (A ∩ B) ∪ (A ∩ Z). Do they match? Explain why with connectives.

**To pick up again**, save the table and the five answers. When you come back, rewrite without looking the membership condition of U \ (A ∪ B) with connectives.

## Inclusions that always hold (40 min)

Now the sets are arbitrary, not the ones from a case. To prove A ⊆ B, take an arbitrary element x of A and show that it’s in B. To prove A = B, prove A ⊆ B and B ⊆ A. Before each proof, try the claim with the sets from the previous block and write down whether you expect it to always hold.

1. If A ⊆ B, then A ∪ B = B.
2. If A ⊆ B, then A ∩ B = A.
3. If A ⊆ B and A ≠ B, then B \ A ≠ ∅.
4. If A ⊆ B and B ⊆ C, then A ⊆ C.
5. Refute with the smallest example you can find: “If A ∪ B = A ∪ C, then B = C.”

In 3, say which hypothesis you used at each step. In 5, explain what information is lost when you take the union.

Claims 1 to 3 are Problems 1.4, 1.5 and 1.7 of [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 1. Zach states 3 as “Prove that if A ⊊ B, then B \ A ≠ ∅,” where A ⊊ B means A ⊆ B but A ≠ B. The book doesn’t publish its solutions: check each step by trying concrete sets and then compare with this class’s worked solution. Claim 4 is the first part of exercise 25 of [Levin, §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html). Read the book’s hint only if you get stuck.

**To pick up again**, save the four proofs and the counterexample. When you come back, redo 2 without looking.

## A verdict on the network’s lists (45 min)

Go back to the fictional test network from the readings, with its eight devices. We add I, the devices listed in the inventory.

| Device | E: responds from the internet | S: sensitive data | C: backup copy | M: monitoring | I: in the inventory |
|---|---|---|---|---|---|
| web | T | F | T | T | T |
| vpn | T | T | F | T | T |
| wiki | T | T | T | T | T |
| dev | T | F | F | F | F |
| db | F | T | T | T | T |
| backup | F | T | T | F | T |
| print | F | F | F | F | T |
| nas | F | F | T | F | T |

A colleague prepared these claims for the head of IT.

- (i) “Every device that responds from the internet is listed in the inventory.”
- (ii) “On the priority list, E ∩ S, only vpn has no backup copy.”
- (iii) “(E ∪ S) \ M = (E \ M) ∪ (S \ M), and it holds for any E, S and M.”
- (iv) “E \ (S ∩ C) = (E \ S) ∩ (E \ C), and it holds for any E, S and C.”

The head of IT proposes taking dev off the network. That way, she says, every exposed device ends up inventoried and monitored, and the policy “every device with sensitive data has a backup copy” is met.

Write a verdict. For each claim, write it with sets, decide whether it’s true in this table and, for (iii) and (iv), whether it always holds. Justify it with connectives or with a counterexample. For (i), say which set you’d have to show is nonempty to argue that it fails. Include your opinion on the proposal, with evidence. Someone else has to be able to reproduce every set you give from the table.

**To pick up again**, save the verdict and the predictions from all four blocks. Copy your results into the practice submission. After comparing with the worked solution, mark the first difference and redo that calculation. If everything matches, change a single cell of the table so that (i) becomes true and explain which other claim changes.

> **Sources for all four blocks.** The first points to Oscar Levin, [Discrete Mathematics: An Open Introduction, 4th ed., §5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it’s only linked, and its examples and exercises aren’t copied. The third adapts Problems 1.4, 1.5 and 1.7 of Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), Chapter 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): 3 is restated without the symbol ⊊, and Zach’s wording is quoted. Claim 4 follows the idea of exercise 25 of Levin, in our own words. The second block, the counterexample in 5 and the fourth block are our own fictional cases.
