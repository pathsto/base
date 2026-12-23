---
original: 774ed02cd55e
---
# How far off is usual (10 min)

We continue with Vera, the **fictional** case: sets of four shots, 70 out of every 100 made. Out of 10,000 sets, 81 end with 0 hits, 756 with 1, 2,646 with 2, 4,116 with 3 and 2,401 with 4.

## First, the average

We add up all the hits and share them out among the sets:

0 × 81 + 1 × 756 + 2 × 2,646 + 3 × 4,116 + 4 × 2,401 = 28,000

28,000 ÷ 10,000 = **2.8 hits per set**. No set ends with 2.8. It's the average of many, also called the **mean** or expected value.

## Then, how far off they are

A set with 3 hits was 0.2 away from the average. One with 0, 2.8 away. How much is usual? The **standard deviation** sums it up in four steps:

1. Measure how far each result is from the average.
2. Square that distance, that is, multiply it by itself.
3. Average the squares. Each one counts as many times as the sets it has.
4. Take the square root.

| Hits | Distance to 2.8 | Squared | Sets | Square × sets |
|---|---|---|---|---|
| 0 | 2.8 | 7.84 | 81 | 635.04 |
| 1 | 1.8 | 3.24 | 756 | 2,449.44 |
| 2 | 0.8 | 0.64 | 2,646 | 1,693.44 |
| 3 | 0.2 | 0.04 | 4,116 | 164.64 |
| 4 | 1.2 | 1.44 | 2,401 | 3,457.44 |

The last column adds up to 8,400. Shared among 10,000 it gives 0.84: that's step 3, and it's called the **variance**. The square root of 0.84 is **0.92**, rounded.

Why the root? When we squared, the unit became “hits squared”, which means nothing on the court. The root goes back to hits.

## How to read it

“Vera makes 2.8 out of every four on average, and a set is usually around 0.9 hits away from that.”

It's a typical size, not a limit: there are sets with 0 and with 1, which are quite a bit further off. Because it uses squares, the sets that are far away weigh more than in an ordinary average of distances.

## What it doesn't say

You may have read that 68% of cases are within one standard deviation of the average. That holds, approximately, for bell-shaped data. With few possible results, it can be anything else. Three fictional players, sets of four:

| Makes | Average | Standard deviation | Results within one standard deviation | Out of every 100 sets |
|---|---|---|---|---|
| 50 out of 100 | 2 | 1 | 1, 2 and 3 | 88 |
| 70 out of 100 | 2.8 | 0.92 | 2 and 3 | 68 |
| 90 out of 100 | 3.6 | 0.6 | 3 and 4 | 95 |

With Vera it comes out at 68 by coincidence. If you need to know how many cases are close, count them in the table.

## Complete the missing one

A **fictional** workshop gave ten classes. Six had 10 people and four had 15. The average is 12.

- Distances: 2 and 3. Squared: 4 and 9.
- Average of the squares: (6 × 4 + 4 × 9) ÷ 10 = 6.

The last step is missing. Write the standard deviation, with its unit, and a sentence explaining it to whoever buys the materials. Keep it to compare in the check.

> **Source:** the steps of the standard deviation and the fact that the root returns to the unit of the data are adapted from [Standard deviation](https://en.wikipedia.org/w/index.php?title=Standard_deviation&oldid=1387785399), by Wikipedia contributors, version of November 25, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The same article limits the 68% rule to bell-shaped data. Changes: summary, our own tables and cases.
