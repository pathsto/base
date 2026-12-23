---
original: 5263e7d65ca9
---
# What each unit does and what it cannot do

The outputs are from Python 3.14.3.

## 1. Units by hand

The rows go in this order: 0, 0; 0, 1; 1, 0; 1, 1.

| Unit | Sums | Outputs | It switches on |
| --- | --- | --- | --- |
| U | 0, 3, 2, 5 | 0, 0, 0, 1 | with both |
| V | 0, 3, 2, 5 | 0, 1, 0, 1 | when B is 1 |
| W | 0, −1, −1, −2 | 1, 1, 1, 0 | always, except with both |

- **Ties decide.** In U, B alone adds up to 3, equal to the threshold: it does not switch on. The same happens in V with A alone, and in W with both.
- **In V, A does not change any row.** Alone it adds up to 2 and does not pass. With B, the sum was already 3 and passes anyway. Having a weight other than 0 is not enough to influence the output.
- **“A or B”:** for example, weights 2 and 5, and threshold 1. Any three numbers work if the threshold is 0 or more and each weight is greater than the threshold.
- **“B and not A”:** for example, weights −1 and 1, and threshold 0. It gives 0, 1, 0, 0. Any other one that gives those outputs is valid.

It does not prove: that your weights are the best ones. Only that they produce that table.

## 2. Can a single one do it?

| Row | “if A, then B” | “both or neither” |
| --- | --- | --- |
| 0, 0 | 0 > L | 0 > L |
| 0, 1 | b > L | b ≤ L |
| 1, 0 | a ≤ L | a ≤ L |
| 1, 1 | a + b > L | a + b > L |

**“If A, then B” can be done.** For example, a = −1, b = 1 and L = −1. The sums are 0, 1, −1 and 0, and only −1 is not greater than −1. The threshold has to be negative for the unit to switch on with everything at 0.

**“Both or neither” cannot be done.** By the first condition, L is negative. By the third, a is less than or equal to L, so a is negative too. Adding a negative number to b gives less than b, and b was already less than or equal to L by the second. So a + b is less than L. The fourth asks for it to be greater. They clash with any number.

It is also valid to start with b instead of a, or to add conditions: the first and the fourth give a + b > 2L, and the other two, a + b ≤ 2L.

It does not prove: that there is no other way to calculate that table. Only that one unit with those two inputs cannot.

## 3. Search with a program

**The two parts:** `unit(case, weights, threshold)` and `table([a, b], threshold) == requested`.

With `-3, 3`:

```text
A and B 10
A or B 14
if A, then B 14
one or the other 0
both or neither 0
```

With `0, 3`:

```text
A and B 10
A or B 14
if A, then B 0
one or the other 0
both or neither 0
```

1. There are 7 values for each number: 7 × 7 × 7 = 343 combinations. With `0, 3` there are 4 × 4 × 4 = 64.
2. There are ten different units that do “A and B” in that range alone. If your weights do not match someone else’s, that does not say that either is wrong.
3. “If A, then B” goes from 14 to 0. It does not mean it is impossible: in part 2 you found a unit. It needs a negative threshold, and that search did not try any.
4. The program says that none of the combinations it tried works. It said the same about “if A, then B” in the second run, and there was a solution. The conditions say more: they clash with any number, including those nobody tried.

It does not prove: anything about numbers outside the range or with decimals.

## 4. Two layers and one change

The original network gives:

```text
[0, 0] [0, 0, 0]
[0, 1] [1, 0, 1]
[1, 0] [1, 0, 1]
[1, 1] [1, 1, 0]
```

| Change | Rows that change in the middle | Rows that change in the output |
| --- | --- | --- |
| 1. Q in the output, −2 | none | none |
| 2. P in the output, 2 | none | 1, 1: switches on |
| 3. B in P, −1 | 0, 1 and 1, 1: P switches off | 0, 1: switches off |
| 4. B in Q, 2 | 0, 1: Q switches on | 0, 1: switches off |

1. Only the row where Q is 1 matters. There the sum goes from 0 to −1, and neither is greater than 0.
2. In row 1, 1 the sum is 2 − 1 = 1. The result is “A or B”. In rows 0, 1 and 1, 0 the sum goes from 1 to 2 and the output stays on.
3. The sums of P are 0, −1, 1 and 0. In row 1, 1 the output receives 0 and 1, and adds up to −1. Before, it added up to 0. **The middle changed in two rows and the output in one**: in 1, 1 it was already off and stayed off.
4. The sums of Q are 0, 2, 1 and 3. Q now switches on with B. In row 0, 1 the output adds up to 1 − 1 = 0.

**Another solution.** For example, P does “A and not B” (1, −1, threshold 0), Q does “B and not A” (−1, 1, threshold 0) and the output does “P or Q” (1, 1, threshold 0):

```text
[0, 0] [0, 0, 0]
[0, 1] [0, 1, 1]
[1, 0] [1, 0, 1]
[1, 1] [0, 0, 0]
```

Another one: P does “at least one”, Q does “not both” (−1, −1, threshold −2) and the output does “P and Q” (1, 1, threshold 1). Any two-layer network is valid if it meets the request for the middle and gives 0, 1, 1, 0 in the output.

It does not prove: that exactly two units are needed in the middle, or that your network is the best one.

## 5. The report on words that flip

I would not sign the recommendation.

| Previous word | A | B | Sum | Output |
| --- | --- | --- | --- | --- |
| another one | 0 | 0 | 0 | 0 |
| “never” | 0 | 1 | 3 | 1 |
| “not” | 1 | 0 | 1 | 1 |

**The triple does not show in the decision.** 1 and 3 both pass the threshold 0, and the output is 1 in both cases. With weights 1 and 1 the result would be the same. A weight alone does not say how much it influences: you have to look at it together with the threshold and the rows.

**The second reason confuses two situations.** The impossible table asks for the output to be 0 in row 1, 1. Here that row does not happen: there is only one previous word and it cannot be “not” and “never” at the same time. Three conditions are left, 0 ≤ L, b > L and a > L, and today’s unit meets them.

**What can be signed:** “With these signals, the current unit decides the three possible cases correctly. A second layer is not needed for this.”

**What remains unknown:** whether “not” and “never” are the only words that flip, and whether looking only at the previous one is enough in real sentences. The table does not say.

**What would make me review it:** if A and B came to mean “it appears somewhere in the sentence”. Then row 1, 1 does exist. First you would have to decide what is asked for in it. If it asks for 0, two layers are needed; if it asks for 1, one unit is enough.

It is also valid to recommend two layers if you make clear that it is for that change, and not because today’s table requires it.

The cases and the programs are our own.
