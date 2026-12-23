---
original: e2a329441181
---
# What the thresholds decide

I would correct **B, E, F and I**. The network as described gives this, with the rows in the usual order:

| A | B | P | Q | Sum in the output | Output |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | −2 | 0 |
| 1 | 0 | 1 | 0 | −2 | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 |

**A is correct.** In rows 0, 1 and 1, 0, P adds up to 2 and switches on. Q adds up to 1 or 2 and stays off.

**B is false.** The sums of P are 0, 2, 2 and 4. With threshold 2, the 2 no longer passes, and P switches on only with both. In rows 0, 1 and 1, 0 the output receives 0 and 0, and adds up to 0, which is greater than −1. **Smallest test:** row 0, 1. I would sign: “With threshold 2 in P, the output switches on in all four rows”.

**C is correct.** With A alone, Q adds up to 3 and passes. The output receives 1 and 1: it adds up to 0 and switches on. With both, Q was already on. In the other rows A is 0.

**D is correct.** 2 is not greater than 2. B and D depend on the same kind of tie: B forgets to look at it.

**E is false because of its reason.** It is true that a single unit cannot do it. But trying 343 combinations only rules out those. **Smallest test:** the search from 0 to 3 in the practice gave 0 for “if A, then B”, and that table can be done. I would sign: “It cannot, because its four conditions contradict each other with any number”.

**F is false.** All three sums are 0, but the thresholds are not the same. 0 does not pass 1 or 2, and it does pass −1. **Smallest test:** row 0, 0 of the output. I would sign: “If nobody marks, P and Q stay off and the output switches on”.

**G is correct.** The sums of Q become 0, 2, 2 and 4. With threshold 2 only 4 passes, the same as before.

**H is correct.** With weight −2, the output adds up to 0 if nobody marks and to −2 in the other three. Only 0 is greater than −1.

**I is false.** With both, the output adds up to −2 + 1 = −1, equal to the threshold, and does not switch on. **Smallest test:** row 1, 1. I would sign: “With weight 1, the network stops switching on when both mark”.

## What to look at

B and I are found by redoing the sum against the threshold: seeing that a number goes up or down, or looking at its sign, is not enough. F assumes that every threshold is 0 or more. E reaches something true with a reason that is not enough. G also says that nothing changes, and gives a reason, but there the calculations back it.

The network and the notes are our own.
