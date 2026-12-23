---
original: da67e89d8074
---
# Quartiles, promises and totals (9 min)

We continue with the takeaway's 15 **fictional** deliveries, now with the motorcycle breakdown:

22, 24, 25, 25, 27, 28, 28, **30**, 31, 31, 33, 35, 36, 37, 188

The mean is 40 and the median, 30. We still have to say how much they vary.

## Splitting into four

The median splits the list into two halves. The **quartiles** split each half again. The first, Q1, leaves more or less a quarter of the data below it. The third, Q3, leaves more or less a quarter above it.

The “more or less” matters: 15 data points can't be divided exactly into four. That's why **there's more than one rule**, and they don't all give the same result. In this class we use this one:

1. Put the data in order and mark the median.
2. Make two halves and put the median **in both**. With 15 data points, each half has eight.
3. Q1 is the median of the lower half and Q3, the median of the upper half.

- Lower half: 22, 24, 25, **25, 27**, 28, 28, 30. Q1 = (25 + 27) ÷ 2 = **26**.
- Upper half: 30, 31, 31, **33, 35**, 36, 37, 188. Q3 = (33 + 35) ÷ 2 = **34**.

The **interquartile range** (IQR) is the subtraction: 34 − 26 = **8 minutes**. It says how much space, more or less, the middle half of the data takes up. The 188 doesn't make it bigger. If we subtracted the smallest from the largest, we'd get 166, almost all of it because of a single delivery.

We chose this rule because, with an **odd** number of data points, it gives the same as `QUARTILE.INC`, the function used by the spreadsheet in the practice. With an **even** number, the median isn't one of the data points: split the list into two equal halves, without adding anything. There the sheet may give something different. Another function, `QUARTILE.EXC`, would give 25 and 35 here. Neither is wrong. What you have to do is say which one you used and not mix two rules in a comparison.

## Mean or median? It depends on the decision

**Decision 1: what to promise at the door.** Here what matters is how many deliveries meet the time. We count in the list:

| If the sign says | They meet it |
|---|---|
| 30 minutes (the median) | 8 out of 15 |
| 34 minutes (Q3) | 11 out of 15 |
| 40 minutes | 14 out of 15 |

The median describes a delivery in the middle, but as a promise it fails in almost half the cases. Q3 is met in about three out of every four. Which time to put depends on how many broken promises are acceptable, and no calculation tells you that.

**Decision 2: how much to pay.** Each minute of delivery costs 1 peso. The 15 deliveries cost 600, which is 15 × 40: number of deliveries times the **mean**. With the median it would be 15 × 30 = 450, and 150 pesos would be missing. The trip with the breakdown also gets paid.

Neither of the two is “the right one” in general. The mean is useful for getting back to the total. The median says where the middle is and isn't dragged along by one unusual case. If they're far apart, that in itself is news: it's worth showing both and saying why.

Both calculations are about these 15 deliveries. Using them for the next ones assumes they'll be similar, including how often something like the breakdown happens.

## Your turn to complete

The takeaway wants to estimate how many pesos the next 60 deliveries will cost, and now each minute costs 2 pesos. Complete: “60 × ___ × 2 = ___. I use the ___ because…”. Write it down before moving on to the check.

> **Source:** the definitions of median and interquartile range are told in our own words from [Introduction to Data Science, §§12.2 and 12.3](https://rafalab.dfci.harvard.edu/dsbook/robust-summaries.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only. That there are two functions with different calculations is in the [LibreOffice help](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060184.html), Mozilla Public License 2.0. The comparison between the rule and the functions and the numbers in the case are our own.
