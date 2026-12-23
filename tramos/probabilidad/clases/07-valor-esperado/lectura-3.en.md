---
original: d13a01c98755
---
# When the average doesn't show yet (8 min)

**Fictional** case. A moving company breaks a pane of glass in 2 out of every 100 trips, and replacing it costs 500 pesos. The expected cost is 10 pesos per trip: 0.02 × 500.

Someone at the company goes over their last 50 trips. No glass was broken, so the average cost was 0. Is the 10 wrong?

## With 50 trips, which averages can come up

The average of 50 trips can't be just any number. Each broken pane adds 500 pesos, which shared among 50 trips is 10. So the average jumps in steps of 10.

The table shows how often each thing happens. It was calculated by a program written for this class, with two assumptions: the probability is the same on every trip, and breaking a pane on one trip doesn't change what happens on another.

| Broken panes in 50 trips | Average cost per trip | Out of every 100 batches of 50 trips |
|---|---|---|
| 0 | 0 | 36 |
| 1 | 10 | 37 |
| 2 | 20 | 19 |
| 3 or more | 30 or more | 8 |

The numbers in the last column are rounded to the nearest whole number.

You can do the first row with a calculator. A trip ends without breakages with probability 0.98. For all 50 to go well, multiply 0.98 by itself 50 times: it gives about 0.36.

More than a third of the batches have **no** breakage at all. In those batches the average cost is 0, and the expected value is still 10.

## With more trips, the average gets closer

The same program looked for the range where the average falls in at least 95 out of every 100 batches:

| Trips per batch | Range of the average |
|---|---|
| 50 | 0 to 30 |
| 500 | 4 to 17 |
| 5,000 | 8.1 to 12 |

When what can happen is **infrequent and expensive**, it takes many repetitions for the average to look like the expected value. In 50 trips, only one breakage is expected. One more or one fewer changes the whole average.

Two cautions follow. A short batch without failures doesn't show that the risk is zero. And a short batch with two or three doesn't show that the calculation is wrong. In both cases the evidence is weak because there are few cases.

## To decide

Someone else goes over 50 trips of their own and finds 3 broken panes. They say: “The average was 30, so the 10 is wrong.” Think about what you'd answer and which row of the first table you'd use. Then go on to the check.

## To take away

- The expected value adds up each result times its probability, with losses as negatives.
- It's the average of many repetitions. It isn't the most likely result or what will happen next time.
- Whoever brings together many similar, independent cases looks at the average. Whoever has just one also looks at whether they can pay for the worst loss.
- With uncommon failures, thirty or fifty cases can give an average very far from the expected value without there being any mistake.

> **Source:** that the average gets closer to the expected value as repetitions increase is in [Introduction to Data Science, §14.6](https://rafalab.dfci.harvard.edu/dsbook/random-variables.html), by Rafael A. Irizarry, CC BY-NC-SA 4.0. Link only. The case and both tables are our own.
