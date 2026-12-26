---
original: 0dab6e89608f
---
# Three shortcuts that fail (11 min)

## “The two intervals overlap, so there's no difference”

Let's go back to the **fictional** shop. With the same resamples you can build an interval for each group. Next to it, another notice that gave 72 out of 100 against the same 64:

| | With notice | Without notice | Do they overlap? | Difference |
|---|---|---|---|---|
| First notice | 70% to 86% | 54% to 73% | yes, from 70 to 73 | **2 to 27** points |
| Second notice | 63% to 80% | 55% to 73% | yes, from 63 to 73 | **−5 to 20** points |

Both rows have an overlap. In the first, the interval for the difference leaves 0 outside; in the second, it doesn't. The overlap **doesn't decide**.

Why? For the two groups to be the same, the first would have to have come out quite a bit higher than its real value and the second, quite a bit lower, **both at once**. Those two oddities happening together is less common than either one alone. The interval for the difference takes that into account; eyeballing the other two doesn't.

So, if the question is about the difference, build the interval **for the difference**.

## “0 is inside, so they're the same”

A program made up two fictional groups where the answer is known: in one, something happens 30% of the time and in the other, 20%. The real difference is **10 points**. It drew 100 cases from each, built the interval and repeated it with new samples. The first four:

| Sample | Interval | Does it contain 10? | Does it contain 0? |
|---|---|---|---|
| 1 | 2 to 23 | yes | no |
| 2 | −6 to 18 | yes | **yes** |
| 3 | −2 to 21 | yes | **yes** |
| 4 | 4 to 28 | yes | no |

In 10,000 samples, 9,549 intervals contained 10: the method delivers. But 6,444 also contained 0. With 100 per group, almost two out of every three experiments fail to tell apart from zero a 10-point difference **that exists**.

The share that does manage it is called **statistical power**. Here it's about 36 out of every 100. It grows with more data, and it's higher when the real difference is larger. That's why it's worth thinking beforehand how many cases are needed to see the difference that matters.

## “The spreadsheet gave an interval, so it's good for 95%”

With few cases, the bags are a poor copy of what happens outside and the method gets it right less often:

| Test with a known difference | Right out of 10,000 |
|---|---|
| 10% against 2%, with 20 cases per group | 8,598 |
| Averages of two lists of times, with 5 data points per group | 8,743 |
| The same lists, with 15 per group | 9,315 |

The two lists are the ones for the routes in part 4 of the practice, which is optional.

In the first row 1,402 failed. In 1,385 of them, one of the two groups had come out with no cases at all. Its bag always gives 0%, as if that percentage were known exactly.

When a group has five data points, or almost all its cases are the same, show the data and warn that the interval may fail more often than it says.

## To decide

**Fictional** case. A cinema drew lots to send two emails to 180 people, 90 and 90. Before sending them, it wrote that it would change the email if the new one achieved 10 more purchases out of every 100. With the new one 70% bought, with an interval from 61% to 80%. With the old one, 53%, from 43% to 63%. The interval for the difference goes from 2 to 30 points. Someone says: “They overlap. There's no difference and we're keeping the old one”. Think about what you'd answer and what you'd do. You'll write it in the check.

## To take away

- To estimate a difference, resample each group separately, always subtract in the same order and keep the middle 95%.
- Before looking at the data, write which difference would matter to you and why. Then look at where the interval falls relative to 0 **and** to that number.
- If it contains both, more data are needed. If it leaves 0 outside but doesn't reach what matters, the difference is too small. In between there's more than one reasonable decision.
- The intervals of each group overlapping doesn't settle the difference. And with few cases, the method may get it right less often than it promises.

> **Source:** that two overlapping intervals don't show that there's no difference is adapted from [Statistics Done Wrong, “When differences in significance aren't significant differences”](https://www.statisticsdonewrong.com/significant-differences.html), and the idea of power, from [“Statistical power and underpowered statistics”](https://www.statisticsdonewrong.com/power.html), by Alex Reinhart, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That five data points are almost never enough is stated in [Introduction to Modern Statistics, §20.2](https://openintro-ims.netlify.app/inference-two-means), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, our own cases and simulations.
