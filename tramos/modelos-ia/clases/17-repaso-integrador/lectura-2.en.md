---
original: a638275eefeb
---
# A test that separates two causes

“It failed because it was badly trained” may be true. It may also be the first thing that came to mind. To find out you need a test that gives **one result if that is the cause and a different one if the other is**.

The order we use:

1. **What was seen.** The exact text that went in, what came out and what was expected.
2. **Two causes** that explain the same thing that was seen.
3. **A test**, and what would come out with each cause. You write it before doing it.
4. **What came out** and which cause is left weaker.

If in step 3 you get the same with both, that test is no use for choosing. Look for another.

## A worked example

Fictional case. An ice cream shop tests an assistant with 40 saved questions and it gets 34 right. Then the shop uses it for a week with 40 questions from customers and it gets 22 right.

- **Cause A, copies:** 24 of the 40 test questions were already in the training data. The 34 was inflated.
- **Cause B, another kind of question:** the 34 does not depend on the copies, but customers ask different things from the ones that were tested.

**A test that does not separate them:** running the same 40 again. With both causes the same 34 can come out.

**One that does:** counting the copies and the new ones separately.

| Test questions | With cause A | With cause B |
| --- | --- | --- |
| Copies (24) | 24 | 20 |
| New (16) | 10 | 14 |
| Total (40) | 34 | 34 |
| Right answers in the new ones | 63% | 88% |

The total is the same and the row of new ones is not. With A, it does almost as badly on what it had not seen as on what customers ask: 22 out of 40 is 55%. With B, the new ones go well and the problem only appears with the customers.

These are numbers made up to show each case cleanly. In a real one both things could happen at once, and with 16 questions one or two right answers move the percentage quite a bit.

## What is settled and what is not

If it comes out as A predicted, B is left weaker. That does not prove A: there could be a third cause that nobody wrote down and that gives the same. That is why you sign “this is what best explains what we saw”, and say what would bring it down.

With another company’s model you will often not see the weights or the training data. You can still change the text that goes in and compare outputs. Some causes cannot be separated that way, and that gets written down too.

## Complete it

Fictional case. A model from the ice cream shop, trained for 6 passes, has an average surprise of 3 bits on messages it did not see. There is a saved copy from each pass.

- **Cause A:** at first it also got better on what it did not see, and then it fitted its text too closely.
- **Cause B:** it never did well with those messages, because they are different from the ones in its text.

Copy and complete: what would you measure in the 6 copies and what shape would the result have with each cause? Keep it for the check.

> **Source:** that copies between training and test inflate a result, and that they have to be taken out of the test, is adapted from [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets), by Google, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: explained in our own words. The four-step method, the ice cream shop and its numbers are our own.
