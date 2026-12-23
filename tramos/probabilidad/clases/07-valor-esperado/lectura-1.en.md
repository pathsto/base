---
original: a7a81ece505d
---
# An average with unequal weights (9 min)

Something can turn out well many times and badly a few. To sum it up in one number, you have to take into account how much is gained or lost each time and also how often it happens.

## A worked case

**Fictional** case. An empanada stall works on Saturdays in a square. Its notebook covers the last 100 Saturdays:

| What Saturday was like | How many of the 100 | What each one left |
|---|---|---|
| Dry | 60 | gained 500 pesos |
| Drizzle | 30 | gained 100 pesos |
| Storm | 10 | lost 800 pesos |

**First, with counted Saturdays.** We add up what all 100 left. Losses carry a minus sign.

- 60 dry Saturdays: 60 × 500 = 30,000
- 30 with drizzle: 30 × 100 = 3,000
- 10 with a storm: 10 × (−800) = −8,000

In total, 30,000 + 3,000 − 8,000 = 25,000 pesos. Shared among 100 Saturdays, that's **250 pesos per Saturday**.

**Then, with probabilities.** If the coming Saturdays are like the ones in the notebook, we can use those proportions as probabilities. P(dry) is read “the probability that Saturday is dry” and is 60 out of every 100, that is, 0.60. Multiply each result by its probability and add everything up:

0.60 × 500 + 0.30 × 100 + 0.10 × (−800) = 300 + 30 − 80 = **250**

It's the same calculation: dividing by 100 at the end or at the start makes no difference. That number is called the **expected value**.

## Three checks before trusting the calculation

1. **Every result is there.** The probabilities add up to 1: 0.60 + 0.30 + 0.10. If they add up to less, a case is missing. If they add up to more, one has been counted twice.
2. **Every loss carries its sign.** If you write 800 instead of −800, the storm shows up as the best day.
3. **Each result has its own weight.** Averaging 500, 100 and −800 as if they were equally frequent gives about −67. It would make you think the stall loses money.

## What the 250 says and doesn't say

The name is misleading. No Saturday in the notebook left 250 pesos: they left 500, 100 or −800. The expected value **isn't what will happen next Saturday, nor the most frequent result**. It's the average that a large number of Saturdays gets close to.

It also depends on what we assumed. The 100 Saturdays are in the past. If the stall moves, changes its prices or enters a stormier season, the calculation has to be redone with other numbers.

> **Source:** that the expected value is the average many repetitions get close to, and that it may not match any possible result, is told in our own words from [Introduction to Data Science, §14.6](https://rafalab.dfci.harvard.edu/dsbook/random-variables.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only. The stall and its numbers are our own.
