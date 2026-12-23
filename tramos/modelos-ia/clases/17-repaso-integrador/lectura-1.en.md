---
original: 5f892699d560
---
# Which calculation do you need?

In the other classes you knew which tool to use: it was the one in the title. Here nobody tells you. You get an odd output and have to decide what to look at first.

It helps to start from the question and not from the tool:

| What you want to know | What to look at | Classes |
| --- | --- | --- |
| What the model received | The tokens, the ones that are not in its vocabulary and what was left in the window | 2, 8, 13 and 14 |
| Where each probability came from | The table of pairs, or the attention weights, the places and the scores | 1, 3, 7 and 9 to 12 |
| How it chose | The most likely one or a draw, and with what temperature | 4 and 7 |
| How wrong it is | The surprise, in training and in what it did not see | 5, 6 and 8 |
| Whether what it says is true | A source from outside | 15 |
| Whether it is enough to prefer it | A simple baseline, the repeated cases and the draws | 16 |

The calculation in one row does not answer the question in another. A probability of 0.9 does not say that the sentence is true. A good average does not say what got into the window today.

## The model for this class

Fictional case. At an aquarium, the kitchen writes animals on a board. The **last animal written down** is the one that eats now. A small model receives the note and calculates which food comes next: the octopus eats crab and the seal, fish.

I chose the numbers by hand, as if the model were already trained. Each word is a token; it is a simplification. Throughout the class, numbers are rounded to 3 decimal places at the end of each calculation.

| Token | Key | Value |
| --- | --- | --- |
| `octopus` | 3 | (4, 0) |
| `seal` | 3 | (0, 4) |
| `menu` | 1 | (0, 0) |

A number is added to the key according to the **place** in the note: 0 in the first, 1 in the second and 2 in the third.

It is shorter than the model in class 12. The query of `menu`, which always goes last, is 1, so the comparison is the key with its place. It does not add `menu`’s own vector and has no layer of units either, and it only calculates scores for three outputs.

## A complete prediction

The note is `octopus seal menu`.

| Place | Token | Comparison | Power of 2 | Weight |
| --- | --- | --- | --- | --- |
| 1 | `octopus` | 3 + 0 = 3 | 8 | 8/32 = 0.25 |
| 2 | `seal` | 3 + 1 = 4 | 16 | 16/32 = 0.5 |
| 3 | `menu` | 1 + 2 = 3 | 8 | 8/32 = 0.25 |

Each value is multiplied by its weight and they are added: 0.25 × (4, 0) + 0.5 × (0, 4) + 0.25 × (0, 0) = **(1, 2)**.

For each output you multiply position by position, add, and share out with powers of 2:

| Output | Its row | Score | Power of 2 | Probability |
| --- | --- | --- | --- | --- |
| `crab` | (2, −1) | 2 − 2 = 0 | 1 | 0.1 |
| `fish` | (−1, 2) | −1 + 4 = 3 | 8 | 0.8 |
| `<end>` | (0, 0) | 0 | 1 | 0.1 |

If the most likely one is always chosen, `fish` comes out. If you draw, `crab` comes out 1 time in 10, and the model’s calculations are still right. **The same mistake can come from two different points in the chain.** That is what the next reading is about.

> **Source:** the path from tokens and places to scores and choice is adapted, in our own words, from [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin, §§7.1 and 7.4 to 7.6 (draft of August 19, 2026; no open license: link only). The aquarium, the numbers and the tables are our own.
