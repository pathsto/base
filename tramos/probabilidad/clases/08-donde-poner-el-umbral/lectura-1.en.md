---
original: 89acdac4eff3
---
# Two errors, counted separately (8 min)

Many alerts start with a number. A program gives each case a score, and someone decides from which score on to alert. That limit is the **threshold**, or cutoff point. In this class the rule is always the same:

> **Alert if the score is greater than or equal to the threshold.**

So a tie means an alert: with threshold 6, a score of 6 gets one. Other programs alert only if the score is greater. Both rules work, but they give different counts, so you have to say which one you're using.

## The two errors

**Fictional** case. A public bike system gives each bike a wear score from 1 to 10. If the score reaches the threshold, it alerts and the bike goes to the workshop. To test it, they inspected ten bikes thoroughly, whether or not the system alerted. That's how we know which ones had a fault.

```text
score         1   2   3   4   5   6   7   8   9   10
fault                     X       X   X       X
no fault      o   o   o       oo          o
```

Each X or each o is one bike. The two o's side by side are two bikes with score 5.

- **False positive**: there's an alert and the bike was fine. It went to the workshop for nothing.
- **False negative**: there's no alert and the bike had a fault. It stayed on the street.

“Positive” means there was an alert, not that the news is good.

## One threshold, worked out

With **threshold 6**, scores 6, 7, 8 and 9 get an alert.

1. There are four alerts. Three had a fault (6, 7 and 9) and one didn't (8): **1 false positive**.
2. Six are left without an alert. Five were fine and one had a fault (4): **1 false negative**.
3. Check: 4 bikes had a fault. 3 got an alert and 1 didn't, and 3 + 1 = 4.

The bike with a score of exactly 6 gets an alert, and it had a fault. With the rule “greater than 6” it would have been missed.

## Moving the threshold

| Threshold | False positives | False negatives |
|---|---|---|
| 4 | 3 | 0 |
| 6 | 1 | 1 |
| 9 | 0 | 3 |

When you raise the threshold, there are fewer alerts or the same number. So false positives go down or stay the same, and false negatives go up or stay the same. You never improve both just by moving the threshold. For that you need a score that separates the cases better.

> **Source:** the idea that moving the cutoff point trades one error for the other is adapted from [Sensitivity and specificity](https://en.wikipedia.org/wiki/Sensitivity_and_specificity), by Wikipedia contributors, version of November 9, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, a rule for ties and our own case.
