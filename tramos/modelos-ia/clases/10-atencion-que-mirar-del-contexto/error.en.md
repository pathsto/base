---
original: 109e5c9afecf
---
# Notes on luis closes doors

Fictional case. Someone calculated the attention of three tokens with the method from the class: each one looks backwards and at itself, with powers of 2. The vectors are invented. The calculations in both tables are right.

| Place | Token | Vector |
| --- | --- | --- |
| 1 | `luis` | (2, 1) |
| 2 | `closes` | (0, 1) |
| 3 | `doors` | (1, −1) |

| Row | Scores | Weights | Result |
| --- | --- | --- | --- |
| `luis` | 5 | 1 | (2, 1) |
| `closes` | 1, 1 | 0.5, 0.5 | (1, 1) |
| `doors` | 1, −1, 2 | 0.308, 0.077, 0.615 | (1.231, −0.231) |

With the result of the last row, a program did more calculations and wrote the most likely word: `slowly`. Those calculations are not shown.

The notebook has **four wrong notes**. A note that claims something these data cannot tell also counts as wrong.

- **A.** In the row `doors`, `luis` weighs four times as much as `closes`, because their scores are 2 points apart.
- **B.** In the row `doors`, `closes` has a score of −1. That is why its vector is subtracted from the average, and that is where the −0.231 comes from.
- **C.** With any other vector in the place of `doors`, the rows `luis` and `closes` stay as they are.
- **D.** If `closes` is taken out of the sentence and the calculation is done again, in the row `doors` the weights of `luis` and `doors` go up to 0.333 and 0.667.
- **E.** If `luis` now has the vector (5, 1), its score with `closes` is still 1. The weights in that row do not change, and neither does the result.
- **F.** If powers of *e* are used instead of 2, the scores are the same, so the row `doors` keeps its weights.
- **G.** If both numbers of `luis` are doubled, its score in the row `doors` doubles, but its weight does not quite double.
- **H.** Only `luis` was changed, to a token with vector (0, −1), everything was run again and `quickly` came out. In this sentence, that place influenced what was written, even though the row `doors` has the same weights as before.
- **I.** `doors` has the highest weight in the last row, 0.615. Of the three words, it is the one that most influenced `slowly` coming out.

Write your verdict for each note before doing any calculations. Then check with a calculator or with `attention.py`. For each error, give the **evidence that refutes it** or the missing piece of data, the smallest test that shows it, and write the note you would sign. For each correct one, say what backs it. Keep your verdict before opening the solution.

The sentence and the notes are our own.
