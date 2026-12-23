---
original: 5fa78b0be372
---
# Two hundred sets don't copy the calculation (11 min)

A program drew 200 sets for Vera, the **fictional** case, with 70 out of 100 on each shot. This is the first time it was run:

| Hits | Expected in 200 | Came out | Standard deviation of the count |
|---|---|---|---|
| 0 | 1.6 | 4 | 1.3 |
| 1 | 15.1 | 21 | 3.7 |
| 2 | 52.9 | 54 | 6.2 |
| 3 | 82.3 | 72 | 7.0 |
| 4 | 48.0 | 49 | 6.0 |

No row matches exactly. The row for 3 is ten short. Is there a mistake?

## How far off is normal

Each set ends with 3 hits or it doesn't. So counting how many of the 200 ended that way is counting hits all over again: 200 attempts, each with probability 0.4116.

A tree of 200 attempts doesn't fit on any page. For these cases there's a shortcut:

**standard deviation of the count = √(attempts × probability × (1 − probability))**

Try it where you already know the answer: √(4 × 0.7 × 0.3) = √0.84, the same as the long table gave. It only works for counting how many times something happens or doesn't, in a fixed number of attempts. It asks for the same two assumptions: equal probability and independent attempts. For other data, such as the people in the workshop, you need the four steps.

For the row for 3: √(200 × 0.4116 × 0.5884) = 7.0. It was 10 short, which is **one and a half standard deviations**. A program calculated how often each thing happens in sheets like this one:

- Being **up to one or two standard deviations** away is common.
- A row chosen beforehand goes past two standard deviations in 2 to 5 out of every 100 sheets. But you're looking at five rows: some row goes past two in about 17 out of every 100.
- Some row goes past three in about 2 out of every 100. It isn't impossible. It's enough to review the calculation, the sheet and the assumptions.

So the table above shows no mistake. It doesn't prove that everything is right either: a small mistake could hide in that variation.

## A real case where an assumption fails

In the NBA, many fouls give two free throws in a row, from the same spot and with no defense. A study went through 27,765 of those pairs, from the 2005/06 season, **with all the players together**:

| | Went in |
|---|---|
| First shot | 71.91% |
| Second shot | 76.95% |

Could it be chance? If both shots had the same probability, 74.43%, about 20,665 hits would be expected on each, with a standard deviation of about 73. The first had about 700 fewer and the second, about 700 more: **more than nine standard deviations**. In the other four seasons they looked at, the second also went in more often.

The calculation is approximate: 74.43% is the percentage for everyone together, and some players make many more than others. With that mix the real standard deviation is somewhat smaller than 73, so the conclusion doesn't change. The study also looked at each player separately: on average, they go from 68.21% on the first to 74.83% on the second.

The two shots don't have the same probability. The table doesn't say why. The authors suggest that the first shot helps to adjust the hand and that the pause helps players rest and concentrate, but those numbers alone don't show it.

Notice the amount: with 200 pairs, a difference of five points could be mistaken for chance. With almost 28,000, it couldn't.

## Decide without help

Vera, fictional, took another 200 sets on the court. They ended with 0, 1, 2, 3 and 4 hits: 3, 10, 60, 78 and 49. Her coach says: “With one hit, 15 were expected and there were 10, a third fewer. Something changed in her shot”. Write what you'd answer, with a calculation. Keep it for the check.

## To take with you

- The probability of a number of hits is the weight of one path times the number of paths that lead to it.
- The standard deviation says how far a result usually is from the average. It isn't a limit, and how many cases fall inside depends on the shape of the data.
- A simulation doesn't have to copy the calculation. Measure the difference in standard deviations of the count: up to one or two is common. Between two and three is unusual for a single row, but less so if you look at several. More than three calls for a review.
- The calculation assumes equal probability and independent attempts. A result that is compatible with it doesn't prove those assumptions.

> **Source:** the pairs and the percentages are from Gur Yaari and Shmuel Eisenmann (2011), [The Hot (Invisible?) Hand](https://doi.org/10.1371/journal.pone.0024532), *PLoS ONE* 6(10), table 2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the two-shot pairs of one season were taken, and the calculation of the standard deviations is our own. The shortcut for the count is in [Introduction to Data Science, §14.6](https://rafalab.dfci.harvard.edu/dsbook/random-variables.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0, link only. The sheets of 200 sets are our own.
