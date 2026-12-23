---
original: 04bd08a8e4a4
---
# More context and a small amount

The **context** is what the program looks at before predicting. So far it was one word. With the same four notes from the stop, let’s try two.

Before the first word there is nothing, so we put several `<end>`, as if another note had just finished. That way the beginning can be predicted too, and every context length predicts the same tokens.

| One-word context | Followed by | Two-word context | Followed by |
| --- | --- | --- | --- |
| `the` | `train` 3, `bus` 1 | `<end> the` | `train` 3, `bus` 1 |
| `leaves` | `late` 1, `full` 1 | `train leaves` | `late` 1, `full` 1 |
| `arrives` | `late` 1, `today` 1 | `train arrives` | `late` 1 |
| | | `bus arrives` | `today` 1 |

With two words, the row for `arrives` was split. Each new row has a single count and a single follower: it is a memory of one note. And the context `bus leaves` has no row, because it never appeared.

## The problem of zero

`the bus leaves late` arrives. With one word, `leaves` never came after `bus`: probability 0. No number of halvings reaches 0, so the surprise has no value. With two words, `bus leaves` does not even have a row.

The way out is to add a small amount, the **extra**, to the count of **every** word in the vocabulary, whether it has appeared or not. It is called *add-k smoothing*. With a vocabulary of 10 and an extra of 0.1:

```text
probability = (count + 0.1) / (row total + 0.1 × 10)
```

0.1 is added ten times, once per word. That is why the total grows by 1.

| Row `the`, total 4 | Count | Probability |
| --- | --- | --- |
| `train` | 3 | 3.1 / 5 = 0.62 |
| `bus` | 1 | 1.1 / 5 = 0.22 |
| each of the other 8 | 0 | 0.1 / 5 = 0.02 |

The row adds up to 0.62 + 0.22 + 8 × 0.02 = 1.

What about `bus leaves`, which has no row? All the counts are 0 and so is the total: 0.1 / 1 = 0.1 for each of the 10. It also adds up to 1. It is an **even split**: the program does not prefer anything.

## How much to add

The extra is also chosen before measuring. With 1 instead of 0.1, `train` becomes 4/14, about 0.29. The real count said 0.75. In a table with few counts, adding 1 weighs more than what was counted.

## Complete the reason

This is the note `the bus leaves late`, with an extra of 0.1. Copy it and fill in the gaps.

| Next | One word | Surprise | Two words | Surprise |
| --- | --- | --- | --- | --- |
| `the` | 4.1 / 5 | 0.29 | 4.1 / 5 | 0.29 |
| `bus` | 1.1 / 5 | 2.18 | 1.1 / 5 | 2.18 |
| `leaves` | 0.1 / 2 | 4.32 | 0.1 / 2 | 4.32 |
| `late` | ____ / 3 | 1.45 | ____ / ____ | 3.32 |
| `<end>` | 2.1 / 3 | 0.51 | 1.1 / 2 | 0.86 |
| Average | | 1.75 | | 2.20 |

- With two words, `late` costs more because ____.
- On this note, the context of ____ did better.

The surprises and the averages are rounded to two decimals. A difference in the last one is fine.

Adding an amount to each count, and the fact that adding 1 takes too much away from what was counted, is explained in our own words from Dan Jurafsky and James H. Martin, [Speech and Language Processing, chapter 3, section 3.6](https://web.stanford.edu/~jurafsky/slp3/3.pdf). Link only. The tables and the calculations are our own.
