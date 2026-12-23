---
original: 8944746a6814
---
# A word, a list of counts

Fictional case. A program receives these four notes and has to say which words are used in a similar way. It has no dictionary: it can only count.

```text
the cat follows the ball
the dog follows the ball
the cat sleeps
the dog runs fast
```

In this class each word is a token, the piece of text a model works with. This is a simplification: large models also use pieces of words.

The idea is to write down, for each word, which others appear nearby. If two words have similar records, they are used in similar places.

## What counts as near

This has to be fixed before counting. We use a **window**: how many places we look at on each side. It is not the context window of a large model, which is how much text it can look at in one go. With a window of 2, the **neighbors** of a word are the ones one or two places away, to the left or to the right.

Three rules complete the definition:

- **The sentence is the limit.** The last word of a note is not a neighbor of the first word of the next one.
- **At the edges there are fewer neighbors.** Nothing is added as filler.
- **The word’s own place is not counted.** If the same word appears again inside the window, that other one is.

## A worked case: `cat`

It appears twice. These are its neighbors with a window of 2:

| Note | On the left | On the right |
| --- | --- | --- |
| `the cat follows the ball` | `the` | `follows`, `the` |
| `the cat sleeps` | `the` | `sleeps` |

In the first one, `ball` is left out: it is three places away. In total, `the` appears 3 times, `follows` 1 and `sleeps` 1.

## From counts to a vector

To compare words, the counts always have to be in the same order. We choose one **column** for each word in the text, in the order in which they appeared, and write 0 where there was none:

| | the | cat | follows | ball | dog | sleeps | runs | fast |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `cat` | 3 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| `dog` | 3 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| `ball` | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

Each row is a **vector**: a list of numbers in which each position has a fixed meaning. The one for `cat` is `[3, 0, 1, 0, 0, 1, 0, 0]`. Its first number is always “how many times `the` was near”.

Two checks help you find counting mistakes:

- **The sum.** The numbers for `cat` add up to 5, the same as the neighbors in the table above: 3 in one note and 2 in the other.
- **There and back.** If `cat` has `follows` 1 time, `follows` has to have `cat` 1 time. Being near works in both directions.

## What the vector does not keep

The row for `cat` does not tell you whether `the` came before or after, or how far away it was. Nor which note each count came from. This vector summarizes the places where the word was used. It is not a definition.

## Complete the reason

Repeat the count for `cat` with a window of 1. Copy the table and fill in the gaps.

| Window | the | follows | sleeps | Sum |
| --- | --- | --- | --- | --- |
| 2 | 3 | 1 | 1 | 5 |
| 1 | ____ | 1 | 1 | ____ |

- With a window of 1, one count of `the` is lost because ____.

That a word can be represented by the counts of its neighbors in a window is explained in our own words from Dan Jurafsky and James H. Martin, [Speech and Language Processing, chapter 5, sections 5.2 and 5.3](https://web.stanford.edu/~jurafsky/slp3/5.pdf). Link only. The notes and the calculations are our own.
