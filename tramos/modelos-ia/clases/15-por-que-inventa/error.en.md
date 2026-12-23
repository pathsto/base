---
original: c0f607063c0d
---
# Notes on a community garden's assistant

Fictional case. A community garden is trying a model of pairs, which looks only at the last word and draws according to the proportions. This is its whole text:

```text
Eva tends the orchard <end>
Raúl tends the fountain <end>
Eva waters the orchard <end>
```

The list of tasks is complete: Eva tends the orchard and the fountain, and waters the orchard. Raúl tends the fountain.

Separately, they are measuring another assistant, which answers questions and states its confidence. A mistake takes away 2 and “I don't know” adds 0. These are its results:

| Stated | Answers | Correct |
| --- | --- | --- |
| 90 | 30 | 21 |
| 60 | 20 | 13 |

The notebook has **four wrong notes**.

- **A.** The model of pairs can write “Eva tends the fountain”. It is not in the text and it is true according to the list.
- **B.** It can also write “Raúl waters the orchard”, because all four words are in the text.
- **C.** “Raúl tends the orchard” is false and comes out more often than “Raúl tends the fountain”, which is in the text.
- **D.** On one type of question it gets 60 out of 100 right. There it is better for it to answer, because that is over half.
- **E.** If the penalty were 1/2, it would be better to answer even when getting 40 out of 100 right, because that is more than 1 out of 3.
- **F.** Where it stated 90 it got 70% right. In that group it stated too much.
- **G.** Where it stated 60 it got 65% right. In that group it stated a little too little.
- **H.** With the penalty of 2 it is better for it to answer all 50: that adds up to 34 right answers, and with only the ones where it stated 90, 21.
- **I.** Now that the exam has a penalty for mistakes, the model of pairs will write “Raúl tends the orchard” less often.

Write your verdict for each note. For each error, give the **evidence that refutes it**, the smallest test that shows it and the note you would sign. For each correct one, say what backs it. Keep your verdict before opening the solution.

The text, the tables and the notes are our own.
