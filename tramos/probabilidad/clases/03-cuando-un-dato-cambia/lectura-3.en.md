---
original: 10d1a7ea1391
---
# When the fact changes nothing (10 min)

**Fictional** case. A bakery recorded 200 purchases: how they were paid for and whether the person brought their own bag. A is "brought a bag" and B is "paid by card."

| | Brought a bag | Didn't | Total |
|---|---|---|---|
| **Card** | 20 | 60 | 80 |
| **Other method** | 30 | 90 | 120 |
| **Total** | 50 | 150 | 200 |

Without knowing anything, P(A) = 50/200 = 25%. If you know they paid by card, P(A | B) = 20/80 = 25%. The total changed, the part changed and the probability stayed the same. Finding out the payment method tells you nothing about the bag.

That's what being **[independent](https://en.wikipedia.org/wiki/Independence_(probability_theory))** means: P(A | B) = P(A). The multiplication rule then gets shorter, because you can put P(A) in place of the conditional:

$$
P(A \text{ and } B) = P(A) \times P(B) \quad \text{only if they are independent}
$$

Here it gives 0.25 × 0.40 = 0.10, and the table says the same: 20 out of 200.

In the earlier office, that short calculation failed. 0.20 × 0.30 = 0.06 predicts 12 people out of 200. The table has 36.

Two cautions:

- **Independent doesn't mean "with no cases in common."** If two things never happen together, knowing that one happened assures you that the other didn't. That's a fact that changes the other one's probability: it takes it down to zero.
- **In real data it almost never matches down to the last decimal.** In this class we say whether they're independent *in the table*, that is, when picking a case at random from it. How much of a difference can be due to chance is another question.

## A multiplication that reached a trial

This case is **real**. In a robbery trial in California, in the 1960s, a mathematics instructor testified and explained the short rule. The prosecution proposed a probability for each of six traits that, according to the witnesses, described the couple who fled and their car. Among them, 1/4 for the mustache and 1/10 for the beard. Multiplying all six, it arrived at "one in 12 million." There was a conviction.

In 1968, the state's Supreme Court reversed the conviction under review. About the calculation, it pointed out two defects:

1. **Nobody showed where the numbers came from.** There were no data to back up that 1/4 or that 1/10.
2. **Nobody proved that the traits were independent.** The opinion points out that having a beard and having a mustache are overlapping categories. If most of the bearded men the calculation was about also had a mustache, it says, there is no basis for multiplying 1/4 by 1/10.

The opinion also points out an error in how the result was interpreted, which this class doesn't cover. It doesn't say who committed the robbery: it says that guilt couldn't be decided that way.

How much can the calculation change? Let's take 1,000 **made-up** men, 250 with a mustache and 100 with a beard. The short rule gives 1/4 × 1/10 = 1/40, that is, 25 with both. If 90 of the 100 who have a beard also had a mustache, there would be 90. The 90 is a number made up to show the effect; nobody had the real figure.

## Before multiplying

1. Do you have the table? Count the cell and divide by the total. There's no need to multiply.
2. Do you have a conditional? Multiply it by the probability of **its** given fact.
3. Do you only have P(A) and P(B)? Write down why the fact wouldn't change anything. If you don't have a reason or a table that shows it, leave the calculation undone and note which piece of data is missing.

## Decide without a worked example

**Fictional** case. A museum recorded 150 visits. In 45 there was a purchase at the shop. 50 visits were by school groups and, of those, 15 bought something. In 60 the audio guide was used and, of those, 30 bought something.

Decide on paper: is "bought something" independent of "school group" in this record? And of "used the audio guide"? Keep the fractions for the check.

## Takeaways

- The given fact picks the total: P(A | B) is counted only among the cases where B holds.
- P(A | B) and P(B | A) share the part and divide by different totals.
- For both things to happen, multiply the probability of one by the conditional of the other that takes the first as its given fact.
- Multiplying P(A) by P(B) directly assumes independence, and that has to be shown.

> **Sources:** the definition of independence is adapted from Wikipedia contributors, [Independence (probability theory)](https://en.wikipedia.org/w/index.php?title=Independence_(probability_theory)&oldid=1385668829), version of November 14, 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. The trial is told in our own words from the [California Supreme Court opinion of March 11, 1968](https://scocal.stanford.edu/opinion/people-v-collins-22583) (68 Cal.2d 319), consulted on December 23, 2026. The bakery, the 1,000 men and the museum are fictional.
