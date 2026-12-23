---
original: 09e30000b82e
---
# What refutes each note

I would correct **K, N, Q and S**. The counts were checked with the complete practice program, with Python 3.14.3.

| Merge | Pair | Its count | How it looks | Pieces |
| --- | --- | --- | --- | --- |
| at the start | | | `m o t o r _ r o t o r` | 11 |
| 1 | `o`+`t` | 2 | `m ot o r _ r ot o r` | 9 |
| 2 | `ot`+`o` | 2 | `m oto r _ r oto r` | 7 |
| 3 | `oto`+`r` | 2 | `m otor _ r otor` | 5 |

**J is correct.** All three pairs appear twice, and in `m o t o r` you reach `o`+`t` first.

**K is false.** `o`+`r` still has 2 after the first merge, but now it ties with `ot`+`o`, which appears earlier. Having 2 in the first count does not save its turn: everything is counted again. I would sign: “The second merge is `ot`+`o`, which ties with `o`+`r` and appears first”.

**L is correct.** `m`, `otor`, the space, `r` and `otor`.

**M is correct.** `m o t o` becomes `m ot o` and then `m oto`. That is 2 tokens. Merges are useful for new texts that share those pairs.

**N is false.** In reverse order, `oto`+`r` and `ot`+`o` find nothing, because there is no `ot` yet. Only then does `o`+`t` act, and `m ot o r` is left: 4 tokens instead of 2. I would sign: “The order matters, because each merge may need the piece that another one built”.

**O is correct.** `O` and `o` are different characters. The merges were learned in lowercase and find nothing in `MOTOR`.

**P is correct.** Merging glues neighbors and does not erase or change anything. Characters never seen before stay separate and also come back. O and P are about texts different from the sample: what changes is how many tokens they take, not whether they come back.

**Q is false.** In `m otor _ r otor` there are four pairs and each one appears once. The program stops with 5 pieces, even if ten merges are requested. I would sign: “It stops at the third one, because after that no pair repeats”.

**R is correct.** There are four pairs of neighbors: first with second, second with third, third with fourth and fourth with fifth. Merging from left to right leaves `oo oo o`.

**S is false.** The numbers may be true and the conclusion does not follow. In the practice, the same two phrases gave 19 and 8 with merges from an English sample, and 8 and 20 with those from a Spanish sample. What is missing is which text the merges were built from. I would sign: “With those merges, the sentence in Spanish took more. With another sample the opposite can happen”.

## What to look at

K and N forget the same thing: each step works on what the previous one left. Q overlooks when it stops. S takes a measurement and attributes it to the most visible cause, without asking what else changed.

The text, the notes and the table are our own.
