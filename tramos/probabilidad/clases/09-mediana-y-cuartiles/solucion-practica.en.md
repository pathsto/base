---
original: c27de5e49f3c
---
# To compare your calculations

## 1. The value that can't be right

1. Average 6.1 feet and median 5.74. The median better describes a male in the group. The average is shifted by a single value of 180 feet, which is impossible.
2. 180 − 6 = 174 feet are removed, shared among 500: 174 ÷ 500 = 0.348. The average drops by **about 0.35 feet**, from 6.1 to about 5.75, almost the same as the median.
3. No. The text says that, with 1,000 data points of a certain shape, about 7 are expected outside the limit without there being any error. The rule says which ones to look at, not which ones to delete.

## 2. By hand

```text
        x   x x x x   x x x x   x   x x   x       x   x
+---------+---------+---------+---------+---------+---------+
0         5         10        15        20        25        30
minutes
```

Any description you can see in the drawing is valid. For example: nobody waited less than 4 minutes, no values are repeated, they're closer together between 6 and 14 and spread out to the right.

In order: 4, 6, 7, **8, 9**, 11, 12, **13**, 14, 16, **18, 19**, 21, 25, 27.

| | With 27 | With 177 |
|---|---|---|
| Mean | 210 ÷ 15 = **14** | 360 ÷ 15 = **24** |
| Median | **13** | **13** |
| Q1 | (8 + 9) ÷ 2 = **8.5** | **8.5** |
| Q3 | (18 + 19) ÷ 2 = **18.5** | **18.5** |
| Interquartile range | **10** | **10** |

Only the mean goes up: the 150 extra minutes are shared among 15, which is 10 each. The other four stay the same because the 27 was already the largest and still is. In the drawing, the mark for 177 would be at almost six times the length of your line.

If you got Q1 = 8 and Q3 = 19, you left the median out of the halves. It's another valid rule, but not the one the sheet uses with `QUARTILE.INC`.

## 3. Choose the summary

**The sign.**

| Number | Waited that long or less |
|---|---|
| 13, the median | 8 out of 15 |
| 19, the whole number after Q3 | 12 out of 15 |
| 24, the mean | 13 out of 15 |

With 18, the whole number below, it's 11 out of 15.

All three make the phrase “most people” true, and all three can be defended **with that count beside them**. With 13, almost half wait longer and may feel misled. With 19 or 24 it's met much more often. The 24 is met by 13 out of 15 in these data, but not because it's the mean: if the system had been down two more hours, the mean would be 32 and everyone else's wait wouldn't have changed. What isn't valid is choosing a number without counting how many people meet it.

**The parking.** Use the **mean**: 300 × 24 × 2 = **14,400 pesos**. With the median it's 300 × 13 × 2 = 7,800, and 6,600 would be left uncovered, because the median takes no notice of how long the people at the top waited.

**What it assumes.** That the next 300 waits are like these 15, including the system going down: once every 15 people. That's the first thing worth finding out. If it doesn't go down at all and that wait had been 27, the mean would be 14 and 300 × 14 × 2 = 8,400 would be needed. With a single case, you can't tell whether it happens every week or once a year. Giving both numbers and explaining what it depends on is also a good answer.

## 4. The sheet

| | Original | A: 177 | B: empty | C: zero |
|---|---|---|---|---|
| How many | 15 | 15 | **14** | 15 |
| Total | 210 | 360 | 189 | 189 |
| Mean | 14 | 24 | **13.5** | **12.6** |
| Median | 13 | 13 | **12.5** | **12** |
| Q1 | 8.5 | 8.5 | 8.25 | 7.5 |
| Q3 | 18.5 | 18.5 | 17.5 | 17 |
| Interquartile range | 10 | 10 | 9.25 | 9.5 |

This table comes from our own program, which imitates those functions. These aren't screenshots of LibreOffice.

**Why B and C don't give the same.** The total is the same, 189. In B it's divided by the 14 numbers there are and in C, by 15, because the zero counts as a wait of 0 minutes. The “how many” row is the one that warns you.

In the chart, with A one point is very high and the others are flattened at the bottom. With B a point is missing and with C one appears on the zero.

**Quartiles in B.** With 14 data points, the halves are 4, 6, 7, **8**, 9, 11, 12 and 13, 14, 16, **18**, 19, 25, 27: the paper rule gives 8 and 18, and the sheet, 8.25 and 17.5. If you added the 12.5 to both halves, you got 8.5 and 17. The paper one and the sheet one are both done correctly: with an even number, `QUARTILE.INC` looks for a position between two data points and the rule of halves doesn't.

## 5. The club

There are 11 receipts and they add up to 880 pesos. The mean is 880 ÷ 11 = 80. For 12 matches: 12 × 80 = **960 pesos**.

One possible answer:

> I recommend setting aside about 960 pesos. The median of 50 is calculated correctly, but it's no use for a total: 600 doesn't even reach the 880 we already know we spent. The 430 trip is unusual, but it gets paid, and there's one every season. I left the match without a receipt empty, because it wasn't free: we don't know how much it cost. The two zeros stay, because playing at home costs 0. The mean of the 11 is 80, and times 12 that's 960. I'm assuming the missing one is like the others and that next season has the same home matches and only one long trip. These data don't say whether prices went up.

**It must include:** a total that includes the 430, the zeros in, the empty one out or estimated, and something the data don't show.

Also valid:

- Adding up the 880 we know and estimating the missing one separately, for example at 50: 930. You have to say it's an estimate.
- Separating by type: two at home at 0, the distant one at 430 and the rest at their mean. The eight nearby ones add up to 450, about 56 each. With nine nearby ones it's 430 + 9 × 56.25 = 936.25. It assumes the missing one was a nearby match, and that has to be found out.
- Adding a margin, if you explain where it comes from.

If you got 880, you counted the empty cell as a zero: 880 ÷ 12 × 12. If you chose the median “because there's a huge value”, you applied a recipe. The median is useful when the case in the middle matters, and here they all had to be paid.

> **Source:** the numbers in part 1 are from [Introduction to Data Science, §§12.1 to 12.4](https://rafalab.dfci.harvard.edu/dsbook/robust-summaries.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0, link only. The other calculations come from our own program.
