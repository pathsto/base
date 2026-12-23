---
original: 8ca149a54163
---
# From the average to the probabilities

You have the weights for `tea bread first`: 2/3, 1/6 and 1/6. There are three steps left.

## Putting the values together

Each token hands over its value, which comes from passing its sum through the table of values. It is multiplied by its weight and everything is added.

| Token | Value | Weight | Contribution |
| --- | --- | --- | --- |
| `tea` | (6, 0) | 2/3 | (4, 0) |
| `bread` | (−3, 0) | 1/6 | (−0.5, 0) |
| `first` | (0, 0) | 1/6 | (0, 0) |

Attention gives (3.5, 0). To that you add the vector `first` came in with, (0, 1), so as not to lose it: you get **(3.5, 1)**. The first number says which item it leans towards, positive for `tea` and negative for `bread`. The second comes from `first` itself.

## The layer of units

A **unit** multiplies each input by a weight, adds and compares with its threshold, the number it has to go over. In the simplest version it gives 1 or 0: it switches on or it does not. Here it gives **how far it went over the threshold**, and 0 if it did not go over. The threshold is still there: it is subtracted, and anything left negative becomes 0. For example, with threshold 1.5: if the sum is 5.5, the unit that only switches on gives 1 and this one gives 4. If the sum goes up to 5.6, the first stays at 1 and this one goes to 4.1. That way, when the unit goes over the threshold, a small change in the input also shows in the output.

This model has one layer of two units:

| Unit | Weights | Threshold | With (3.5, 1) | Gives |
| --- | --- | --- | --- | --- |
| A | 1 and 2 | 1.5 | 3.5 + 2 − 1.5 = 4 | 4 |
| B | −1 and 2 | 1 | ____ | ____ |

The weights of a unit and the weights of attention share a name, but they are not the same thing. Those of the unit are stored in a table. Those of attention are calculated again for each text.

## One score per token

The **output table** has one row per token in the vocabulary and one column per unit. Each token gets a score: compare its row with what the units gave.

| Token | Row (A, B) | Score | Power of 2 |
| --- | --- | --- | --- |
| `tea` | (1, 0) | 1 × 4 + 0 × 0 = 4 | 16 |
| `bread` | (0, 1) | 0 | 1 |
| `first` | (−1, −1) | ____ | ____ |
| `<end>` | (0, 0) | 0 | 1 |

`<end>` is the token that marks the end of the text. To get to the probabilities, add the four powers and divide each one by the total.

**Copy the two tables on your sheet and fill in the blanks.** A hint: raising 2 to −1 gives 1/2, and to −2, 1/4. Keep halving. Then calculate the probability of `tea`. Keep the calculations for the check.

## What came out of all this

The model does not store the sentence `tea bread first` anywhere, nor a rule that says “repeat the first item”. There are tables of numbers, and the result comes from multiplying, adding, comparing with a threshold and dividing. With those probabilities, a separate rule chooses the next token.

## Decide before going on

The model receives `tea bread first` and then `bread tea first`. Does the result change if you take the positions out? And if you leave them in? Now think about `tea first bread` and `first tea bread`, with positions. Write what you expect in each case and why. Keep it: you will check it in the practice.

> **Sources:** adding the token's own vector, the layer of units after attention and the table that gives one score per token follow, in our own words, [Speech and Language Processing, §§7.2 and 7.5](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only. The unit that gives how far it went over adapts [Dive into Deep Learning, §4.1](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: our own summary and example.
