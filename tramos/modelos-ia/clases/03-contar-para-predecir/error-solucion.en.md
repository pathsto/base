---
original: c137b9e2a0fa
---
# What the table of soup and bread says

Fictional case. I would correct **K, N, O and R**. The outputs are from Python 3.14.3.

| Current | Counts | Total | Proportions |
| --- | --- | --- | --- |
| `we` | `want` 2 | 2 | 1 |
| `want` | `soup` 2, `bread` 1 | 3 | 2/3 ≈ 0.67 and 1/3 ≈ 0.33 |
| `soup` | `and` 1, `<end>` 1 | 2 | 1/2 = 0.5 each |
| `and` | `we` 1, `they` 1 | 2 | 1/2 = 0.5 each |
| `bread` | `and` 1 | 1 | 1 |
| `they` | `want` 1 | 1 | 1 |
| `<end>` | none | 0 | there are none |

**J is correct.** 2 + 3 + 2 + 2 + 1 + 1 = 11. With `<end>`, each word has exactly one token after it.

**K is false.** `want` came out 3 times and in one of them `bread` followed: the proportion is 1/3, about 0.33. The 11 is the total of the whole table. With 11, the row for `want` would add up to 3/11. I would sign: “After `want`, the proportion of `bread` is 1 out of 3”.

**L is correct.** The table has six different words plus `<end>`: seven rows. With `We` one more is added, and that row has one count. L and Q talk about the same change and both hold.

**M is correct.** Without `<end>`, the last `soup` has nothing after it. `and` 1 is left, and the proportion of `and` goes from 0.5 to 1. The row adds up to 1 in both cases, and so the fact that the text once stopped there is lost without any check giving a warning.

**N is false.** `<end>` takes part in a single pair, `soup` → `<end>`. The row for `want` does not have it, so `bread` stays at 1/3. M and N talk about the same change, and only the row of the token that was last changes. I would sign: “If `<end>` were not added, the row for `want` would be the same”.

**O is false.** The row for `<end>` has no counts, so `total` is 0. The function gets to `return 0 / total` and stops with `ZeroDivisionError: division by zero`. It returns `0.0` if the pair did not appear and the row **does** have counts, for example with `"want"` and `"they"`. I would sign: “It stops with a `ZeroDivisionError`, because there is no pair that starts with `<end>`”.

**P is correct.** `proportions` divides inside the loop, and with an empty row the loop does not go round even once. O and P use the same row and differ in whether the division gets to be done.

**Q is correct.** `We` and `we` are two different strings. Each one is left with one count, `want`, and 1/1 = 1.

**R is false.** The sum can uncover a fault in the division, but it does not say whether the pairs are counted correctly. In this table they are, and that does not come from the sum: if someone stores by mistake what comes before instead of what comes next, each row divided by its total also adds up to 1. That case is enough to refute the “so”. I would sign: “The rows add up to 1, so they pass that check. I checked the pairs and the proportions by working out the row for `want` by hand”.

## What to look at

K uses a true number, 11, for the wrong group. N assumes that a change at the end touches every row. O puts together “it did not appear” and “there was no opportunity”. R takes a check that has to be done and asks it for more than it gives.

The text, the tables and the notes are our own.
