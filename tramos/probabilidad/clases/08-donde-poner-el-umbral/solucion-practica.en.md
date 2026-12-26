---
original: cd478a807801
---
# To compare your calculations

All the calculations are exact, except where it says “about.”

## 1. Which error you'd rather avoid (optional)

1. **A:** avoid the false positive, which would mean operating on someone who doesn't need it. It pushes the threshold up. **B:** avoid the false negative, which would mean not isolating someone who is infectious. It pushes the threshold down.
2. When you raise the threshold, toward line B in the graph, specificity grows and sensitivity falls, or they stay the same: there are fewer false positives and more false negatives, or the same number. That's the direction for A; for B, it's the opposite. In other words: a very specific test for the first case and a very sensitive one for the second.
3. **The base rate** and **the cost of each error** are missing. With a specificity of 80% there's an alert for 20 out of every 100 people who don't have what you're looking for. If almost nobody has it, those 20 are most of the alerts. If each false alert also leads to something serious, it isn't enough. If you wrote down sensitivity, that's valid too: without it you don't know how many cases are missed. You still need the base rate and the costs to do the calculation.

If in A you also thought about the harm of not operating on someone who needs it, you're right that it exists. The example assumes it weighs less; with other costs, the choice changes.

## 2. Counting with three thresholds

In order, with the scams in bold: 6, 12, 18, 25, 30, **30**, 36, **41**, 44, 47, **50**, **58**, 61, **63**, 66, **70**, **76**, **83**, **91**, **97**.

| Threshold | False positives | False negatives |
|---|---|---|
| 30 | 6 (30, 36, 44, 47, 61, 66) | 0 |
| 50 | 2 (61, 66) | 2 (30, 41) |
| 70 | 0 | 5 (30, 41, 50, 58, 63) |

Four messages have a score equal to a threshold: the two with 30, the one with 50 and the one with 70. All of them get an alert when that's the threshold. If you counted with “greater than,” you got 5 and 1 with 30, 2 and 3 with 50, and 0 and 6 with 70.

## 3. Adding the costs

| Threshold | False negative at 40 minutes | False negative at 5 minutes |
|---|---|---|
| 30 | 6 × 5 + 0 × 40 = **30** | 6 × 5 + 0 × 5 = 30 |
| 50 | 2 × 5 + 2 × 40 = 90 | 2 × 5 + 2 × 5 = **20** |
| 70 | 0 × 5 + 5 × 40 = 200 | 0 × 5 + 5 × 5 = 25 |

1. Threshold 30 is best.
2. Threshold 50 is best. Missing a scam hurts less than before, so the threshold goes up.
3. **10 minutes.** Threshold 30 always costs 30. Threshold 50 costs 10 plus two false negatives: 10 + 2 × 10 = 30. Below 10, 50 beats 30, and above 10, 30 wins. When two thresholds tie, the cost doesn't decide: choose for another reason and say what it is.

In points 1 and 2, the winner among the three also wins among all the thresholds. Any threshold from 48 to 50 gives the same alerts as 50.

## 4. Changing the base rate

1. Out of 1000 messages, 100 are scams and 900 are legitimate. Each scam in the test stands for 100 ÷ 10 = 10, and each legitimate message for 900 ÷ 10 = 90.
2. Per 1000 messages:

| Threshold | False positives | False negatives | Cost in minutes |
|---|---|---|---|
| 30 | 6 × 90 = 540 | 0 | 540 × 5 = 2700 |
| 50 | 2 × 90 = 180 | 2 × 10 = 20 | 180 × 5 + 20 × 40 = **1700** |
| 70 | 0 | 5 × 10 = 50 | 50 × 40 = 2000 |

   Threshold 50 is best. In the test it was 30: with more legitimate messages, false alerts weigh more.
