---
original: 9f4fdff0864f
---
# The cases you tested and the ones that arrive (10 min)

Of the ten bikes in the test, four had a fault. They were chosen that way so there would be faults to look at. On the street there are far fewer. Let's suppose that **4 out of every 100** have a fault. That proportion, before looking at any score, is the **base rate**. It's a **fictional** figure.

If you count the errors in the test, the bikes without a fault weigh far too little. You have to reweight them.

## Reweighting

Think of 100 bikes on the street: 4 with a fault and 96 without.

- The test had 4 with a fault. Each one stands for 4 ÷ 4 = **1** on the street.
- The test had 6 without a fault. Each one stands for 96 ÷ 6 = **16** on the street.

So each false negative in the test counts as 1 and each false positive counts as 16. With the first costs, 1 hour per false positive and 3 per false negative:

| Threshold | False positives per 100 | False negatives per 100 | Cost in hours per 100 |
|---|---|---|---|
| 4 | 3 × 16 = 48 | 0 × 1 = 0 | 48 × 1 + 0 × 3 = **48** |
| 6 | 1 × 16 = 16 | 1 × 1 = 1 | 16 × 1 + 1 × 3 = **19** |
| 9 | 0 × 16 = 0 | 3 × 1 = 3 | 0 × 1 + 3 × 3 = **9** |

In the test, 4 won. On the street, 9 wins, and it also wins among all ten thresholds. Neither the system nor the costs changed: what changed is how many bikes without a fault there are for each one with a fault. There are so many that unnecessary trips to the workshop get expensive.

Winning on cost doesn't mean that 9 detects well: it misses 3 out of every 4 faults.

## What this calculation assumes

That on the street the system gets things right and wrong in the same proportion as in the test, within each group. With threshold 6 it alerted for 3 of the 4 with a fault and for 1 of the 6 without. In symbols:

- P(alert | fault) = 3/4. Read it as “probability of an alert given that there's a fault.”
- P(alert | no fault) = 1/6. Read it as “probability of an alert given that there's no fault.”

The bar separates what you're asking from the group you're counting in. Reweighting changes the size of the groups and leaves those two proportions alone. If the street has another bike model that gets different scores, the calculation no longer holds.

And one more limit: a threshold chosen with ten or twenty cases may not be the best for the next ones, so you have to compare it with others on new cases before trusting it.

## Decide without help

The supplier changed: now many faults break a part that has to be brought from far away. Each fault that stays on the street now costs **20 hours** of work. An unnecessary trip to the workshop is still 1 hour, and the base rate is still 4 out of every 100. Which of the three thresholds do you choose? Do the calculation on paper and keep it for the check.

## Takeaways

- The rule is to alert if the score is greater than or equal to the threshold. On a tie, you alert.
- Raising the threshold trades false positives for false negatives. Which one is better depends on what each costs.
- If the cases you tested don't have the same base rate as the ones that arrive, reweight them before choosing.
- If a cost or the base rate changes, do the calculation again.

> **Source:** the case, the data and the calculations are our own.
