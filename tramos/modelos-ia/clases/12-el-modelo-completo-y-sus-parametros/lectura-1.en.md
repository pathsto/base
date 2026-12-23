---
original: ad437444afc5
---
# Three roles for one word

You are going to follow one token, from start to finish, through a very small model that is already built. In this class each word is a token. That is a simplification: the models you use every day split text into pieces.

The model receives `tea bread first` and calculates a probability for each token that could follow. I chose the numbers by hand so that it would answer which of the two items came first. A real model adjusts them with examples.

Three ideas, in case you come straight to this class:

- **Table of pairs:** it predicts from the last word alone. After `first` it always gives the same, no matter what came before.
- **Attention:** it compares the last token with every token in the text, itself included. The comparisons are turned into weights that add up to 1, and those weights are used to average.
- **Comparing two vectors:** multiply position by position and add. (1, 2) with (3, 1) gives 1 × 3 + 2 × 1 = 5.

## The vector and the position

Each token in the vocabulary has its **vector**, a list of two numbers. Each place in the text has another one. They are added.

| Place | Token | Its vector | Position | Sum |
| --- | --- | --- | --- | --- |
| 1 | `tea` | (2, 0) | (0, −1) | (2, −1) |
| 2 | `bread` | (−1, 0) | (0, 1) | (−1, 1) |
| 3 | `first` | (0, 1) | (0, 0) | (0, 1) |

The first number is there to tell the items apart. The place comes in through the second. In a trained model nobody hands out the roles this neatly.

## Passing a vector through a table

From each sum you get other vectors with a table of two rows. **Multiply the first row by the first number, the second row by the second, and add them.**

There are three tables, and each one gives a different role:

- **Query:** what the token being followed looks for. It is compared with the keys.
- **Key:** what each token in the text is compared by.
- **Value:** what each token contributes to the average, once it has its weight.

| | Query | Key | Value |
| --- | --- | --- | --- |
| Row 1 | (0, 1) | (0, 1) | (3, 0) |
| Row 2 | (−1, 0) | (1, 0) | (0, 0) |

The key of `tea`, which comes in as (2, −1), is 2 × (0, 1) + (−1) × (1, 0) = **(−1, 2)**.

## From comparisons to weights

The query of `first` is 0 × (0, 1) + 1 × (−1, 0) = (−1, 0).

| Token | Key | Comparison | Power of 2 | Weight |
| --- | --- | --- | --- | --- |
| `tea` | (−1, 2) | (−1) × (−1) + 0 × 2 = 1 | 2 | 2/3 = 0.667 |
| `bread` | (1, −1) | −1 | 0.5 | 1/6 = 0.167 |
| `first` | (1, 0) | −1 | 0.5 | 1/6 = 0.167 |

To get positive weights that add up to 1, raise 2 to each comparison and divide by the total, 3. Raising 2 to −1 is halving 1: 0.5. In this class you round to 3 decimals, and a difference of 1 in the last one is fine.

`tea` weighs more because it is in place 1. The first number of its key holds the −1 from the position, and that is what this query looks at.

## Why key and value are separate

The key of `tea` starts with −1, which came from the **place**. Its value is 2 × (3, 0) + (−1) × (0, 0) = (6, 0), which came from the **item**. What helps to choose it is not what needs to be taken from it. If you used the key as the value too, the place would end up in the first number of the average and the item in the second. The units in this model expect the item in the first, and with `tea bread first`, `bread` would win.

Other units could fix that, so having two tables is not the only way out. What it allows is choosing by one thing and taking another, and adjusting each table without touching the other.

> **Sources:** query, key and value as a lookup that returns a weighted average adapt [Dive into Deep Learning, §10.1](https://d2l.ai/chapter_attention/queries-keys-values.html), and the position added to the vector, [§10.4.2](https://d2l.ai/chapter_attention/positional-information.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, base 2, our own tables and example. The three roles were checked against [Speech and Language Processing, §7.1.1](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only.
