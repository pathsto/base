---
original: b804d06dd9c2
---
# Lots of data from the wrong place (8 min)

**Fictional** case. A shop made 1,000 deliveries last month. In 700, to nearby neighbourhoods, the mean time was 25 minutes. In the other 300, to outlying neighbourhoods, it was 55. The mean of all 1,000 is **34 minutes**: 0.7 × 25 + 0.3 × 55.

The shop doesn't know that 34 and wants to estimate it. It has two ways:

- **Random draw:** choose deliveries at random from the 1,000 and look up how long they took.
- **App survey:** average what customers answer. Deliveries to outlying neighbourhoods are made by another company, and the app doesn't ask those customers.

To see what happens, a program drew 1,000 samples of each type, in two sizes, and put each delivery back before choosing the next:

| Sample | Centre of the 1,000 means | Standard error | Means 3 minutes or less from 34 |
|---|---|---|---|
| Random draw, 25 deliveries | 34 | 3.3 | 651 out of 1,000 |
| Random draw, 400 deliveries | 34 | 0.8 | 1,000 out of 1,000 |
| App, 25 deliveries | 25 | 2.0 | 0 out of 1,000 |
| App, 400 deliveries | 25 | 0.5 | 0 out of 1,000 |

The means and the standard errors are rounded. The counts are from this run: in another they change a little, and 1,000 out of 1,000 doesn't mean that landing further away is impossible.

Look at the last row. The app's means with 400 deliveries are **the ones that change least** in the whole table, and all of them are far from 34. With more answers from the app, the number becomes firmer around 25. The app is missing a whole group, and repeating the same survey doesn't bring it in.

## The standard error doesn't warn you

The standard error measures one thing only: how much the mean changes through the luck of the draw. It doesn't know who you left out. That's why “the mean is 25, with a standard error of 0.5” can be a correct calculation and a bad answer to “how long do our deliveries take?”.

When a sample leaves out a group that differs from the rest and that always shifts the result to the same side, it's said to have a **bias**. More data drawn in the same way shrink the variation and leave the bias as it was.

## Two hundred records can be fewer than two hundred pieces of data

There's another way to overcount. A school wants to know how long its students take to arrive and asks 10 of them, for 20 days in a row. It has 200 records. But someone who lives far away takes a long time every day: that person's 20 trips are similar to each other. For knowing about **the whole school**, the sample is closer to 10 pieces of data than to 200.

Dividing by the root works for independent data. Before using it, ask what was drawn: trips or people?

## To decide

Someone shows you two estimates of the same thing. One has 5,000 answers from whoever wanted to reply. The other, 100 people drawn at random, all of whom answered. Think about what you'd ask about each one before choosing. Then go on to the check.

## To take away

- The means of random samples are less spread out than the data. The data don't get closer together because you take a bigger sample.
- With independent data chosen at random, four times as much data shrinks the spread of the means to half. Twice as much isn't enough.
- The standard error is a typical distance for the mean, not a limit, and it isn't about a single piece of data.
- With a biased sample, more data drawn in the same way make the answer more stable, but don't correct the bias.

> **Source:** the shop, the school and the table are our own; the table came from a program. That the way a sample is chosen can leave out part of the group is in [lesson 14](https://im.kendallhunt.com/MS/students/2/8/14/index.html) of Illustrative Mathematics, grade 7, unit 8, by Open Up Resources and Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
