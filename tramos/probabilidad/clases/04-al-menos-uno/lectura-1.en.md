---
original: 2e7991aaa013
---
# What got counted twice

**Fictional** case. A flower shop wrote down how its last 200 orders arrived:

- 40 arrived late.
- 30 arrived damaged.
- 12 of those arrived late **and** damaged. They're already counted in the 40 and also in the 30.

The owner wants to know how many orders had **at least one problem**: late, damaged or both.

## A worked case

If you add 40 + 30, you get 70. But the 12 that had both problems went in twice, once on each list. They're 12 orders, not 24. You have to subtract them once:

40 + 30 − 12 = **58 orders**

The drawing shows each order in a single place. A is the orders that arrived late and B, the damaged ones.

![Diagram with two overlapping circles inside a rectangle. Only in A there are 28 orders. In the shared part, 12. Only in B, 18. Outside both circles, 142.](img/dos-conjuntos.svg)

- Only late: 40 − 12 = 28.
- Only damaged: 30 − 12 = 18.
- Both: 12.
- Neither: 200 − 58 = 142.

Adding the three inner parts, 28 + 12 + 18 = 58. It's the same as before, and it's a good way to check it.

## With probabilities

If you pick one of those 200 orders at random, all with the same chance of being picked, the probability of each thing is its share of the total:

| What | How many | Written | Value |
|---|---|---|---|
| Arrived late | 40 out of 200 | P(A) | 0.20 |
| Arrived damaged | 30 out of 200 | P(B) | 0.15 |
| Both | 12 out of 200 | P(A and B) | 0.06 |
| At least one | 58 out of 200 | P(A or B) | 0.29 |

The calculation is the same as with the orders:

**P(A or B) = P(A) + P(B) − P(A and B)**

0.20 + 0.15 − 0.06 = 0.29. In 29 out of every 100 orders there was at least one problem.

It's called the **addition rule**. Two things to notice:

- **The “or” includes both.** P(A or B) counts the orders with one problem and also those that had both. That's why it's read “at least one.” If the question were about orders that had **exactly one** problem, it would be 28 + 18 = 46 orders.
- **Sometimes there's nothing to subtract.** An order can't arrive before 10 and also after 12. If two things can't happen at once, P(A and B) = 0 and adding is enough. They're called **mutually exclusive**.

## What this calculation assumes

The numbers come from a record. The calculation assumes that every order was written down and that both lists use the same 200. It assumes nothing about whether one problem has to do with the other: the 12 were counted.

That it works for the orders **to come** is another assumption: that things will stay more or less the same.

> **Source:** the addition rule and the idea of subtracting what was counted twice are in Rafael A. Irizarry, [Introduction to Data Science, §13.5.3](https://rafalab.dfci.harvard.edu/dsbook/probability.html#addition-rule), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it's only linked and told in our own words. The flower shop, its numbers and the diagram are our own.
