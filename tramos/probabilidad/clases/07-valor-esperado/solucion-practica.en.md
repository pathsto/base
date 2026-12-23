---
original: 881d22775468
---
# To compare your calculations

## 1. The dice game

(1 − 2 + 3 − 4 + 5 − 6) ÷ 6 = −3 ÷ 6 = **−0.5**. Adding up the six products by 1/6 is also fine.

The simulation with 10,000 rolls was closer. The −0.57 doesn't show a mistake: with 100 rolls it's normal to be several tenths away from −0.5. In about 70 out of every 100 batches of 100 rolls, the average falls between −0.9 and −0.1. The −0.57 came closer than most. If you predicted zero because three numbers win and three lose, you counted how often each thing happens, but not how much: the even numbers add up to 12 and the odd ones to 9.

## 2. The warranty

1. Without the warranty, the 36 people spend 1 × 360 = 360 pesos: **10 per person**. With it they spend 36 × 25 = 900: **25 per person**.
2. Someone who buys it and has a failure saves 360 and paid 25: they gain 335. Someone without failures loses 25.

   1/36 × 335 + 35/36 × (−25) = (335 − 875) ÷ 36 = −540 ÷ 36 = **−15**

   It matches 10 − 25. If you used rounded decimals, a difference in the last one is fine.
3. The table:

| | Without the warranty | With the warranty |
|---|---|---|
| Average spending | 10 | 25 |
| Worst possible spending | 360 | 25 |

4. **10 pesos**, the same as the average spending on repairs. With a lower price, the expected value of buying it would be positive.

If you got 180 instead of 10, you averaged 360 and 0 as if they were equally likely.

**Who needs each number.** The average, for the company that sells many warranties and for anyone who can pay 360 pesos without trouble. The worst spending, for someone who buys just one and has nowhere to get the money from. For that person, paying 15 pesos extra on average can be a good decision.

Buying it or not: both decisions are fine if the reason uses the right number. “I'm buying it because on average I save money” isn't, because on average it costs 15 more. Neither is “I'm not buying it because it won't fail”: 1 out of every 36 does.

## 3. The thirty purchases

On average, less than one failure is expected: 30 ÷ 36 is about 0.83. With the formula in step 3, each failure adds 12 pesos to the average.

**The program's batch** has a single double six, on roll 14. The average spending is 1 × 360 ÷ 30 = **12 pesos**. It's close to 10 and below the 25 of the warranty. Yours may be very different.

This is what can be expected, calculated with another program and rounded to the nearest whole number:

| Failures in 30 | Average spending | Out of every 100 batches |
|---|---|---|
| 0 | 0 | 43 |
| 1 | 12 | 37 |
| 2 | 24 | 15 |
| 3 | 36 | 4 |
| 4 or more | 48 or more | 1 |

Look up in the table the average you noted before rolling. If you said 0 or 24 would make you doubt, notice that they come up in 43 and 15 out of every 100 batches even though the calculation is right. A 48 or more is rare, about 1 out of every 100: it's a reason to check the count, not to roll again.

- **The average never gives exactly 10.** It goes in steps of 12, so no batch of 30 can match the expected value.
- **The most frequent result is to see no failure.** If that happened to you, the average spending was 0, and that doesn't mean the failure doesn't exist.
- **With three failures or more**, the average goes over 25. In that batch, the 30 people together would have spent less with the warranty. It happens in about 5 out of every 100 batches and doesn't change the calculation in part 2.
- **Five or more** come up in about 1 out of every 750 batches. It's very rare, but possible. If you checked the count and it's right, your batch is valid.

The program drew ten more batches of 30. The failures were 2, 0, 1, 0, 1, 0, 1, 0, 1 and 0.

How much do you have to repeat? In at least 95 out of every 100 batches of 300 purchases, the average falls between 3.6 and 16.8 pesos. With 3,000 purchases, between 7.9 and 12.1.

**What your batch shows:** what those 30 people spent and how much an average can change with few cases. **What it doesn't show:** that the 1 out of every 36 is false or true. That number was an assumption and the dice copy it: they say nothing about a real washing machine.

## 4. The bicycles

The calculation is the same for each bicycle. Without insurance, the expected cost is 0.04 × 500 = **20 pesos** per year. The insurance costs 28, so buying it has an expected value of −8.

| | Expected cost without insurance | Price of the insurance | What the worst loss is compared with |
|---|---|---|---|
| A | 12 thefts, 6,000 | 8,400 | 20,000 put aside covers 40 thefts |
| B | 20 | 28 | 500, with 60 put aside |
| C | 6,000 | 8,400 | up to 150,000 if the shed is emptied, with 20,000 put aside |

**A. Not insuring is reasonable.** 12 thefts per year are expected, and the money put aside pays for 40. If the thefts are independent, going over 40 is almost impossible: the program gives less than 1 in a billion. Paying 8,400 to avoid an expected cost of 6,000 costs 2,400 per year. You can also defend the insurance if the cooperative prefers a fixed cost, as long as you state those 2,400. Having less money put aside, or thefts that come in waves by neighborhood, would change the decision.

**B. Insuring is reasonable.** On average Lucía pays 8 pesos extra, but can't replace a 500-peso bicycle with 60 put aside, and without a bicycle there's no work. Having savings, another bicycle or someone who could lend one would change the decision. Not insuring and saving up can also be defended, if you say what Lucía would do in the meantime in case of theft.

**C. Repeating the answer from A isn't enough.** They're the same 300 bicycles and the same expected cost, 6,000. What changes is that they're no longer 300 separate cases: a single theft can take them all.

Think of the extreme case, where either all of them are taken or none. For each bicycle to keep its 4 out of every 100, the shed has to be emptied in 4 out of every 100 years: 0.04 × 150,000 = 6,000 per year on average, the same as in A. But in 96 out of every 100 years the loss is 0, and in the other 4 it's 150,000.

The average of many cases protects you when losses come spread out. Here the worst loss is 150,000 pesos and the money put aside is 20,000. The cooperative can insure for 8,400, or spread the bicycles over several places and get back to something like A. Not insuring and leaving all 300 in the shed can be defended if there's another way to pay the 150,000, or a fact showing that no more than 40 can be lost together, such as separate locked cages. Without either, it can't.

**It can't be missing:** the expected cost of each situation, the loss that each party couldn't pay and, in C, that the thefts aren't independent.

If in C you wrote “there are many, so I look at the average”, that's the mistake this case was after. Having many isn't enough: they also must not be lost together.

> **Source:** the dice game is from [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), §6.1, by Charles M. Grinstead and J. Laurie Snell, GFDL, link only. The tables and batches come from our own programs.
