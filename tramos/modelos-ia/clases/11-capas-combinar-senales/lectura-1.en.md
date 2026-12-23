---
original: 72f144fa16af
---
# One unit: add and compare

A **signal** is a value that is 1 if something happens and 0 if it does not. For example, A can be “the word *not* appears in the sentence”. A model has to combine signals, and its smallest piece for doing that is the **unit**.

A unit keeps one **weight** for each input and one **threshold**. It takes three steps:

1. It multiplies each input by its weight.
2. It adds up the results.
3. If the sum is **greater** than the threshold, it switches on and gives 1. If not, it gives 0.

Greater, not “greater than or equal”. A sum that lands exactly on the threshold does not switch it on. That rule holds for the whole class.

## “Both”, worked out

We want a unit that switches on only if A and B are 1. Let’s try weights 1 and 1, and threshold 1.

| A | B | Sum | Greater than 1? | Output |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 + 0 = 0 | no | 0 |
| 0 | 1 | 0 + 1 = 1 | no, it is equal | 0 |
| 1 | 0 | 1 + 0 = 1 | no, it is equal | 0 |
| 1 | 1 | 1 + 1 = 2 | yes | 1 |

This is the table for “A and B”. Now keep the weights and lower the threshold to 0. The sums are the same, but 1 now passes, and the unit switches on in the last three rows. That is “A or B”, which includes the case with both.

## The numbers are not unique

With weights 2 and 2, and threshold 3, the sums are 0, 2, 2 and 4. Only 4 passes, so “A and B” comes out again. The numbers changed and the table did not.

That is why, to know whether a unit does what was asked, you check **all four rows**. It does not matter whether its weights look like someone else’s.

## A negative weight

A negative weight pushes the other way. With weights 1 and −1, and threshold 0, the sums in the same order are 0, −1, 1 and 0. Only 1 passes, in the row with A alone. This is “A and not B”: B holds back what A pushes.

## In Python

`range(len(weights))` gives the positions in the list: 0, 1 and so on up to the last one. The same position picks each input and its weight.

```python
def unit(inputs, weights, threshold):
    total = 0
    for i in range(len(weights)):
        total = total + inputs[i] * weights[i]
    if total > threshold:
        return 1
    return 0

cases = [[0, 0], [0, 1], [1, 0], [1, 1]]
for case in cases:
    print(case, unit(case, [1, 1], 1))
```

This is the output:

```text
[0, 0] 0
[0, 1] 0
[1, 0] 0
[1, 1] 1
```

Use whole numbers for weights and thresholds. With decimals, a sum that lands exactly on the threshold by hand can go over it by a tiny amount in Python: `0.1 + 0.2 > 0.3` gives `True`.

## What other texts call it

Many texts call these units neurons. The name comes from a simplified model from 1943. Here they are a calculation: multiply, add and compare. They do not describe how a brain works.

You will also see the threshold written as a **bias**: a number that is added before comparing with 0. Subtracting 1 and asking whether the result is greater than 0 is the same as asking whether the sum is greater than 1.

> **Source:** the unit, the bias and the origin of the name are explained in our own words from [Speech and Language Processing, introduction to chapter 6, §6.1 and §6.2](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin, draft of August 19, 2026. Link only. The examples and the program are our own.
