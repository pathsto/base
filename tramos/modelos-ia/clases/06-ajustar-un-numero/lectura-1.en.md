---
original: 69787757d81e
---
# A bit more, a bit less

Fictional case. A program read a short text and wrote down which word came after “feels”. Here each word is a token, the piece of text a model works with. This is a simplification: large models also use pieces of words.

```python
counts = {"feels": {"cold": 2, "hot": 1}}
```

It is a dictionary inside another one. The outer key is the current word and the inner one, the word that followed. `counts["feels"]["cold"]` is 2.

By counting and dividing, the proportion of “cold” is 2 out of 3: 0.667 with three decimals. Today you will get close to that number **without calculating the proportion**, by correcting any starting number according to how wrong it is. In such a small table there is no need to. In a large model there is no count that gives each number, and they are adjusted little by little.

## One number and its error

Today’s model has a single number, **p**: the probability it gives to “cold” after “feels”. “Hot” gets what is left up to 1, that is, **1 − p**.

The error is measured with the **surprise**: how many times 1 has to be halved to reach the probability the model gave to what actually came next. 1/2 gets 1 and 1/4 gets 2. It is measured in **bits**. In between there are values with decimals, which are looked up in a table. This is the piece you need, with three decimals:

| Probability | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Surprise | 3.322 | 2.322 | 1.737 | 1.322 | 1.000 | 0.737 | 0.515 | 0.322 | 0.152 |

In other texts, the measure that training tries to lower is called *loss*, and this one in particular, *cross-entropy*.

## The average surprise of a row

With p = 0.6, the two “cold” cases give 0.737 each. The “hot” one is looked up at 1 − 0.6 = 0.4 and gives 1.322. You add up the three cases and divide by 3:

(2 × 0.737 + 1 × 1.322) ÷ 3 = 2.796 ÷ 3 = **0.932**

The most common mistake is looking up all three cases at 0.6. Each case is looked up at the probability that **what came next** had.

## The nudge

The **step** is how much p moves each time. You measure the average surprise at p and at its two neighbors, p − step and p + step. If a neighbor gives less, p goes there. That is a **move**. Let’s start at 0.5 with step 0.1:

| Move | p | Lower down | Where it is | Higher up | Decision |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.5 | 0.4 gives 1.127 | 1.000 | 0.6 gives 0.932 | go to 0.6 |
| 2 | 0.6 | 0.5 gives 1.000 | 0.932 | 0.7 gives 0.922 | go to 0.7 |
| — | 0.7 | 0.6 gives 0.932 | 0.922 | 0.8 gives 0.989 | stay |

In two moves p reached 0.7. Nobody told it that the proportion was 0.667.

**A shortcut.** From the second move on, the neighbor behind is the place you come from. You have already measured it and you know it gives more. Measuring the one ahead is enough.

## Why it does not keep going up

Raising p improves the two “cold” cases and worsens the “hot” one. At first the two win. From 0.7 to 0.8, each “cold” drops from 0.515 to 0.322, but “hot” rises from 1.737 to 2.322. What is gained in two cases, 0.386, is less than what is lost in one, 0.585. Each case pulls its own way and p stays where they balance.

The steps are explained in our own words from [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), by Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a single number, trying each side instead of calculating the direction, a different measure of the error, our own example and tables.
