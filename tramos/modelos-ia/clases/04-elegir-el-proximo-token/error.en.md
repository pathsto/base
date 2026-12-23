---
original: 7a3174d256dd
---
# Notes on a harbor table

Fictional case. The notebook has **four wrong notes**. This is the table:

| Current | Next and how many times |
| --- | --- |
| `a` | `ship` 2, `train` 5, `boat` 3 |
| `train` | `awaits` 3, `<end>` 1 |
| `awaits` | `a` 4, `<end>` 1 |
| `ship` | `<end>` 1, `awaits` 1 |
| `boat` | `<end>` 3 |

The class rules apply: a limit of 8 words, counting the first one; in a tie the first in the row is chosen; numbers are rounded to 3 decimals.

- **J.** With the most-likely rule, “a train awaits a ship” comes out from `a` and it ends.
- **K.** With the number 0.2 and temperature 1, `train` comes out in the `a` row.
- **L.** With temperature 2, the `awaits` row ends up at 0.894 and 0.447.
- **M.** With temperature 1/2, the `awaits` row ends up at 0.941 and 0.059.
- **N.** With temperature 2, `ship` is still the least likely in its row.
- **O.** With the number 0.7 and temperature 1, `train` comes out in the `a` row.
- **P.** With temperature 2, `<end>` still cannot come out right after `a`.
- **Q.** With the most-likely rule, the sentence is the same with temperature 1/2 as with 2.
- **R.** The list 0.69 · 0.20 · 0.90 gives the same sentence with temperature 1 as with 2.

Write your verdict for each note before doing any calculations. Then do them. For each error, show the calculation that refutes it and write a note you would sign. For each correct one, point out what backs it. Save your verdict before opening the solution.

The table and the notes are our own.
