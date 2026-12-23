---
original: 16d33cf70266
---
# Notes on a network that looks for agreement

Fictional case. Two people review the same answer from a model. A is 1 if the first one marks it as correct, and B, if the second one does. A two-layer network switches on when the two agree: neither marks it or both do. Each unit switches on if its sum is **greater** than the threshold.

| Unit | Receives | Weights | Threshold |
| --- | --- | --- | --- |
| P | A and B | 2 and 2 | 1 |
| Q | A and B | 2 and 1 | 2 |
| Output | P and Q | −2 and 2 | −1 |

The notebook has **four wrong notes**. A note is wrong if what it claims fails or if the reason it gives fails.

- **A.** When only one person marks, the output unit always receives 1 and 0, no matter which of the two marked.
- **B.** If the threshold of P goes up from 1 to 2, the output does not change in any row.
- **C.** If the weight of A in Q goes up from 2 to 3, the output changes in a single row, the one with A alone, because in the others Q gives the same as before.
- **D.** With A alone, Q adds up to 2 and stays off, even though A has the larger of the two weights.
- **E.** A single unit that receives A and B cannot produce this table. We know because 343 combinations were tried and none worked.
- **F.** If nobody marks, all three sums are 0. With everything at 0 there is nothing to switch a unit on, so all three stay off.
- **G.** If the weight of B in Q goes up from 1 to 2, the output does not change in any row, because Q still switches on only when both mark.
- **H.** If Q is removed and the output receives only P, with the same weight and the same threshold, the network switches on only when nobody marks, because in the other three rows the output adds up to −2.
- **I.** The weight of Q in the output can go down from 2 to 1 without changing the table, because it is still positive.

Write your verdict for each note before doing any calculation. Then check by hand or with `layers.py`. For each error, give the **evidence that refutes it**, the smallest test that shows it, and write the note you would sign. For each correct one, one line is enough: which row or which sum backs it. Save your judgment before opening the solution.

The network and the notes are our own.