3. With 2 out of every 100 there are 20 scams and 980 legitimate messages. Each one stands for 2 and for 98. The results are 30: 588 × 5 = 2940. 50: 196 × 5 + 4 × 40 = 1140. 70: 10 × 40 = **400**. Threshold 70 is best, also among all of them. It misses half the scams and still costs less.
4. It assumes that the scams that arrive have scores spread out like the 10 in the test, and the legitimate messages, like the other 10. If scammers learn to write messages that get low scores, it no longer holds.

With these costs and these 20 messages, 30 wins if scams are more than 20 out of every 100. 50 wins between about 7.7 and 20 out of every 100. 70 wins below that. You didn't have to find this.

Choosing with 20 messages has a limit: the one that won here may not win with the next ones. You have to compare it with other thresholds on new messages that are already classified.

### Going through all the thresholds (optional)

1. Threshold 6 alerts for all 20 messages: 10 false positives and no false negatives. It costs 10 × 90 × 5 = 4500. Leaving a legitimate message behind lowers the cost by 90 × 5 = 450. Leaving a scam behind raises it by 10 × 40 = 400.

| Threshold | Cost | Threshold | Cost |
|---|---|---|---|
| 6 | 4500 | 50 | **1700** |
| 12 | 4050 | 58 | 2100 |
| 18 | 3600 | 61 | 2500 |
| 25 | 3150 | 63 | 2050 |
| 30 | 2700 | 66 | 2450 |
| 36 | 2650 | 70 | 2000 |
| 41 | 2200 | 76 | 2400 |
| 44 | 2600 | 83 | 2800 |
| 47 | 2150 | 91 | 3200 |
| | | 97 | 3600 |
| | | 98 | 4000 |

   From 30 to 36 you leave behind one scam and one legitimate message: 2700 + 400 − 450 = 2650.
2. At 98 all 100 scams get through: 100 × 40 = 4000. Threshold 50 wins among all of them.

## 5. The hotel

Out of every 1000 bathrooms, 40 have a leak and 960 don't. Each bathroom with a leak in the test stands for 40 ÷ 10 = 4, and each one without a leak for 960 ÷ 40 = 24.

| Threshold | False positives | False negatives | Cost in minutes |
|---|---|---|---|
| 3 | 16 × 24 = 384 | 0 | 384 × 10 = **3840** |
| 5 | 6 × 24 = 144 | 2 × 4 = 8 | 144 × 10 + 8 × 600 = 6240 |
| 7 | 1 × 24 = 24 | 6 × 4 = 24 | 24 × 10 + 24 × 600 = 14,640 |

Of the three, 3 is best. It's true that leaks are rare and that this pushes the threshold up. But here a false negative costs 60 times as much as a false positive, and that weighs more.

**An example answer:**

> Of the three, 3 is best. Per 1000 bathrooms, 7 avoids almost all the unnecessary visits, but it leaves 24 leaks without an alert: 14,640 minutes against 3840 with 3. Threshold 5 costs 6240. I'd switch to 5 if a leak without an alert cost less than 300 minutes, not 600. With 3 there would be 384 unnecessary visits per 1000 bathrooms: we need to see whether the team can make them or whether it stops paying attention to the alert. The test had only 10 bathrooms with a leak, and I don't know what happens with other thresholds.

**It must include:** that with the given costs 3 wins, all three costs or at least those of 3 and 7, a change that would move the choice and a limit.

**Other changes that work:** going to look takes more than 20 minutes, or leaks are fewer than about 2 out of every 100 bathrooms. Both make 5 beat 3. It's also fine to choose another threshold if you explain a cost missing from the table, such as nobody being able to make 384 visits, and show how the calculation changes.

> **Source:** situations A and B are adapted from [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad), by contributors to the Spanish Wikipedia, version of August 12, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and translation. What the cutoff does is in [Sensitivity and specificity](https://en.wikipedia.org/wiki/Sensitivity_and_specificity), version of November 9, 2026, under the same license. The rest is our own.
