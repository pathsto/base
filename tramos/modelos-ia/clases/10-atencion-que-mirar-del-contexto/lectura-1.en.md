---
original: 7031e879159c
---
# Compare, share out and average

A model that counts pairs looks at a single word to predict the next one. Using everything that came before takes another calculation: one that brings several words together into a summary of the same size, whether there are three or a thousand. That calculation is **attention**.

In this class each word is a token. That is a simplification: the models you use every day split text into pieces.

## The data

Each token arrives as a **vector**: a list of numbers. Here there are two numbers per token, invented so that you can do the calculations by hand. In a model there are many more, and they come from the examples. In this class decimals are written with a point, as in Python: the comma separates the numbers of a vector.

| Place | Token | Vector |
| --- | --- | --- |
| 1 | `the` | (0, 1) |
| 2 | `cat` | (1, 0) |
| 3 | `sleeps` | (1, 1) |

We are going to calculate the result for `sleeps`, the third one.

## Step 1: compare

`sleeps` is compared with each earlier token and with itself. The calculation is always the same: **multiply position by position and add up**. What you get is a **score**.

- With `the`: 1 × 0 + 1 × 1 = 1
- With `cat`: 1 × 1 + 1 × 0 = 1
- With itself: 1 × 1 + 1 × 1 = 2

The calculation is called the **dot product**. The score goes up when both vectors have large numbers with the same sign in the same position; with opposite signs, it goes down. If you have already measured how alike two words are, it is the first step of that calculation. Here you do not divide by the lengths, and that is why the score also depends on the size of the numbers.

## Step 2: share out

The scores become **weights** that add up to 1. It is the calculation a model uses to go from scores to probabilities: raise 2 to each score and divide by the total. For example, scores 0, 1 and 2 give 1, 2 and 4, which divided by 7 are 0.143, 0.286 and 0.571.

With the scores of `sleeps`:

| Compared with | Score | Power of 2 | Weight |
| --- | --- | --- | --- |
| `the` | 1 | 2 | 2/8 = 0.25 |
| `cat` | 1 | 2 | 2/8 = 0.25 |
| `sleeps` | 2 | 4 | 4/8 = 0.5 |

**A score of 0 is not a weight of 0.** Raising 2 to 0 gives 1, and that token gets a share. The same goes for a negative score: raising 2 to −1 gives 0.5.

## Step 3: average

Multiply each vector by its weight and add up the first numbers and the second numbers separately:

- First number: 0.25 × 0 + 0.25 × 1 + 0.5 × 1 = 0.75
- Second number: 0.25 × 1 + 0.25 × 0 + 0.5 × 1 = 0.75

The result for `sleeps` is (0.75, 0.75). It has two numbers, like the vectors at the start, but now it carries something from each token. The model keeps calculating with that vector until it reaches the probabilities of what comes next.

Nobody marked by hand which word matters: the weights come from the vectors, through multiplications, additions, powers and divisions.

## What changes in a model

- **The base and the scale.** They usually take powers of *e*, a number close to 2.718, and first divide every score by a fixed number, which depends on the length of the vectors. The weights come out different, but the steps are the same.
- **The three roles.** Here the same vector of a token is used to compare, to be compared with and to go into the average. Models separate those roles and adjust numbers for each one. That comes later in the stage.

Throughout the class you round to 3 decimals. If your last one is one more or one less, that is fine.

> **Source:** comparing with the product, dividing by a fixed number and averaging with weights adapt [Dive into Deep Learning, §10.1.1](https://d2l.ai/chapter_attention/queries-keys-values.html) and [§10.2.1](https://d2l.ai/chapter_attention/attention-scoring.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, base 2, a single vector per token and our own example.
