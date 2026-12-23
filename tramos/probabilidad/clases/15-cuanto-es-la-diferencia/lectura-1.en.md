---
original: 38baaaf855bc
---
# A bag for each group (9 min)

**Fictional** case. An online shop wants someone to be home when the order arrives. It drew lots to split 200 orders into two groups of 100. In one it sent a notice with the delivery time; in the other, it didn't.

| | Delivered on the first visit | Total |
|---|---|---|
| With notice | 78 | 100 |
| Without notice | 64 | 100 |

The difference is 78% − 64% = **14 percentage points**: 14 more orders out of every 100. We don't say “14% more”, because that would compare with the 64: it would mean going from 64 to 73.

We subtract percentages and not counts so that the calculation also works with groups of different sizes.

## Two different questions

“Could it have been chance?” is answered by pooling the answers and dealing them out again, as if the notice changed nothing. That calculation doesn't say **how big** the difference is across all the orders. The 14 points belong to this sample, and another 200 orders could give another number.

For that question we use the **bootstrap**: resampling the data we already have. As there are two groups, we need **two bags**.

1. In the “with notice” bag put 100 slips of paper, with 78 marked. In the “without notice” bag, another 100, with 64 marked.
2. From the first, draw a slip, note it, **put it back** and mix, until you have 100 notes. Do the same with the second.
3. Turn each count into a percentage and subtract, always in the same order: with notice minus without notice.
4. Repeat many times.

Why not a single bag? Because what sets the groups apart would be lost, and the differences would center on 0. With two bags, they center on 14.

A program written for this class did it 1,000 times. The first ten differences were:

16, 10, 11, −3, 16, 15, 11, 10, 15, 5

The −3 means that in that resample the group **without** notice won by 3 points.

## From a thousand differences to an interval

| Difference in points | 0 or less | 1 | 2 | 3 to 27 | 28 or more |
|---|---|---|---|---|---|
| Resamples | 11 | 7 | 10 | 947 | 25 |

To keep the middle 95%, we remove the 25 lowest differences and the 25 highest.

- **Bottom:** 11 + 7 = 18, and with the 10 that give 2 we reach 28. The first one left gives **2**. It's the 2.5th percentile.
- **Top:** exactly 25 give 28 or more. The last one left gives **27**. It's the 97.5th percentile.

The 95% confidence interval for the difference goes **from 2 to 27 points**. It's written like this:

> With 95% confidence, the notice achieves between 2 and 27 more first-visit deliveries out of every 100 orders.

**0** is the value that would correspond to the notice changing nothing. Here it was left outside, though it's close. If it had been inside, the data would be compatible with there being no difference, and also with all the other values in the interval.

## What it assumes

- **The 95% describes the method.** The real difference is a fixed number: it's between 2 and 27 or it isn't. With samples drawn at random and enough cases, about 95 out of every 100 intervals built this way contain it.
- **Each order counts only once and doesn't affect the others.** If the same household placed ten orders, those aren't ten separate data points.
- **The groups came from drawing lots.** That's why we say “the notice achieves”. If each customer had chosen whether to get it, the interval would measure the difference between two kinds of customer, and the cause could be something else.

> **Source:** the method of resampling each group separately and the percentiles are adapted from [Introduction to Modern Statistics, §17.2](https://openintro-ims.netlify.app/inference-two-props), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, our own case and numbers, and 95% instead of the 90% in its first example.
