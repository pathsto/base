---
original: 07a14c1d1560
---
# What a single one cannot do

A requested table can be written as four conditions, one per row. If all four can hold together, there is a unit that produces that table. If they contradict each other, there is none.

## From the table to the conditions

Let’s call the weight of A **a**, the weight of B **b** and the threshold **L**. The sum in each row is always the same calculation:

| A | B | Sum |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | b |
| 1 | 0 | a |
| 1 | 1 | a + b |

Where the table asks for 1, the sum has to be greater than L. Where it asks for 0, it has to be less than or equal to L, because being equal does not switch the unit on.

**With “A and B”, worked out:**

1. Row 0, 0: it asks for 0, so 0 ≤ L.
2. Row 0, 1: it asks for 0, so b ≤ L.
3. Row 1, 0: it asks for 0, so a ≤ L.
4. Row 1, 1: it asks for 1, so a + b > L.

Can they hold together? Yes: each weight alone does not pass, and the two added together do. With a = 2, b = 2 and L = 3 we get 0 ≤ 3, 2 ≤ 3, 2 ≤ 3 and 4 > 3. One example that meets all four is enough to know it can be done.

## “One or the other, but not both”

Now the table asks for 0, 1, 1 and 0. Other texts call it **XOR**. The conditions are:

1. 0 ≤ L
2. b > L
3. a > L
4. a + b ≤ L

You could try numbers for a long while. Each failed attempt only rules out those numbers. To rule them all out, you have to show that the conditions clash. Copy this onto your sheet and fill it in:

- By 3, a is greater than L. By 1, L is 0 or more. So a is a ____ number.
- If I add a number like that to b, the result is ____ than b.
- By 2, b was already ____ than L. So a + b is ____ than L.
- But 4 asks for a + b to be ____.

Keep your answers for the quiz.

## What this reason covers

At no step did we choose a value. That is why it holds for weights that are whole, decimal, huge or negative: no unit of this kind, with those two inputs, produces that table.

It does not say that the table is impossible to calculate. Nor does it say anything about a unit that receives **other** inputs. That is the way out.

> **Source:** the impossibility with the four conditions adapts [Dive into Deep Learning, §4.1.1](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, a threshold instead of a bias, another order for reaching the contradiction, and our own “A and B” case.
