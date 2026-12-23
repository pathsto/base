---
original: 414aad1f57bf
---
# Compare with your first attempt

Percentages are rounded to one decimal.

## 1. The book's trial

1. The total went from 52 down to 51, because one card is gone. The part went from 4 down to 3, because that card was a King. That leaves 3/51 ≈ 5.9%. Without the fact it was 4/52 ≈ 7.7%.
2. The calculation is 1/10 × 1/5. To do it you'd need to know that, of the men with a beard, 1 in 5 has a mustache too: that the beard changes nothing.
3. Of 1,000 men, 100 have a beard and 200 have a mustache. 95% of the 100 with a beard is 95.

| | With a mustache | Without a mustache | Total |
|---|---|---|---|
| **With a beard** | 95 | 5 | 100 |
| **Without a beard** | 105 | 795 | 900 |
| **Total** | 200 | 800 | 1000 |

The direct calculation predicts 20 out of 1,000. With the conditional it's 95 out of 1,000, that is, 0.095.

4. P(beard | mustache) = 95/200 = 47.5%. The other is 95/100 = 95%. The same 95 on top, a different total below.
5. It depends on the 95%, which the book offers as an example ("Say…"). The form of the calculation is correct. The 0.095 holds only if that 95% holds. In a real trial you'd have to show where it comes from, just like the 1/10 and the 1/5.

## 2. Rain and absences

| | 3 or more absent | Fewer than 3 | Total |
|---|---|---|---|
| **Rained** | 6 | 4 | 10 |
| **Dry** | 9 | 21 | 30 |
| **Total** | 15 | 25 | 40 |

If you got 8 in total and 4 with rain, you counted "more than 3" and left out the days with exactly 3.

| Calculation | Fraction | Result | In a sentence |
|---|---|---|---|
| P(A) | 15/40 | 37.5% | Of the 40 days, 3 or more were absent on 15. |
| P(B) | 10/40 | 25% | Of the 40 days, it rained on 10. |
| P(A given B) | 6/10 | 60% | Of the 10 rainy days, 3 or more were absent on 6. |
| P(B given A) | 6/15 | 40% | Of the 15 days with 3 or more absences, it rained on 6. |
| P(A and B) | 6/40 | 15% | Of the 40 days, both things happened on 6. |

**Why they differ.** The 6 days are the same. P(A | B) divides by the 10 rainy days, and P(B | A) by the 15 days with 3 or more absences. There were fewer rainy days (10) than days with 3 or more absences (15), so dividing by the rain gives a larger number.

**The two routes.** 10/40 × 6/10 = 0.25 × 0.60 = 0.15. 15/40 × 6/15 = 0.375 × 0.40 = 0.15. Both reach 6 out of 40.

**The direct calculation.** 0.375 × 0.25 = 0.09375, which is 3.75 days out of 40. There are 6. Independence failed: P(A) is 37.5% and with rain it goes up to 60%.

**The bet.** No. Of the 15 days with 3 or more absences, it rained on 6 and was dry on 9. On rainy days it was more common for 3 or more to be absent, but there were three times as many dry days.

The table describes those 40 days. It doesn't say why people were absent, and with so few rainy days it isn't wise to promise 60% for next year.

## 3. Slips of paper

1. The first is R in 4 × 9 = 36 ways. Both are R in 4 × 3 = 12. P(second R | first R) = 12/36 = 3/9 ≈ 33.3%. You can also see it by looking at the bag: 9 slips are left and 3 are R.
2. P(second R | first A) = 4/9 ≈ 44.4%. The first one changes what you expect from the second: they aren't independent.
3. Out of 20 pairs you expect about 8 to start with R, because 4 out of every 10 slips are R.
4. You answer with only the pile that starts with R.

Your run will be different from this one, and that's fine too. This is the one in the instructions, drawn by a program:

| | Second R | Second A | Total |
|---|---|---|---|
| **First R** | 2 | 7 | 9 |
| **First A** | 2 | 9 | 11 |
| **Total** | 4 | 16 | 20 |

It gives 2/9 ≈ 22.2% for P(second R | first R), and 2/11 ≈ 18.2% for P(second R | first A). By the exact calculation the second one should be the larger, and in this run it came out the other way around. Nothing is wrong: there are very few cases.

5. It isn't enough. Most often, between 5 and 12 pairs start with R: that happens in about 93 out of 100 runs. With such a small total, a single pair moves the percentage a lot, and even 0% shows up in about 6 out of 100 runs. What you need to check is that you divided by your pile and not by 20. The exact probability comes from counting the possible ways, and it assumes that you mixed well.
6. If you put the first one back, the bag has 4 R out of 10 again. The probability for the second is 4/10 whatever came out first: they're independent. There you can multiply 4/10 × 4/10 = 16%. Without putting it back, it's 4/10 × 3/9 ≈ 13.3%.

## 4. The store and the exchanges

| | Exchange | No exchange | Total |
|---|---|---|---|
| **Gift** | 27 | 73 | 100 |
| **Not a gift** | 33 | 367 | 400 |
| **Total** | 60 | 440 | 500 |

| | Exchange | No exchange | Total |
|---|---|---|---|
| **Express** | 18 | 132 | 150 |
| **Other shipping** | 42 | 308 | 350 |
| **Total** | 60 | 440 | 500 |

- **(i)** About 27 out of every 100. The total is the gift orders: 27/100. Using the overall 12% would leave them underprepared.
- **(ii)** In 27 of the 60 exchanges, 45%: almost half the time. The total is the exchanges, because the person is already at the counter. You're also assuming that gift exchanges come to the counter as often as the others and that they all need the receipt. If you noted that, good: the data don't say.
- **(iii)** No. Multiplying 20% × 12% assumes that being a gift doesn't change the chance of an exchange, and the table shows that it does: 27% against 12% overall. There were 27 out of 500, 5.4%, not 12. You also get it with 100/500 × 27/100.
- **(iv)** No. In these data, 18 of the 150 express orders ended in an exchange: 12%, the same as in the total (60/500). Knowing it was express adds nothing about exchanges.

In all four you're assuming that next season will be like the last one: similar products, customers and exchange rules. If any of that changed, the numbers are a starting point and it's worth saying so.

**A question without an answer.** For example: "What share of the express orders were gifts?" The number of orders that meet both conditions is missing. The totals, 100 and 150, don't give it, and multiplying them would take independence for granted. Any question works if it asks for a combination you weren't given or something nobody recorded, as long as you say which number is missing.

> **Source of the solution.** Our own solution. The calculations were redone with a program. Part 1 uses the numbers from the example by Rafael A. Irizarry, [Introduction to Data Science, §13.5.2](https://rafalab.dfci.harvard.edu/dsbook/probability.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), which is only linked.
