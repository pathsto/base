---
original: ea02855944a8
---
# What a change moves and what weights say

The rule of looking only backwards lets you predict something before doing any calculation: which results a change can reach.

## Changing the last one

In `the cat sleeps`, we change `sleeps` to a token with the vector (0, 1). Only the third result has that vector in its calculation:

| Result | With (1, 1) at the end | With (0, 1) at the end |
| --- | --- | --- |
| 1 | (0, 1) | (0, 1) |
| 2 | (0.667, 0.333) | (0.667, 0.333) |
| 3 | (0.75, 0.75) | (0.2, 0.8) |

The first two **never** move, whatever the new vector is. There is no need to try others: that number does not go into their calculations.

## Changing the first one

The first token goes into all three calculations, so a change there **can** move all three results. “Can” is not “will”. To know what happens in one case you have to calculate.

A change arrives by two routes:

- **Through the weight.** The new vector gives another score, and the shares are different.
- **Through the average.** Even if the weight stays the same, what is averaged is another vector.

If you look at only one route, you may announce that nothing changed when something did.

## What a weight says

In the calculation for `sleeps`, `cat` weighs 0.25. It means that a quarter of the average comes from the vector of `cat`. Nothing more.

**A weight does not say how much it contributed.** A token with the vector (0, 0) can weigh 0.5 and add nothing: half of (0, 0) is (0, 0).

**A weight does not say why the model answered something.** After this average there are more calculations, and in a large model there are many attentions. In 2019, one group tested models that work with text: often, the weights did not agree with other ways of measuring which word mattered, and very different weights led to equivalent predictions. Another group replied that it depends on what you call an explanation, and proposed other tests. With either position, looking at the weights is not enough.

**Which test says more.** Change the word, leave the rest the same and run it again. If the output changes, that word had an influence in that case. Compare the probabilities, or always choose the most likely one: if there is a draw, the output can change by itself.

## Decide before trying

Someone changes the first token of a three-token sentence and sees that the second result stayed the same, to the last decimal. They say: “then the second token does not look at the first”. Would you believe them? Write what else could have happened and which numbers you would ask them for. Keep your decision for the practice.

## To take with you

- Attention compares, shares out weights that add up to 1 and averages vectors.
- A score of 0 or below also gets some weight.
- In models that write one token at a time, each result uses its own token and the earlier ones. Changing one never moves the results before it; it can move the others.
- A weight says what part of the average comes from each vector. To know whether a word influenced the output, change it and compare.

> **Source:** that a large weight can contribute zero adapts [Dive into Deep Learning, §10.1.3](https://d2l.ai/chapter_attention/queries-keys-values.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The two positions from 2019 summarize [Attention is not Explanation](https://aclanthology.org/N19-1357/), by Sarthak Jain and Byron C. Wallace, and [Attention is not not Explanation](https://aclanthology.org/D19-1002/), by Sarah Wiegreffe and Yuval Pinter, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words and our own examples.
