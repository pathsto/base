---
original: 51c52315b16a
---
# To compare your calculations

## 1. What shape it has

1. At 20 hits: half of 40.
2. With more attempts, the shape is lower and wider.
3. No. With 160 attempts there are more possible results and the probability is shared among more of them. The most likely one is still the one in the middle, but each exact result takes a smaller part.

## 2. From 0 to 4, by hand

**Assumptions.** Each call has 6 out of 10 probability of being answered, and one being answered doesn't change the probability of the others.

| Answered | Paths | One path | Probability | Sets out of 10,000 |
|---|---|---|---|---|
| 0 | 1 | 0.0256 | 0.0256 | 256 |
| 1 | 4 | 0.0384 | 0.1536 | 1,536 |
| 2 | 6 | 0.0576 | 0.3456 | 3,456 |
| 3 | 4 | 0.0864 | 0.3456 | 3,456 |
| 4 | 1 | 0.1296 | 0.1296 | 1,296 |

Out of every 100 sets: about 3, 15, 35, 35 and 13. With rounding they add up to 101. That 2 and 3 tie is a coincidence of 0.6.

If your column of sets adds up to 3,376, you used a single path per row.

**Average.** (1 × 1,536 + 2 × 3,456 + 3 × 3,456 + 4 × 1,296) ÷ 10,000 = 24,000 ÷ 10,000 = **2.4 answered**.

**Standard deviation.**

| Answered | Distance to 2.4 | Squared | Square × sets |
|---|---|---|---|
| 0 | 2.4 | 5.76 | 1,474.56 |
| 1 | 1.4 | 1.96 | 3,010.56 |
| 2 | 0.4 | 0.16 | 552.96 |
| 3 | 0.6 | 0.36 | 1,244.16 |
| 4 | 1.6 | 2.56 | 3,317.76 |

They add up to 9,600. Divided by 10,000 that gives 0.96, and the root is **0.98**. The shortcut gives the same: 4 × 0.6 × 0.4 = 0.96.

One possible sentence: “On average 2.4 out of every four calls are answered, and a set is usually around one call away from that”. If you wrote 0.96 as the standard deviation, you missed the root. Here it hardly shows because the number is close to 1.

**When it fails.** Many answers are valid. If the calls are made during a match, fewer are answered: the probability isn't the same. If the four numbers belong to the same office and it has closed, they aren't independent.

## 3. Two hundred sets

| Answered | Expected | Standard deviation of the count | In at least 95 out of 100 sheets it's between |
|---|---|---|---|
| 0 | 5.1 | 2.2 | 1 and 10 |
| 1 | 30.7 | 5.1 | 21 and 41 |
| 2 | 69.1 | 6.7 | 56 and 82 |
| 3 | 69.1 | 6.7 | 56 and 82 |
| 4 | 25.9 | 4.7 | 17 and 36 |

Each range looks at a single row. Since the table has five, it's common for one to fall outside: in about 19 out of every 100 sheets, some row is more than two standard deviations away. More than three, in about 1 out of every 100. If one of yours is between two and three, note it: there's no need to redo anything.

In about 95 out of every 100 sheets, the average of the 200 sets is between 2.27 and 2.53. In as many, the standard deviation is between 0.89 and 1.06. A little outside can happen too.

**The program's 200:**

| Answered | Came out | Difference | Difference ÷ standard deviation |
|---|---|---|---|
| 0 | 2 | −3.1 | −1.4 |
| 1 | 36 | 5.3 | 1.0 |
| 2 | 74 | 4.9 | 0.7 |
| 3 | 66 | −3.1 | −0.5 |
| 4 | 22 | −3.9 | −0.8 |

The average is 2.35 and the standard deviation, 0.93. The row furthest off is the one for 0, with 1.4 standard deviations: common. If you look only at the difference, though, the worst seem to be the rows for 1 and 2. That's why it's better to measure in standard deviations: being 3 short when you expect 5 isn't the same as when you expect 69. If you got 1.3 or 1.5 from rounding earlier, that's fine.

**The ten counts with 2 answered.** The program's go from 63 to 82, and none is exactly 69. Yours may be others. What can't happen is that all ten always give the same number: if so, the sheet isn't recalculating.

**What your sheet shows:** how much 200 sets vary when the probability is 0.6 and the calls are independent, and that your path calculation is compatible with that. **What it doesn't show:** that in the real survey 6 out of 10 are answered, or that they're independent. You wrote both things into the formula yourself.

## 4. The restaurant

**The manager isn't right.** The average matches because the 0.8 came from the same record: it was always going to match. You have to look at the rest of the table.

| Turned up | Expected in 100 tables by the calculation | Record |
|---|---|---|
| 0 | 0.2 | 16 |
| 1 | 2.6 | 2 |
| 2 | 15.4 | 3 |
| 3 | 41.0 | 4 |
| 4 | 41.0 | 75 |

The calculation expects less than one empty table in 100, 0.16, with a standard deviation of the count of 0.4. There were 16. Chance isn't a reasonable explanation. It also shows in the standard deviation per table: the calculation gives 0.8 people and the record, **1.5**. The average square in the record is (16 × 10.24 + 2 × 4.84 + 3 × 1.44 + 4 × 0.04 + 75 × 0.64) ÷ 100 = 2.26.

**What fails.** One reasonable explanation is that the people at a table come together or stay away together: if the birthday is called off, nobody comes. That would break independence. It may also be that not all tables have the same probability, for example if last-minute bookings fail more often. With this table you can't know which it is, or whether it's both.

**A possible recommendation:** have a waiting list, because 16 out of every 100 booked tables stayed empty, and use that record instead of the calculation with 0.8. If there are 20 tables booked on Saturday, about 3 empty ones are expected, more or fewer depending on the day. That assumes Saturday resembles the previous 100 tables.

Another measure is also valid, such as confirming by phone on the day, if it rests on the empty tables in the record.

**It can't be missing:** that the matching average isn't enough to accept the table, the comparison between 16 and what the calculation gave, and an assumption that fails. The standard deviation of 1.5 is good extra evidence, but it isn't needed.

If you agreed with the manager because the average matches, that's the mistake this case was looking for.

> **Source:** the cases and the batches are our own. The ranges, the percentages of sheets and the batches come from our own programs; the percentages are rounded to the nearest whole number.
