---
original: edd4d8946b86
---
# If all three go in the same truck

The **fictional** flower shop puts the three bouquets in a single truck. Each delivery still fails on 200 out of every 1,000 mornings. Is the probability that at least one fails still 48.8%?

You can't tell from that information. The 0.8 × 0.8 × 0.8 assumed that knowing what happened with some says nothing about the rest. If they share a truck, it may say a lot. Look at two extreme cases.

## They always fail together

The only cause of failure is that the truck doesn't start. It happens on 200 out of every 1,000 mornings, and on those mornings no bouquet arrives. On the other 800, all three arrive.

At least one fails on 200 mornings: **20%**. It's less than 48.8%, because all the failures fall on the same days.

## They never fail together

Now the truck always starts, but on 600 out of every 1,000 mornings it's full and leaves one bouquet behind, only one. Each address goes without its bouquet on 200 of those mornings, always different ones: 200 + 200 + 200 = 600.

At least one fails on 600 mornings: **60%**. It's more than 48.8%, because no failure coincides with another. In this case the owner's sum is correct.

| How they fail | None fails | At least one fails |
|---|---|---|
| Independent | 512 out of 1,000 | 488 out of 1,000 |
| Always together | 800 out of 1,000 | 200 out of 1,000 |
| Never together | 400 out of 1,000 | 600 out of 1,000 |

In all three rows, each delivery fails on 200 out of every 1,000 mornings. What changes is how often they coincide. Sharing a truck doesn't always push in the same direction: it depends on **why** they fail.

## What falls and what stands

- **What falls** is multiplying 0.8 three times. That needed independence.
- **1 − P(none) still stands.** Look at the table: each row adds up to 1,000. If you counted the mornings without failures in a record, you can subtract even if they share a truck.
- **The limits still stand.** “At least one fails” can never be lower than the delivery that fails most, because those mornings already count. It can't be higher than the sum of the three either. If the sum goes over 100%, the limit is 100%.

Going in different trucks doesn't guarantee that they're independent either. Heavy rain or a delay at the warehouse can ruin all three deliveries just the same. To know how often they coincide you have to look at a record that notes all three **every morning**, not one total per delivery.

## Decide without help

Two fictional deliveries share a truck. The first fails on 40 out of every 100 mornings and the second, on 25 out of every 100. There's no record of how many times they failed together. On your sheet, write down:

1. the lowest and the highest value that “at least one fails” can have, with a story for each extreme;
2. what it would be if they were independent.

Save your answers before the check.

## To take with you

- “At least one” includes two, three or all of them happening.
- When you add, subtract what you counted twice. If two things can't happen at once, there's nothing to subtract.
- P(at least one) = 1 − P(none) always holds. Multiplying to get P(none) needs independence.
- If you don't know how often they coincide, give a range and not a single number.

> **Source:** the warning not to multiply without checking independence is in Rafael A. Irizarry, [Introduction to Data Science, §13.5.2](https://rafalab.dfci.harvard.edu/dsbook/probability.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): it's only linked and told in our own words. The two extreme cases, the table and the limits are our own work, counting mornings.
