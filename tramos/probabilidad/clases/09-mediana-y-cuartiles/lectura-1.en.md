---
original: e05241853714
---
# Draw first, summarize later (8 min)

A summary replaces many numbers with just one. It's useful, but it hides things. That's why it's worth looking at the data first.

## Fifteen deliveries

**Fictional** case. A takeaway wrote down how many minutes 15 deliveries took. Already in order, from smallest to largest:

22, 24, 25, 25, 27, 28, 28, 30, 31, 31, 33, 35, 36, 37, 38

To draw them by hand, a line with numbers and one mark per data point is enough. If a value repeats, the mark goes on top of the other one.

```text
          x     x     x
    x   x x   x x   x x   x   x x x x
+---------+---------+---------+---------+
20        25        30        35        40
minutes
```

The drawing shows which values they fall between, whether they bunch up somewhere and whether any is far from the rest. Here they go from 22 to 38, with no large gaps.

## Two ways to look for the center

**The mean**, or average, shares the total out in equal parts. The 15 add up to 450, and 450 ÷ 15 = **30 minutes**.

**The median** is the middle value of the **ordered** list. With 15 data points it's the eighth: there are seven before it and seven after it. Here it's also **30**. If the number of data points is even, there isn't a single one in the middle, and you average the two central ones.

## Changing a single value

The last delivery didn't take 38 minutes: the motorcycle broke down and it took **188**. The other 14 data points stay the same.

| | With 38 | With 188 |
|---|---|---|
| Total | 450 | 600 |
| Mean | 30 | **40** |
| Median | 30 | **30** |

The mean went up by 10 minutes, because the 150 extra minutes are shared among the 15 deliveries. It's now 40, and 14 of the 15 deliveries took less than that.

The median didn't move, because the 30 is still in eighth place. The data point that changed was already in the upper half and stayed there.

What if the shortest delivery had changed, from 22 to 188? That data point goes from one end to the other, and the 31 takes eighth place. The median moves up one place in the list. With an odd number of data points, changing a single one, however huge, moves it **at most to the value next to it**. If that value is close, the jump is small; if it's far away, it can be large.

## Why the two numbers aren't enough

At another place, six deliveries took 10, 10, 10, 50, 50 and 50 minutes. The mean is 30 and the median is also 30: the average of the two central ones, 10 and 50. They're the same numbers as at the takeaway, but no delivery took anything like 30. There are two groups, perhaps a nearby area and a distant one. The summaries don't say so, and the drawing shows it right away.

The drawing doesn't say **why** a value is far from the rest either. It may be a mistake when writing it down or something that really happened, like the motorcycle breaking down. You find that out; you don't delete the data point because it's a nuisance.

> **Source:** that a single huge value can take the mean as far as you like, while the median hardly changes, is told in our own words from [Introduction to Data Science, §12.2](https://rafalab.dfci.harvard.edu/dsbook/robust-summaries.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only. The businesses and their numbers are our own.
