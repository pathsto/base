---
original: 7107a6bf76b4
---
# The checkout report (20 min)

**Allowed help: none, with paper and an ordinary calculator.** The whole case is **fictional**.

At a supermarket's self-checkouts, a program gives each purchase a score from 1 to 10. It alerts if the score is **greater than or equal to the threshold**, and then a person checks the purchase. To test it, twelve purchases were reviewed in full:

- With a billing error (4): scores 3, 6, 7 and 9.
- Without a billing error (8): scores 1, 2, 2, 4, 5, 5, 6 and 8.

Costs: checking a purchase without an error takes 2 minutes. A billing error that gets missed takes 15 minutes of complaints and adjustments.

Base rate: in the supermarket, 4 out of every 100 purchases have an error.

| Threshold | False positives | False negatives |
|---|---|---|
| 3 | 5 | 0 |
| 6 | 2 | 1 |
| 9 | 0 | 3 |

The table is right. From that, someone wrote a report with eight sentences. **Two have an error.**

1. With threshold 6 there are five alerts, counting the two purchases that score exactly 6.
2. With threshold 6 only one purchase with a billing error is missed, the one that scores 3.
3. When the threshold goes up from 6 to 9, false positives drop from 2 to 0 and false negatives rise from 1 to 3.
4. Threshold 6 is better than 3 without looking at the costs: it adds up to 3 errors against 5.
5. For these twelve purchases, with the given costs, threshold 3 is best: it costs 10 minutes, against 19 for 6 and 45 for 9.
6. In 1000 supermarket purchases, each purchase with an error in the test stands for 10 and each one without an error, for 120.
7. With that base rate threshold 9 is best, so with 9 fewer billing errors are missed than with 6.
8. Before using the chosen threshold it has to be compared with others on new purchases already reviewed, because it came from only twelve.

For each sentence, write whether you accept it and why. For the two that have an error, point out which part is wrong, **which number in the case shows it** and how you'd correct it. Before opening the solution, write down which one made you hesitate most.
