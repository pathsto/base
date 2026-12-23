---
original: ba451a9260c1
---
# The calculation decides

Fictional cases. I would correct **C, D, I and J**.

## Measurement 1

**A is correct.** “Chair” had 1/4: 1 → 1/2 → 1/4, two halvings. How the rest is shared does not enter that calculation.

**B is correct.** “Door” had 1/8, half of 1/4. One more halving is 1 bit more: 3 against 2.

**C is false.** The example is true and the rule is not. From 1/4 to 1/2 it goes down from 2 to 1, which happens to be half. From 1/8 to 1/4 it goes down from 3 to 2, and 2 is not half of 3. I would sign: “Doubling the probability **takes away 1 bit**”. B uses the same rule in the other direction and that is why it is right.

## Measurement 2

| Token | R | T |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 1 | 2 |
| 3 | 3 | 1 |
| 4 | 1 | 1 |
| **Sum** | **6** | **6** |
| **Average** | **1.5** | **1.5** |

**D is false.** They tie at 1.5. R gained 1 bit on each of the first two tokens and lost 2 on the third. It counts tokens won and forgets how much was gained or lost on each one. I would sign: “On this text, the two predicted equally well”.

**E is correct.** R: 1/2 × 1/2 × 1/8 × 1/2 = 1/64. T: 1/4 × 1/4 × 1/2 × 1/2 = 1/64. Six halvings each, the same as the sums. This note already contradicts D.

**F is correct.** A token with probability 1 adds 0 bits and counts as measured: 6/5 = 1.2. It goes down equally in both, because it was added to both.

## Measurement 3

**G is correct.** The total goes from 4 to 4 + 4 = 8, and the count for “wind”, from 0 to 1: 1/8, which is 3 bits.

**H is correct.** “Sun” goes from 3/4 to 4/8 = 1/2. The surprise goes up from 0.42 to 1. That is the price of giving something to the pairs never seen.

**I is false.** 0 bits is the surprise of a probability of **1**. Cutting 1 in half you never get to 0, so there is no number to write down. I would sign: “Without touching the counts, the surprise of ‘wind’ cannot be calculated”.

**J is false.** The row would be 3, 1, 1, 0, with a total of 5, and its proportions add up to 1. But the count to change was chosen **after seeing what followed**. With that permission, a model can improve its number on any test where it has failed. Besides, `<end>` is still at 0. I would sign: “1 is added to all the counts in the row, decided before measuring and in both models”. The smallest test: with J’s rule, “wind” has 1/5; with G’s, 1/8. The difference comes from having looked at the answer.

## What to look at

C falls with a second example. D, by doing the sum. I, by asking which model has 0 bits. In J the calculation is fine: what fails is when the decision was made.

The cases and the notes are our own.
