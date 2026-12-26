---
original: b5545aae578b
---
# To compare your samples

## 1. The cookies (optional)

| | Smallest mean | Largest mean | Distance | Half a gram or less from 11.6 |
|---|---|---|---|---|
| Samples of 5 | 10 | 12.8 | 2.8 | 9 out of 20 |
| Samples of 10 | 10.9 | 12.5 | 1.6 | 15 out of 20 |

Reading by eye, a difference of one or two means is fine.

With twice as many cookies the means got closer together, but the distance didn't drop to half: 1.6 is more than 1.4. Be careful about drawing a rule from that. The distance between the smallest and the largest depends on two single means, and with another 20 samples it could have been something else. That's why in part 3 we use 1,000 samples and the standard deviation.

## 2. The slips of paper

Your means will be different. Those of the program's batch, line by line:

| Sample on the left | Mean | Sample on the right | Mean |
|---|---|---|---|
| 14 11 16 12 9 | 12.4 | 8 16 12 13 8 | 11.4 |
| 13 5 12 14 11 | 11.0 | 5 5 16 10 8 | 8.8 |
| 14 22 10 16 5 | 13.4 | 13 14 8 13 9 | 11.4 |
| 22 9 14 12 9 | 13.2 | 16 12 22 16 9 | 15.0 |
| 12 10 5 22 10 | 11.8 | 5 16 9 16 8 | 10.8 |

With the means rounded to the minute, the drawing looks like this:

```
data in the bag
•        •  •  •  •  •  •  •     •                 •
5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22

means of the batch
                  •
                  •
                  •  •  •
            •     •  •  •     •
5  6  7  8  9  10 11 12 13 14 15 16 17 18 19 20 21 22
```

The bag takes up from 5 to 22, 17 minutes. The means go from 8.8 to 15, about 6. Eight of the ten were between 10 and 14.

**What's reasonable in your batch.** A program calculated what happens when this is repeated many times. In about 93 out of every 100 batches of ten samples, between 5 and 9 means fall from 10 to 14. In about 95 out of every 100, the distance between the smallest mean and the largest is between 3.4 and 9.6 minutes. If yours fell outside, check the calculations; if they're right, your batch counts: some people get those.

Now look at your prediction. If you wrote “from 5 to 22”, you were thinking of the data. For a mean to be 22, the 22 would have to come up all five times: 1 out of every 100,000 samples.

## 3. The thousand samples

The prediction is 4.47 divided by the root of the size. The last column is the program's batch, the same one as in the instructions:

| Samples of… | Prediction | Program's batch |
|---|---|---|
| 5 | 4.47 ÷ 2.24 = 2.00 | 2.02 |
| 10 | 4.47 ÷ 3.16 = 1.41 | 1.43 |
| 20 | 4.47 ÷ 4.47 = 1.00 | 1.00 |

The 4.47 appears twice in the last calculation by coincidence: this bag's standard deviation is √20 and the sample has 20 slips. With another bag it isn't 1.

**It drops to half between the row for 5 and the row for 20**, which has four times as many slips. Between 5 and 10 the spread drops to about seven tenths. If you predicted 0.5 for the samples of 20, you divided by four: it's the average of the squares that drops to a quarter.

If you built the spreadsheet, it won't give exactly that. In about 95 out of every 100 spreadsheets like this one, the standard deviation of the means of 5 falls between 1.91 and 2.10; for 10, between 1.35 and 1.48, and for 20, between 0.95 and 1.05. With 200 rows, the one for 5 falls between 1.8 and 2.2.

**How many means were from 10 to 14.** Also counting those that are exactly 14, the program's batch had 710 of the samples of 5 and 955 of those of 20. The expected numbers are close to 707 and 958. With the table in the instructions, your sums are 692, 838 and 954: there, those that are exactly 14 are in the row below.

More than a quarter of the samples of 5 were more than 2 minutes from 12, and their standard error is 2. That's why it isn't read as a limit.

**What the thousand samples show and what they don't.** They show how much the means change when you draw at random from this bag. They say nothing about how long people wait in a real bakery.

## 4. The cooperative

Today the standard error is close to 15 ÷ √100 = **1.5 minutes**. Half is 0.75.

**With 3,500 pesos, D.** It reaches 400 deliveries drawn at random: 15 ÷ √400 = 0.75. It's four times the current sample and the cost fits.

| | What it's missing |
|---|---|
| A | There's no random draw. Whoever wants to writes in, and it's possible that those who waited a long time do so more. The calculation 15 ÷ √2,000 ≈ 0.34 isn't valid as a measure of how close it gets to the mean delay of the 20,000. |
| B | It doesn't add deliveries: there are still 100. The standard error stays close to 1.5. It's useful for finding reading errors, not for this. |
| C | 15 ÷ √200 ≈ 1.06. It improves, but twice as much data doesn't reach half. |

B and D leave the same 400 records. Only in D are they 400 different deliveries chosen at random.

**With 1,200 pesos, D can't be paid for.** C can be defended: it lowers the standard error to 1.06, and you have to say that it doesn't meet the request. Staying with the 100 can also be defended, if 1.5 is enough for whatever has to be decided. You can also propose raising the missing 1,800 and doing D. Adding A to C fits the 1,200 exactly, but mixing those answers with the randomly drawn ones brings in A's problem: if it's done, they're kept separate. Using A “because there are 2,000” can't: it swaps a number that varies for one that may be shifted without anyone noticing.

The calculation uses the sample's 15 as if it were the standard deviation of the 20,000 deliveries. With 100 pieces of data it's an approximation, so the 0.75 is approximate too. And if all 400 came from the same week, they would no longer represent the year.

**It must include:** today's 1.5, D's 0.75, that B doesn't add deliveries and that in A nobody made a random draw.

> **Source:** the cookie plots are from [lesson 17](https://im.kendallhunt.com/MS/students/2/8/17/index.html) of Illustrative Mathematics, grade 7, unit 8, by Open Up Resources and Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The batches and the intervals come from our own programs.
