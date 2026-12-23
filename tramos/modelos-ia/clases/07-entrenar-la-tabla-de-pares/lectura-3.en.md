---
original: 31ee001c01c2
---
# Training the table without counting

Counting the pairs in a text and dividing gives a table of probabilities. Now you will reach a very similar one without counting how many times each token follows: by adjusting scores little by little.

## What it is measured with

The **surprise** of what came next is how many times you have to halve 1 to reach the probability the model gave it. It is measured in bits. With 1/2 it is 1 and with 1/4 it is 2. The more likely the model thought the thing that happened was, the less surprise. The average over all the pairs in the text is the measure of the error. In other texts it appears as *loss* or *cross-entropy*.

## One nudge by hand

A row has two options, `sun` and `sea`, both with score 0. In the text, that word was followed by `sun` twice and by `sea` once. Each nudge is 1 point.

| Probability | 4/5 | 2/3 | 1/2 | 1/3 | 1/5 |
| --- | --- | --- | --- | --- | --- |
| Surprise | 0.322 | 0.585 | 1.000 | 1.585 | 2.322 |

First you try the score of `sun`:

| Scores (`sun`, `sea`) | Probabilities | Average surprise |
| --- | --- | --- |
| as it is: 0, 0 | 1/2, 1/2 | (1 + 1 + 1) / 3 = 1.000 |
| more: 1, 0 | 2/3, 1/3 | (0.585 + 0.585 + 1.585) / 3 = 0.918 |
| less: −1, 0 | 1/3, 2/3 | (1.585 + 1.585 + 0.585) / 3 = 1.252 |

“More” wins, so `sun` stays at 1. Then it is the turn of `sea`, with `sun` already at 1:

| Scores (`sun`, `sea`) | Probabilities | Average surprise |
| --- | --- | --- |
| as it is: 1, 0 | 2/3, 1/3 | 0.918 |
| more: 1, 1 | 1/2, 1/2 | 1.000 |
| less: 1, −1 | 4/5, 1/5 | (0.322 + 0.322 + 2.322) / 3 = 0.989 |

Neither lowers the surprise: `sea` stays at 0. The row ended at 2/3 and 1/3, the same as counting. Here it came out exact because the difference needed was 1 point. With other counts, a step of 1 stops nearby and a smaller one gets closer.

## The whole table

The program in the practice does that with every score of every row. One full round through the table is a **pass**. This is the central part:

```python
original = scores[current][following]
now = surprise(scores, pairs)
scores[current][following] = original + step
more = surprise(scores, pairs)
scores[current][following] = original - step
less = surprise(scores, pairs)
if more < now:
    scores[current][following] = original + step
elif less < now:
    scores[current][following] = original - step
else:
    scores[current][following] = original
```

`scores` is a dictionary of dictionaries. `scores["the"]` is the row for `the`, and `scores["the"]["cat"]` is the score of `cat` in that row. The program does not store anywhere how many times a pair appeared. It only looks at whether the surprise goes down.

## Two cases that counting solves differently

**A pair that never appeared.** When counting, its probability is exactly 0. When training, lowering its score leaves more room for the ones that did appear, and the surprise goes down a little. In the next pass it happens again. In the exact calculation, the score keeps going down and the probability gets close to 0, but does not reach it: no power of 2 is worth 0. If you round, the screen shows `0.0`.

**A row with no pairs.** If a token never has another one after it, like the one that marks the end of the text, moving its scores does not change any surprise. It is not trained and stays as it started. With every score at 0, it gives equal shares. It did not learn that from any example.

## Decide before trying

Two people train on the same text. One starts with every score at 0 and the other with every score at 5. What will be the same and what will not? Write down what you would look at to know whether they learned the same thing. Keep your decision for the practice.

## To take with you

- Raise 2 to each score and divide by the total: you always get positive probabilities that add up to 1.
- Only the differences within a row matter. Compare probabilities, not scores.
- Dividing the scores by the temperature gives the same as raising the proportions to a power and dividing again.
- Training is repeating nudges that lower the surprise. What was never seen gets close to 0, and a row with no examples does not learn.

> **Source:** surprise in bits and its relation to *cross-entropy* rely on [Dive into Deep Learning, §3.1.2.3](https://d2l.ai/chapter_linear-classification/softmax-regression.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The text uses derivatives to know which way to move each score; here you try both sides. The method, the program and the examples are our own.
