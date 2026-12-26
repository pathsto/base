---
original: d7d2e341ae8c
---
# One number for the whole text

Fictional case. Two models read “the dog eats bread”. The end of the text is also predicted: it is marked with a token of its own, `<end>`. This is the probability each one gave to what followed.

| What followed | Model A | Surprise of A | Model B | Surprise of B |
| --- | --- | --- | --- | --- |
| dog | 1/2 | 1 | 1 | 0 |
| eats | 1/4 | 2 | 1 | 0 |
| bread | 1/2 | 1 | 1/64 | 6 |
| `<end>` | 1/2 | 1 | 1 | 0 |
| **Sum** | | **5** | | **6** |

“The” is not in the table. These models predict from the previous token, and the first one does not have any.

## The average

The **average surprise** is the sum divided by the number of tokens measured. A has 5/4 = 1.25 bits per token. B has 6/4 = 1.5. **With less average surprise, the model predicted that text better.** Here, A.

In other texts you will see this average under the name *loss* or *cross-entropy*. It is often in another unit: do not compare those numbers with yours without checking what they are measured in.

## Why not count hits

B was certain and right three times out of four. A was never certain. Why does A win?

Look at the probability each one gave to the whole text. If something happens 1 out of every 2 times and, out of those, something else happens 1 out of every 4, the two together happen 1 out of every 8. You multiply:

- A: 1/2 × 1/4 × 1/2 × 1/2 = 1/32. That is 5 halvings.
- B: 1 × 1 × 1/64 × 1 = 1/64. That is 6 halvings.

The sum of the surprises counts the halvings of the whole text. Counting hits loses that information: it treats a model that missed by a little the same as one that took what happened to be almost impossible.

## The same tokens

The comparison is valid if the two averages come from **the same tokens**. A predictable text gives less surprise than an odd one, with any model. If you take a hard token away from one of them, you no longer know whether it is better or whether it had an easier test.

With several sentences, add up the surprise of all of them and divide by the total number of tokens. Averaging the averages of each sentence gives too much weight to those of the short sentences.

The test text can't be one that was used to build the model either. A table that only repeats what it already counted would do well there and badly on a new text. It is set aside before starting and is not used for anything else, not even to make the list of tokens.

## A yardstick: sharing equally

Is 1.25 bits a small number? Compare with a model that knows nothing and shares in equal parts. With a list of 8 tokens, each one gets 1/8: always 3 bits. A model that averages more than 3 bits on that text predicted worse than sharing equally.

## Complete the reason

Copy onto your sheet and complete. To another text, two models with a list of 4 tokens gave:

- Model C: 1/4, 1/2, 1/8. It adds up to ____ and averages ____ bits.
- Model D: 1/2, 1/2, 1/32. It adds up to ____ and averages ____ bits.
- ____ predicted better, because ____.
- Sharing equally gives ____ bits. Compared with that, model D ____.

You will use your answers in the check.

> **Source:** the average of the surprise is adapted from [Information Theory, §25.1.2.3](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), and the name *cross-entropy loss*, from §25.1.3, in *Dive into Deep Learning*, by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: rewording, average in bits, and our own cases and calculations. For comparing by the probability of the whole text, see §3.3 of [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only.
