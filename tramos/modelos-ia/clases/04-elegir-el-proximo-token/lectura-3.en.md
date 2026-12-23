---
original: 698f6799276a
---
# Temperature: more even or more concentrated

**Temperature** is a number that changes the proportions **before** drawing. With a low temperature, the draw concentrates on what was already more likely. With a high one, it evens out. With temperature 1 everything stays the same.

Today we use two, because they can be done with an ordinary calculator:

| Temperature | What is done to each proportion | Effect |
| --- | --- | --- |
| 1/2 | square it: multiply it by itself | concentrates |
| 2 | take its square root | evens out |

Watch the crossover: the square is temperature **1/2**, not 2.

## A solved example

A row has two options, with 0.8 and 0.2. We round to 3 decimals.

**Temperature 1/2.** The squares are 0.64 and 0.04. They add up to 0.68, so they are no longer proportions. **You have to divide again** by that sum: 0.64 / 0.68 = 0.941 and 0.04 / 0.68 = 0.059.

**Temperature 2.** The roots are 0.894 and 0.447. They add up to 1.341. After dividing you get 0.667 and 0.333.

| Option | T 1/2 | T 1 | T 2 |
| --- | --- | --- | --- |
| the first | 0.941 | 0.8 | 0.667 |
| the second | 0.059 | 0.2 | 0.333 |

If a calculation differs only in the last decimal, that is fine: it depends on when you rounded.

## Complete the other half

The `the` row has 0.5, 0.3 and 0.2. With temperature 1/2, the squares are 0.25, 0.09 and 0.04. They add up to 0.38 and you get 0.658, 0.237 and 0.105.

Do the one for temperature 2 on your sheet. The roots are 0.707, 0.548 and ____. They add up to ____. You get ____, ____ and ____. Then decide what comes out with the number 0.45 at each of the three temperatures. Keep everything for the check.

## What does not change

- **The order.** If one option was more likely than another, it still is. That is why the rule of always choosing the most likely one writes the same thing at any of these temperatures.
- **Ties.** Two options with 0.5 stay at 0.5.
- **What never appeared.** `wets` is not in the `the` row: it is worth 0. The square and the root of 0 are 0.

## Low temperature does not mean more true

Temperature does not look anything up about the world. It only looks at the proportions in the row. If what is repeated most in the text is true, lowering it makes that come out more often. If it is false, the same happens: the false thing comes out more often.

Jurafsky and Martin say that people tend to rate texts made with the most likely options as more accurate, and also more boring. That describes many texts taken together. It does not guarantee that one answer is true.

## In Python

`**` raises to a power. `9 ** 2` gives `81` and `9 ** 0.5` gives `3.0`: raising to 0.5 is taking the square root. In the practice you will see `part ** (1 / temperature)`. With temperature 0.5, `1 / 0.5` is 2 and you get the square. With temperature 2, `1 / 2` is 0.5 and you get the root.

Class 7 returns to temperature with **scores**, the numbers a model has before it gets to the proportions.

## To take with you

- The model gives proportions. The rule that chooses is another piece and can be changed on its own.
- Always choosing the most likely one can keep going round in circles. Set a length limit.
- The seed repeats the numbers in the draw. It does not make the answer better.
- Temperature 1/2: square and divide again. Temperature 2: root and divide again. Neither knows what is true.

Temperature and what is said about how texts are rated come, in our own words, from Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §7.6.3. There the scores are divided by the temperature; for 1/2 and 2 this gives the same as the square and the root. Link only. The examples are our own.
