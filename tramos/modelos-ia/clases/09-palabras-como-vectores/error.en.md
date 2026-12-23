---
original: 02b96164e648
---
# The garden report

Fictional case. A community garden compared the words in nine notes using vectors of neighbors. The notes are invented. The report has **four wrong statements**.

```text
the plant grows fast
the plant grows slowly
the weed grows fast
the garden is dry
the garden is damp
the soil is damp
today the soil is very dry
the hose waters the garden
the hose waters the soil
```

Window of 2, with one column for each word in the text, except where something else is stated. The similarities are rounded to two decimals. If a vector is all zeros, the report’s rule is to write “no data”.

The report says:

- **A.** The 0.91 between `plant` and `weed` comes from three columns: `the`, `grows` and `fast`.
- **B.** If the nine notes are copied again at the end, all the counts double and the similarities do not change.
- **C.** `hose` is more similar to `waters` than to `garden`: the products are 16 and 14.
- **D.** `garden` and `soil` do not share any note and their similarity is 0.91.
- **E.** With only the columns `dry`, `damp` and `waters`, the similarity between `plant` and `garden` is 0.
- **F.** The 0.83 between `dry` and `damp` shows that they mean something similar.
- **G.** `fast` and `dry` have a similarity of 0. That does not show that they mean the opposite.
- **H.** The 0.87 between `fast` and `slowly` comes from two columns: `plant` and `grows`.
- **I.** With a window of 1, `fast` and `slowly` end up less similar than with a window of 2.
- **J.** Without the `the` column, the similarity between `plant` and `weed` drops, and stays above 0.80.

Write down your verdict for each statement before going back to the readings. You can use a calculator. For each mistake, show the calculation or the note that refutes it and write a sentence you would sign. For each correct one, point out what supports it. Save your verdicts before opening the solution.

The notes and the report are our own.
