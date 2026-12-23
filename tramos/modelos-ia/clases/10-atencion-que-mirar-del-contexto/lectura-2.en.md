---
original: 63b629c6ca9c
---
# Only backwards

`sleeps` was compared with all of them because it is the last one. What about `cat`, which is in the middle? It is compared with `the` and with itself. Not with `sleeps`.

## The rule

Each token is compared with itself and with the earlier ones, never with the ones that follow:

| Result for | looks at `the` | looks at `cat` | looks at `sleeps` |
| --- | --- | --- | --- |
| `the` | yes | no | no |
| `cat` | yes | yes | no |
| `sleeps` | yes | yes | yes |

This is the rule in models that write one token at a time. In other texts it is called a **causal mask**. There are others, made for other tasks, that look both ways.

## Why

**When writing, what follows does not exist.** When the model has to choose what goes after `cat`, there is no `sleeps` yet to compare with.

**When training it does exist, and that is the problem.** The model receives the whole text and practices at every place: with the result for `cat` it has to predict `sleeps`. If that result was calculated by looking at `sleeps`, it carries the answer inside.

You can see it with numbers. Let us break the rule and allow `cat` to look at `sleeps` too. Then let us change the last token to `the`, which has the vector (0, 1):

| Text | Result for `cat`, without the rule | Result for `cat`, with the rule |
| --- | --- | --- |
| `the cat sleeps` | (0.8, 0.6) | the same in both texts |
| `the cat the` | (0.5, 0.5) | the same in both texts |

Without the rule, the result for `cat` depends on what comes later. Reading it is enough to know which of the two texts it is. A model trained this way could get it right by copying, and it would fail when writing, when there is nothing ahead to copy.

The scores with what follows are left out **before** sharing out. That way, the weights of the ones that remain still add up to 1.

## The result for cat: fill it in

Copy this on paper and fill it in. The vectors are `the` (0, 1) and `cat` (1, 0).

- The scores for `cat` are ____ with `the` and ____ with itself.
- The powers are ____ and ____, and the total, ____.
- The weights are ____ and ____.
- The result for `cat` is (____, ____).
- `sleeps` does not appear in the calculation because ____.

Keep your answers for the check.

## The first one

`the` has nothing before it. It is compared only with itself, its weight is 1 and its result is its own vector, (0, 1). That happens with the first token of any text in this calculation, whatever its score is: a number divided by itself gives 1.

> **Source:** the rule of looking only up to your own place adapts [Dive into Deep Learning, §10.2.2](https://d2l.ai/chapter_attention/attention-scoring.html), by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own example. That some models look both ways is explained in our own words from [Speech and Language Processing, §7.1.1](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only.
