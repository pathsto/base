---
original: 30356c1590db
---
# Resampling your own data (10 min)

**Fictional** case. An online shop delivered thousands of orders last month. To find out how many arrived late, it drew 50 at random and asked about each one. 9 had arrived late: **18%**. That share of the total, 9 out of 50, is called a **proportion**.

The 18% belongs to those 50 orders. The shop cares about the percentage of **all** the month's orders, and it doesn't know that one. If it had drawn another 50, it might have found 6 or 12. It needs an idea of how much the number can move.

Ideally it would draw 50 orders many times and see how much the result changes. That's expensive, and with that money it would be better to draw more orders in one go. The **bootstrap** does something else: it resamples the data you already have.

## A bag with the 50 data points

1. Put 50 slips of paper in a bag, one per order. Mark the 9 that arrived late.
2. Draw one, note whether it's marked, **put it back** and mix.
3. Repeat until you have 50 notes. That's a **resample**: it's the same size as the sample.
4. Count how many marked slips came up.
5. Make many resamples.

Why does each slip have to go back? If you draw all 50 without putting any back, you end up with an empty bag and always count 9 marked slips. When you put them back, some come up two or three times and others don't come up at all, so the count changes.

A program written for this class made 1,000 resamples. The first ten had this many late orders:

9, 7, 5, 10, 10, 8, 6, 15, 11, 10

## From a thousand resamples to an interval

Here are all 1,000, sorted by number of late orders:

| Late orders in the resample | How many resamples |
|---|---|
| 3 or fewer | 12 |
| 4 | 23 |
| 5 to 14 | 933 |
| 15 | 18 |
| 16 or more | 14 |

We want to keep the middle 95%. That leaves 5%, split equally: 2.5% at each end. Out of 1,000 resamples, that's **the lowest 25 and the highest 25**.

- **Bottom:** 12 resamples give 3 or fewer, and with the 23 that give 4 we reach 35. The 25 we remove end among those that give 4. The first one left gives **4**.
- **Top:** 14 give 16 or more, and with the 18 that give 15 we reach 32. The last one left gives **15**.

4 out of 50 is 8% and 15 out of 50 is 30%. The **95% confidence interval** goes **from 8% to 30%**.

Those two cutoffs are called the **2.5th percentile** and the **97.5th percentile**. The 2.5th percentile is the value with about 2.5% of the sorted data below it. The spreadsheet finds them with a function.

## What it assumes

The method treats the sample as if it were a small copy of all the orders. That's reasonable when the sample was drawn at random and isn't very small. If all 50 came from the same neighborhood, the resamples would repeat that neighborhood a thousand times and the interval wouldn't warn you.

Making 10,000 resamples doesn't add information about the orders either: there are still 50 data points. It only makes the two cutoffs more stable. With four times as many orders drawn, though, the interval would be about half as wide, like the spread of the means in class 12.

> **Source:** the bag method and the percentiles are adapted from [Introduction to Modern Statistics, §§12.1 and 12.3](https://openintro-ims.netlify.app/foundations-bootstrapping), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, with our own case and numbers. That the method fails more often with small samples is also stated by [Poldrack, §8.5](https://statsthinking21.github.io/statsthinking21-core-site/resampling-and-simulation.html), CC BY-NC 4.0, link only.
