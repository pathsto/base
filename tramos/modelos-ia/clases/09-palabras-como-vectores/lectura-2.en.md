---
original: 577235179c3c
---
# Measuring similarity, step by step

You already have a list of numbers per word. What is missing is a number that says how similar two lists are. It is built in three steps: multiply and add, take the lengths and divide.

Fictional case, with invented counts and only three columns:

| | cup | spoon | key |
| --- | --- | --- | --- |
| `tea` | 2 | 1 | 0 |
| `coffee` | 4 | 2 | 0 |
| `padlock` | 0 | 1 | 3 |

## Step 1: multiply position by position and add

`tea` and `padlock`: 2 × 0 + 1 × 1 + 0 × 3 = 1.

`tea` and `coffee`: 2 × 4 + 1 × 2 + 0 × 0 = 10.

The result is called the **product** (*dot product*). It adds a lot when both words have high counts in the same columns. A column with 0 in either of the two contributes nothing.

This alone is not enough. `coffee` and `padlock` gives 4 × 0 + 2 × 1 + 0 × 3 = 2, twice as much as `tea` and `padlock`. But `coffee` has the same proportions as `tea`: two cups for each spoon. The difference is that it appeared more.

## Step 2: the length of each vector

To take out of the way how much each word appeared, you divide by the **length** of the vector: each number times itself, add them up, and take the square root of the total.

The **square root** of a number is the positive number that, multiplied by itself, gives that number. The one for 9 is 3, because 3 × 3 = 9. The one for 5 is between 2 and 3: about 2.2361. In Python:

```python
import math
print(math.sqrt(9))
print(round(math.sqrt(5), 4))
```

It shows `3.0` and `2.2361`. `import math` brings in the mathematics functions and `round(..., 4)` leaves four decimals.

| | Each number times itself | Sum | Length |
| --- | --- | --- | --- |
| `tea` | 4 + 1 + 0 | 5 | 2.2361 |
| `coffee` | 16 + 4 + 0 | 20 | 4.4721 |
| `padlock` | 0 + 1 + 9 | 10 | 3.1623 |

It is not Python’s `len`: `len` counts positions and would give 3 for all three.

## Step 3: divide

The **similarity** is the product divided by the two lengths multiplied together. In other texts it is called **cosine similarity**.

- `tea` and `coffee`: 10 / (2.2361 × 4.4721) = 1.00.
- `tea` and `padlock`: 1 / (2.2361 × 3.1623) = 0.14.
- `coffee` and `padlock`: 2 / (4.4721 × 3.1623) = 0.14.

Now `tea` and `coffee` have the same similarity to `padlock`. The lengths go with four decimals and the result with two. A difference in the last one is fine.

With counts, which are never negative, the similarity goes from 0 to 1:

- **1**: the same proportions in every column, even if one word has higher counts.
- **0**: no column in common.

## The vector that is all zeros

The note `silence` has a single word. There are no neighbors, its vector is all 0 and so is its length. You cannot divide by 0: Python stops with `ZeroDivisionError`.

It is not a good idea to write 0 instead. A 0 says “I compared them and they share no neighbors”. Here there was nothing to compare. Our program returns `None`, the value Python uses for “there is no data”.

## Complete the calculation

Go back to `cat` and `dog`, with the eight columns from the previous reading:

```text
cat  [3, 0, 1, 0, 0, 1, 0, 0]
dog  [3, 0, 1, 0, 0, 0, 1, 1]
```

- Product: 3 × 3 + 1 × 1 = ____. The other columns give 0 because ____.
- Length of `cat`: root of 11, about 3.3166. Length of `dog`: root of ____, about 3.4641.
- Similarity: ____ / (3.3166 × 3.4641) = 0.87.

The formula, and why the product alone favors frequent words, are explained in our own words from Jurafsky and Martin, [Speech and Language Processing, chapter 5, section 5.4](https://web.stanford.edu/~jurafsky/slp3/5.pdf). Link only. The calculations are our own.
