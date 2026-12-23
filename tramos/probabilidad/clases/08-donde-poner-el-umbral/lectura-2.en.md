---
original: fe93ecea0380
---
# Putting a cost on each error (9 min)

With the bikes from the previous section, threshold 4 sends three to the workshop for nothing, and threshold 9 leaves three with a fault on the street. Which is better? The error table alone doesn't say. You also need to know how much each error hurts.

## What you can decide without costs

Just one thing: what to discard. With threshold 5 there are 3 false positives and 1 false negative. With threshold 4 there are the same 3 false positives and no false negatives. Threshold 5 loses, whatever each error costs, as long as neither is free.

That doesn't happen among 4, 6 and 9: each one wins on one error and loses on the other. Someone who picks the one with the fewest errors in total is using costs too: they're assuming both errors cost the same.

## The calculation

The **cost of an error** is what it costs beyond having got it right. It can be measured in money, in hours or in another unit, always the same one for both errors. It's an average: some faults will take more work and others less.

**Fictional** costs: an unnecessary trip to the workshop takes 1 hour of work. A fault on the street takes 3 hours, because someone has to go and get the bike.

**Total cost = false positives × 1 + false negatives × 3**

| Threshold | False positives | False negatives | Cost in hours |
|---|---|---|---|
| 4 | 3 | 0 | 3 × 1 + 0 × 3 = **3** |
| 6 | 1 | 1 | 1 × 1 + 1 × 3 = **4** |
| 9 | 0 | 3 | 0 × 1 + 3 × 3 = **9** |

With these costs, 4 is the best choice.

## What about the thresholds you didn't try?

Three thresholds are only three candidates. There could be a better one. You don't need to try infinitely many: between one score and the next, the alerts don't change. It's enough to try each score that appears, plus one higher than all of them, which amounts to never alerting. For the bikes that's ten thresholds, from 1 to 10, and none costs less than 3 hours. Threshold 4 also wins among all of them.

## Complete the calculation

Now there are people going around the streets with tools. Dealing with a fault on the street now costs 1 hour, the same as an unnecessary trip to the workshop. The errors are the same. The cost is missing:

| Threshold | False positives | False negatives | Cost in hours |
|---|---|---|---|
| 4 | 3 | 0 | |
| 6 | 1 | 1 | |
| 9 | 0 | 3 | |

Do the three calculations on paper and write down which threshold you choose. It comes back in the check.

> **Source:** the case, the costs and the calculation are our own.
