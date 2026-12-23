---
original: 69a48a1de8f2
---
# What you knew before and what you know after

A fictional case with made-up numbers. 10,000 people go into a stadium. Based on previous matches, the club estimates that 200 are carrying a flare, 2 out of every 100. At the entrance there is a gate that detects metal.

- It beeps for 90 out of every 100 people carrying a flare, because the flare has a metal part.
- It also beeps for 10 out of every 100 who aren’t carrying one, almost always because of their belt buckle.

## A worked case

Split the 10,000 people into two rows and calculate each cell.

| | Beeps | Doesn’t beep | Total |
|---|---|---|---|
| With a flare | 180 | 20 | 200 |
| Without a flare | 980 | 8,820 | 9,800 |
| Total | 1,160 | 8,840 | 10,000 |

1. **Before the alert**, all you know about any one person is the **base rate**, how many are carrying a flare in the whole group: 200 out of 10,000, or 2%. This is the **prior probability**, what you knew before the data.
2. The gate beeps. You no longer care about the 10,000 people, only about the 1,160 who made it beep.
3. **After the alert**, 180 of those 1,160 have a flare: 180 ÷ 1,160 = 15.5%. This is the **posterior probability**, what you know once you have the data.

The alert changed what you knew a lot, from 2% to 15.5%. Even so, most of the people who make the gate beep aren’t carrying a flare: 980 out of 1,160.

Silence is data too. Among the 8,840 people who didn’t make it beep, 20 have a flare, or 0.2%.

In this class we round percentages to one decimal place, and only at the end. If your last decimal is different, that’s fine.

## The same table in one line

**Bayes’ theorem** sums up what you just did. A is “carrying a flare” and B is “the gate beeped.”

**P(A | B) = P(B | A) × P(A) ÷ P(B)**

| Part | What it is in the table | Value |
|---|---|---|
| P(A) | Prior: 200 out of 10,000 | 2% |
| P(B \| A) | How many of those carrying a flare make the gate beep: 180 out of 200 | 90% |
| P(B) | How many people make it beep in total: 1,160 out of 10,000 | 11.6% |
| P(A \| B) | Posterior: 180 out of 1,160 | 15.5% |

In numbers: 0.90 × 0.02 ÷ 0.116 = 0.155. You don’t need to memorize it. In this class the table is enough, and it also shows where each number comes from.

**What this calculation assumes:** that the 2% holds for today’s match, and that the 90% and the 10% hold for the people going into this stadium.

> **Source.** Formula and the names “prior” and “posterior” adapted from [Bayes’ theorem](https://en.wikipedia.org/w/index.php?title=Bayes%27_theorem&oldid=1381079899), by Wikipedia contributors, version of October 19, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own fictional case and table.
