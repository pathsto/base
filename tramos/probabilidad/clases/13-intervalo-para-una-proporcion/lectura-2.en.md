---
original: 8ab7fdfe94b9
---
# What the 95% claims (9 min)

The shop's interval goes from 8% to 30%. Where does the 95% come in? To see it, we need a case where the answer is known.

## A test with the answer in plain sight

A program invented a **fictional** city with thousands of households where 24% have a bicycle. Then it pretended not to know: it drew 50 households, built the interval with 1,000 resamples and started again with another 50. These are the first ten samples:

| Sample | With a bicycle | 95% interval | Does it contain 24%? |
|---|---|---|---|
| 1 | 18% | 8% to 28% | yes |
| 2 | 12% | 4% to 22% | **no** |
| 3 | 22% | 12% to 32% | yes |
| 4 | 18% | 8% to 28% | yes |
| 5 | 24% | 12% to 36% | yes |
| 6 | 28% | 16% to 40% | yes |
| 7 | 30% | 18% to 42% | yes |
| 8 | 16% | 6% to 28% | yes |
| 9 | 30% | 18% to 44% | yes |
| 10 | 30% | 16% to 42% | yes |

The 24% stays put. **What changes from one sample to another is the interval.** Out of 10,000 samples, 9,557 intervals contained the 24%. That's what the 95% is about: in how many samples out of a hundred the method gets it right.

Whoever drew sample 2 did everything right, and their interval doesn't contain the value. In real life they would have a single row of the table, without the last column.

## How to say it

*Introduction to Modern Statistics* puts it this way: “About 1-in-20 properly constructed 95% confidence intervals will fail to capture the parameter of interest, simply due to natural variability in the observed data.” The parameter is the real value you're looking for.

For the shop, one correct way to write it is:

> With 95% confidence, between 8% and 30% of the month's orders arrived late. The method we used gives an interval that contains the real value in about 95 out of every 100 samples.

Two similar sentences say something else:

- **“There is a 95% probability that the real value is between 8% and 30%.”** The month's percentage of late orders is already a fixed number: it's between 8% and 30% or it isn't. Chance was in the draw, and that's why the 95% describes the method.
- **“95 out of every 100 orders…”.** The interval is about the percentage of all the orders together. It says nothing about each order.

## When it falls short of 95

The method gets it right about 95 out of every 100 times if two things hold.

**The sample was drawn at random from what you want to talk about.** If only angry people answer, the interval is centered in the wrong place. With more answers of the same kind it gets narrower, but it doesn't get corrected.

**There are enough cases of both kinds.** The program repeated the test in another fictional city, where only 7% have a bicycle. With samples of 50, it got it right in 8,704 out of 10,000. Of the 1,296 that failed, 930 had a single household with a bicycle: their interval ended at 6% and didn't reach 7%. Another 267 had none, and their interval went from 0% to 0%.

That's why, when the sample has just one or two cases, it's worth warning that the interval may fail more often than it promises. When there are none, you need a different calculation, which is the topic of the next reading.

## Your turn to complete

The shop had set itself the goal that no more than 25% of its orders would arrive late. The sample gave 18%. Can it announce that it met the goal? Look at the interval and complete the reason: “Not yet, because…”. Write it before moving on to the check.

> **Source:** the quoted sentence is from [Introduction to Modern Statistics, §13.6.2](https://openintro-ims.netlify.app/foundations-mathematical), by Mine Çetinkaya-Rundel and Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); §13.6.3 says which wording is incorrect. That what changes is the interval and not the value is told in our own words, based on [Irizarry, §15.6.2](https://rafalab.dfci.harvard.edu/dsbook/inference.html), CC BY-NC-SA 4.0, link only. The cities and the tables are our own.
