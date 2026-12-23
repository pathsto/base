---
original: 5289caa3e6dc
---
# A second alert: can you multiply?

Back to the fictional stadium. The gate beeped for 1,160 people: 180 with a flare and 980 without. For those people, the probability of carrying a flare is no longer 2% but 15.5%. **The posterior from the first alert is what you know before the second.** That’s why the new table starts with 1,160 people and not with 10,000.

## A dog that smells gunpowder

A dog sniffs each of the 1,160 people. It flags 90 out of every 100 carrying a flare and 10 out of every 100 who aren’t, just like the gate. It gets things wrong for other reasons: other smells confuse it, not buckles. Its handler doesn’t know whether the gate beeped.

| Out of the 1,160 | The dog flags | Doesn’t flag |
|---|---|---|
| 180 with a flare | 162 | 18 |
| 980 without a flare | 98 | 882 |

It flagged 260 people and 162 are carrying a flare: 62.3%.

Applying the 10% to those 980 is the same as multiplying: 10% of 10% of the 9,800 people without a flare is 98. **You can do it because we’re assuming something**: that, within each row, the dog is right and wrong just as often with people who made the gate beep as with people who didn’t. We say that the two alerts are **independent** within each row. It’s an assumption, not a result of the calculation. Always write it next to the number.

## The same gate, again

Now, instead of the dog, each person walks through the gate again in the same clothes. Anyone who set it off with their buckle is still wearing the buckle. Look at the extreme case, where the gate always responds the same way to the same person.

| Out of the 1,160 | Beeps again | Doesn’t beep |
|---|---|---|
| 180 with a flare | 180 | 0 |
| 980 without a flare | 980 | 0 |

It beeped twice for the same 1,160 people: 180 ÷ 1,160 = 15.5%. The second alert added nothing. Anyone who multiplies anyway announces 62.3% and is off by a lot, even though the gate’s percentages are correct.

There are many cases in between. If some people take off their belts, the second pass through the gate does tell you something. To find out how much, you have to count how many people in each row make it beep again.

```mermaid
flowchart TD
  accTitle: What to do with a second alert
  accDescr: If the cases with both alerts have been counted, use those numbers. If not, look at whether the second detector fails for other reasons. If it does, multiply and state the assumption. If not, do not multiply.
  A{Have the cases with both alerts been counted?} -->|yes| B[Use those numbers]
  A -->|no| C{Does the second one fail for other reasons?}
  C -->|yes| D[Multiply and write down the assumption]
  C -->|no, or unknown| E[Do not multiply: you have to count]
```

Another brand or a new device isn’t enough to say “other reasons.” Two gates from different brands beep at the same buckle.

## Complete the case

The gate beeped for a person and the dog did **not** flag them. On your sheet, use the other column of the dog’s table and calculate the probability that they’re carrying a flare. Compare the result with the 2% at the start and work out why it comes to that. You’ll need it in the check.

> **Source.** Our own explanation, with a fictional case. The idea of chaining results, where what comes out of one calculation is the starting point for the next, is in [§11.3 of Russell A. Poldrack’s book](https://statsthinking21.github.io/statsthinking21-core-site/bayesian-statistics.html), CC BY-NC 4.0, link only.
