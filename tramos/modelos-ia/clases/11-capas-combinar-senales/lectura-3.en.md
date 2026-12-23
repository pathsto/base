---
original: 13ab48525103
---
# Two layers

A single unit cannot do “one or the other, but not both” with A and B. What if we give it other inputs, calculated beforehand by other units?

The phrase itself gives a clue: “at least one” **and not** “both”. Each half can be done by one unit.

## Build the network

A **layer** is a group of units that receive the same inputs. Here there are two layers:

- **Middle layer.** Its units receive A and B. Unit P does “at least one”: weights 1 and 1, threshold 0. Unit Q does “both”: weights 1 and 1, threshold 1.
- **Output layer.** One unit receives P and Q, not A and B. It does “P and not Q”: weights 1 and −1, threshold 0.

| A | B | P | Q | Sum in the output | Output |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 − 0 = 0 | 0 |
| 0 | 1 | 1 | 0 | 1 − 0 = 1 | 1 |
| 1 | 0 | 1 | 0 | 1 − 0 = 1 | 1 |
| 1 | 1 | 1 | 1 | 1 − 1 = 0 | 0 |

The output unit follows the same rule as the others. What changed is what it receives: rows 0, 1 and 1, 0 reach it looking the same, as 1 and 0. For this unit the request is “P and not Q”, which a single unit can do.

There are other ways to share the work between the two layers. In the practice you will build one.

## The threshold in the middle is needed

Adding layers is not enough on its own. Suppose P and Q passed on their sum as it is, without comparing it. The output would be a sum of sums: so many times A plus so many times B. A single unit could already do that.

## Follow a change, worked out

In the network above, the threshold of Q goes down from 1 to 0. Which rows change? We go from the inside out:

1. **Which sums cross the new threshold?** Those of Q are 0, 1, 1 and 2. Now 1 passes too, and Q switches on in rows 0, 1 and 1, 0.
2. **What reaches the output?** In those two rows, P = 1 and Q = 1. The sum is 0 and the output switches off.
3. **And the other rows?** The output receives the same as before. They do not change.

The network now never switches on. If what changes is a **weight**, look only at the rows where that input is 1: in the others it is multiplied by 0. And a change in the middle may not reach the output.

## Decide before you try it

Go back to the original network. The weight of B in P goes from 1 to 0. Which rows change in P and which ones in the output? Keep your decision for the quiz.

## In real models

In this class you choose the weights. In a model they are adjusted during training, with small nudges that lower the error. With a threshold, a small nudge often does not move the output, and you cannot tell whether it helped. That is why the units in models use a curve, or a cut that turns negatives into 0, instead of a threshold: that way they can be adjusted little by little.

The units in a language model do not usually receive signals with names either, such as “*not* appears”. They receive lists of numbers, and nobody assigns them in advance a task such as “at least one”.

## Takeaways

- A unit multiplies each input by its weight, adds up and switches on only if it passes the threshold. Being equal is not enough.
- Different weights can produce the same table. Check the rows, not the numbers.
- No single unit does “one or the other, but not both” with those two inputs: its four conditions contradict each other.
- Two layers with a threshold in the middle can do it, and in more than one way.

> **Source:** the two-layer network, the role of what goes between the layers and the curves adapt [Dive into Deep Learning, §4.1.2 and §4.1.4](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, units with a threshold instead of a cut, and our own examples. The link between the curve and the adjustment, and the fact that weights are learned, also rely on [Speech and Language Processing, introduction to chapter 6, §6.1 and §6.2](https://web.stanford.edu/~jurafsky/slp3/). Link only.
