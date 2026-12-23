---
original: 70f1e3f1a9a8
---
# The library report

Fictional case. A library trained a model that counts on 20 notes from its notebook and measured it on another 6. The notes are made up; the numbers come from running the program from the practice. The report has **four wrong statements**.

Training:

```text
the blue book is on the big table
the new magazine is on the big table
the old map is in the drawer
marta looks for the blue book
marta keeps the new magazine in the drawer
tom looks for the old map
tom leaves the blue book on the small table
marta leaves the old map on the big table
the girl asks for the blue book
the girl asks for the old magazine
the man asks for the old map
the man returns the new magazine
the girl returns the blue book
tom keeps the old map in the drawer
marta looks for the old magazine in the drawer
tom looks for the new magazine on the small table
the man reads the old map on the big table
the girl reads the old magazine on the small table
marta lends the blue book
tom lends the new magazine
```

Unseen:

```text
marta lends the old map
the man looks for the new magazine in the drawer
tom keeps the blue book on the big table
the girl leaves the new magazine on the small table
the man reads the blue book in the drawer
marta asks for a story
```

About another topic, a train station:

```text
the train leaves at night
the rain wets the platform
a guard reads the clock
the train arrives with a delay
```

The vocabulary comes from the 20 notes, with no minimum: 28 possible tokens, with `<end>` and `<unknown>`.

| Context | Training, extra 0.01 | Unseen, extra 0.01 | Training, extra 1 | Unseen, extra 1 |
| --- | --- | --- | --- | --- |
| 1 word | 1.32 | 2.20 | 3.01 | 3.30 |
| 2 words | 0.96 | 2.63 | 3.19 | 3.61 |
| 3 words | 0.91 | 3.07 | 3.44 | 3.96 |

- In the unseen text there are 54 predictions and 2 are `<unknown>`.
- On the 4 notes from the station, with an extra of 0.01, the surprise is 5.95 with one word and 5.22 with three. They are 25 predictions and 14 are `<unknown>`.
- With a minimum of 5 appearances there are 14 possible tokens left and 17 of the 54 predictions are `<unknown>`. The unseen surprise, with one word, is 1.67.
- The even split among 28 tokens has a surprise of 4.81.

The report says:

- **J.** The 6 notes work as unseen ones: none of them is among the 20 that the model counted.
- **K.** Of the three contexts, the three-word one is the best at predicting new notes: it has the lowest surprise, 0.91.
- **L.** With an extra of 0.01, a context that never appeared gives 1/28 to each possible token, and its row adds up to 1.
- **M.** With an extra of 1, the training column goes up as the context gets longer, even though the stored counts are the same as with 0.01.
- **N.** With three words, the distance between the two columns is 2.16 with an extra of 0.01 and 0.52 with an extra of 1: adding 1 makes the copying less visible.
- **O.** The surprise at the station is 5.95 and at the library, 2.20. That whole difference is due to what the model memorized.
- **P.** At the station, three words give less surprise than one. That does not prove that the model knows about trains: 5.22 is still worse than an even split.
- **Q.** With the minimum at 5, the unseen surprise goes down from 2.20 to 1.67: the model predicts the same words better.
- **R.** If the 2 unknown ones are skipped, the surprise goes down to 2.00 and it still measures the same 54 predictions.

Write your verdict for each statement before going back to the readings. For each error, quote the figure that refutes it, say what test would show it and write a sentence you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The notes and the report are our own.
