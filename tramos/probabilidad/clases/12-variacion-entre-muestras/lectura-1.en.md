---
original: bde48b3f8a7c
---
# The data on one side, the means on the other (9 min)

You take a sample, calculate the mean (the average) and get a number. If you take another sample from the same place, the number changes. In this class we measure how much it changes.

## A worked case

**Fictional** case. At a stop, the bus takes 4, 10 or 16 minutes, and the three waits are equally likely. We write them on three slips of paper and put them in a bag. The mean of the bag is 10.

**How spread out the data are.** One measure is the **standard deviation**: roughly, it says how far from the mean the values tend to be. It's calculated in three steps:

1. The distance from each value to the mean: −6, 0 and 6.
2. The average of those distances squared: (36 + 0 + 36) ÷ 3 = 24.
3. The square root, to get back to minutes: √24 ≈ **4.9**.

**Now we draw samples of two.** We draw a slip, write it down, **put it back**, mix and draw another. There are 9 possible samples, all equally likely. This table has the mean of each one:

| | second: 4 | second: 10 | second: 16 |
|---|---|---|---|
| **first: 4** | 4 | 7 | 10 |
| **first: 10** | 7 | 10 | 13 |
| **first: 16** | 10 | 13 | 16 |

Drawn side by side, with one dot per case:

```
data in the bag            means of samples of 2

                                    •
                                •   •   •
•       •       •           •   •   •   •   •
4      10      16           4   7  10  13  16
```

## What changed and what didn't

**The centre is the same.** The average of the 9 means is 10, just like the bag's. If the sample is drawn at random, it doesn't push to either side.

**The spread is smaller.** For the mean to be 16, both slips have to be 16: that happens in 1 of the 9 samples. There are three ways for it to be 10, and in two of them a short wait makes up for a long one. The standard deviation of the 9 means is √12 ≈ **3.5**, less than the 4.9 of the data.

The three slips are still 4, 10 and 16. A bigger sample doesn't make the waits more alike. What gets closer together is the **means**.

## Three things with similar names

| What you look at | In the example | What it answers |
|---|---|---|
| The data | 4, 10 and 16 minutes | How long can **one** bus take? |
| One sample | 4 and 16 | What did I get this time? |
| The means of many samples | from 4 to 16; 7 of the 9, 3 minutes or less from 10 | How much can **my estimate** change if I repeat it? |

Someone at the stop needs the first row. Someone estimating the mean wait, who wants to know how much to trust their number, needs the third.

The calculation assumes that the bag doesn't change and that each slip is drawn at random, without the first one affecting the second. That's why it goes back in before the next draw.

> **Source:** the case, the table and the drawing are our own. The idea of comparing the data with the means of many samples is in [lesson 17](https://im.kendallhunt.com/MS/students/2/8/17/index.html) of Illustrative Mathematics, grade 7, unit 8, by Open Up Resources and Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
