---
original: a2871b6b5691
---
# Notes on a row for “is”

Fictional case. In a text, after “is” came “far” 2 times and “near” 3. p is the probability of “far” and the counted proportion is 0.4. Someone used the `adjust` function from reading 3 and saved this:

```text
adjust(0.9, 0.2, 2, 3)   gives [0.5, 2]
adjust(0.9, 0.05, 2, 3)  gives [0.4, 10]
adjust(0.4, 0.2, 2, 3)   gives [0.4, 0]
```

| p | 0.3 | 0.35 | 0.4 | 0.45 | 0.5 | 0.7 | 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Average surprise | 1.004 | 0.979 | 0.971 | 0.978 | 1.000 | 1.248 | 2.054 |

The three outputs and the table are right. Of the eight notes below, **three are wrong**.

- **A.** With step 0.2, p went from 0.9 to 0.7 and from 0.7 to 0.5. It stopped there because 0.3 and 0.7 give more average surprise than 0.5.
- **B.** 0.3 and 0.5 are at the same distance from 0.4, so they give the same average surprise.
- **C.** With step 0.05, when it stopped at 0.4, the two neighbors measured were 0.35 and 0.45, and both give more.
- **D.** The average surprise ended at 0.971 and not at 0. With a smaller step and more moves it would get close to 0.
- **E.** In the third run there were 0 moves, so the body of the `while` was not carried out even once.
- **F.** If “far” had come all 5 times, with step 0.05 p would stop at 0.95 and not at 1, because 1 is not tried.
- **G.** If the condition `neighbor > 0 and neighbor < 1` is deleted, the first run stops with a `ValueError`, because it tries 1.1 and “near” would get a negative number.
- **H.** In the first run, if the list of neighbors is written the other way round, first the one below and then the one above, the result is the same.

Write down your verdict for each note before doing any calculations. Then check it with the table, with a pencil or with the program. For each error, cite the value or the line that refutes it, say which is the shortest test that shows it and write a note you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The data and the notes are our own.
