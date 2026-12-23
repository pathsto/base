---
original: 00d3aa168d9f
---
# How much more data for half the doubt (9 min)

In the bag with waits of 4, 10 and 16 minutes, the average of the squares went from 24 in the data to 12 in the means of two. With twice as many slips, half was left.

With samples of four there are 81 possible ones. A program listed them all and that average came to 6, a quarter of 24. But the standard deviation is the **root** of that number: √6 ≈ 2.45, and 2.45 is **half** of 4.9.

## The rule

> standard deviation of the means = standard deviation of the data ÷ √(sample size)

That standard deviation of the means is called the **standard error**. The name is misleading: it isn't about a mistake, but about how far a sample's mean tends to be from the mean of all the data.

**Fictional** case. At a toll booth, the time each car takes has a standard deviation of 40 seconds. We choose cars at random and calculate the mean:

| Cars in the sample | Calculation | Standard error |
|---|---|---|
| 4 | 40 ÷ 2 | 20 seconds |
| 16 | 40 ÷ 4 | 10 seconds |
| 64 | 40 ÷ 8 | 5 seconds |

Each row has four times as many cars as the one before and half the standard error. Going from 4 to 16 takes 12 more cars and removes 10 seconds. Going from 16 to 64 takes 48 more and removes only 5. **Each improvement costs more than the last.**

## How to read that number

The standard error is a **typical** distance, not a ceiling. With 16 cars, it's common for the mean to be 10 seconds or less from the real one, and there's nothing strange about it being 15 away. In the practice you'll count how many means land close by.

It doesn't say anything about a single car either. With 64 cars, the mean tends to be about 5 seconds from the real one, but the cars still have a standard deviation of 40.

And it isn't the distance between two samples. Each mean strays from the real one on its own, so the typical difference between two means is somewhat larger.

## What the calculation assumes

- **The data are chosen at random**, from the group we want to know about.
- **Each piece of data is independent**: knowing how long one car took says nothing about another. Five cars from the same convoy don't count as five.
- **We know the standard deviation of the data.** In the bag we calculated it. In a real case it's almost never known, and the sample's own is used. With little data, that replacement can be far off.

The size of the whole group doesn't appear in the rule. Whether 10,000 cars or a million go through the toll, with the same standard deviation, 64 cars at random give almost the same precision. That holds as long as the sample is a small part of the total: if you take more than half the group without repeating, the mean varies less than the rule says.

## Your turn to complete

With 64 cars the standard error is 5 seconds. Someone wants it to be 2.5. Complete the reason: “It takes ___ cars, because…”. Write it before moving on to the check.

> **Source:** that the standard error of the average of independent draws is the standard deviation divided by the root of how many there are is in [Introduction to Data Science, §14.8](https://rafalab.dfci.harvard.edu/dsbook/random-variables.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only; it's told in our own words. The toll booth and its numbers are our own.
