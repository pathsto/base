---
original: d58638c4ae1a
---
# Notes on a table about tea

Fictional case. Someone trained the program from the practice on this text, with step 0.1, 100 passes and every score at 0:

```text
tea with milk and tea with lemon and coffee with milk <end>
```

These are three rows, with the scores rounded to 1 decimal and the probabilities to 3:

| Row | tea | with | milk | and | lemon | coffee | `<end>` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `with`, scores | −10.0 | −10.0 | 4.1 | −10.0 | 3.1 | −10.0 | −10.0 |
| `with`, probabilities | 0.0 | 0.0 | 0.667 | 0.0 | 0.333 | 0.0 | 0.0 |
| `milk`, scores | −10.0 | −10.0 | −10.0 | 3.6 | −10.0 | −10.0 | 3.6 |
| `milk`, probabilities | 0.0 | 0.0 | 0.0 | 0.5 | 0.0 | 0.0 | 0.5 |
| `<end>`, scores | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| `<end>`, probabilities | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 | 0.143 |

The notebook has **four wrong notes**.

- **A.** In the row `with`, `milk` is 1 point ahead of `lemon`. That is why it is twice as likely, even though 4.1 is not twice 3.1.
- **B.** `tea` after `with` has probability 0.0. With temperature 1, no matter how many draws are made, this table cannot choose it.
- **C.** With the counted table, if `tea` follows `with` in a new text, the average surprise of that text cannot be calculated. With the trained table, however, it can.
- **D.** Another run started with everything at 5 and left `milk` at 9.1, `lemon` at 8.1 and the rest at −5.0. It gives `lemon` more probability than the first one.
- **E.** The row `<end>` gives 0.143 to each token. That did not come from any pair in the text: it is what seven equal scores give.
- **F.** If temperature 2 is used, `lemon` goes from 3.1 to 1.55 points. Since the score goes down, its probability in the row `with` also goes down.
- **G.** With 100 more passes, `tea` after `with` ends up even lower, although the output to 3 decimals shows the same.
- **H.** The row `milk` ended in a tie because it needed more training. With more passes, one of the two scores beats the other.
- **I.** If 10 points are added only to the row `with`, the average surprise of the text does not change.

Write your verdict for each note before doing any calculations. Then check with a calculator or with `train.py`, changing the text. For each error, give the **evidence that refutes it**, the smallest test that shows it, and write the note you would sign. For each correct one, say what backs it. Keep your verdict before opening the solution.

The text and the notes are our own.
