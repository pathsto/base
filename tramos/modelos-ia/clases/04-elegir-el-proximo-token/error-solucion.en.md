---
original: 5324f160fe85
---
# Which calculation refutes each note

I would correct **J, L, O and R**. All the calculations were redone with the program from the practice.

| Row | T 1/2 | T 1 | T 2 |
| --- | --- | --- | --- |
| `a`: ship, train, boat | 0.105 · 0.658 · 0.237 | 0.2 · 0.5 · 0.3 | 0.263 · 0.415 · 0.322 |
| `train`: awaits, `<end>` | 0.9 · 0.1 | 0.75 · 0.25 | 0.634 · 0.366 |
| `awaits`: a, `<end>` | 0.845 · 0.155 | 0.7 · 0.3 | 0.604 · 0.396 |

**J is false.** The second time you reach `a`, the most likely one is still `train`, with 0.5. The sentence goes round in circles and the limit cuts it. I would sign: “*a train awaits a train awaits a train* comes out and it does not reach `<end>`”.

**K is correct.** The sum for `ship` is 0.2, which is not greater than 0.2. The one for `train` is 0.7, and it is.

**L is false.** Those are the roots of 0.7 and 0.3, and they add up to 1.385. Dividing again is missing. I would sign: “It ends up at 0.604 and 0.396”.

**M is correct.** The squares are 0.49 and 0.09, and they add up to 0.58. 0.49 / 0.58 is 0.845 and 0.09 / 0.58 is 0.155.

**N is correct.** `ship` goes up from 0.2 to 0.263, but `boat` ends up at 0.322 and `train` at 0.415. The root brings the numbers closer without changing their order.

**O is false.** The sum for `train` is 0.7, which is not greater than 0.7. `boat` comes out. I would sign: “With 0.7 `boat` comes out, because the number at the boundary belongs to the option that follows”. It is the same rule as in K, where it leads to `train`.

**P is correct.** `<end>` is not in the `a` row: its proportion is 0. The root of 0 is 0, and 0 divided by the new sum is still 0.

**Q is correct.** The order of each row does not change and ties are still ties, so the most likely one is always the same. Both give the corrected sentence from J.

**R is false.** With temperature 1, 0.69 falls in `train`, because its sum is 0.7. Then 0.20 gives `awaits` and 0.90 gives `<end>`: “a train awaits”. With temperature 2, the sum for `train` is 0.678, so 0.69 falls in `boat` and then `<end>` comes out: “a boat”. I would sign: “The numbers are the same, but the boundaries moved and the sentence changed”.

## What to look at

In Q and in R the temperature changes and the question is whether the sentence changes. In Q the rule looks only at who comes first, and that does not move. In R the draw looks at where the number falls, and the boundaries do move. Before answering, check which rule is doing the choosing.

The table and the notes are our own.
