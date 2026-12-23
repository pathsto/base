---
original: 4d4897d84919
---
# What a high similarity says

In the notes from the first reading, `cat` and `dog` have a similarity of 0.87 and are never in the same note. `follows` and `ball` are together in two and have 0.60. Similarity does not measure whether two words appear together. It measures whether they have **the same neighbors**.

## Opposites end up close too

Fictional case, with invented counts from the notices at a station:

| | train | bus | early | platform |
| --- | --- | --- | --- | --- |
| `arrives` | 6 | 5 | 3 | 2 |
| `leaves` | 5 | 6 | 3 | 2 |
| `departs` | 1 | 0 | 0 | 1 |

`arrives` and `leaves` mean the opposite. Their similarity is 0.99. `leaves` and `departs` mean the same here. Their similarity is 0.58.

There is no mistake in the calculation. The train arrives early and the train leaves early: where one word fits, so does the other. The program sees those places, and nothing in them says that one action undoes the other. `departs` was used little, and never near `bus` or `early`.

It happens with large texts too. A paper from 2016 puts it this way: these models return synonyms and opposites together, and cannot tell them apart well enough. It is not that opposites always end up closer than synonyms. Both can end up close, and the number alone does not say which is which.

## Three things that move the number

**Words that are everywhere.** The product of `cat` and `dog` is 10, and 9 come from the `the` column. Without that column, the similarity drops from 0.87 to 0.41. Before believing a number, look at which columns make it up.

**Few appearances.** With a single note per word it is easy to reach 1.00, and one more note can change everything. Next to the similarity goes how many times each one appeared.

**The window.** It is your decision. In large texts, short windows tend to bring closer words that take the same place in the sentence; long ones, words on the same topic. In a small text it may not show.

## Where the vectors are in a large model

Large language models also use one vector per token. They do not fill it by counting: they start with arbitrary numbers and adjust them during training, as you will see in class 12. Those vectors are called *embeddings*. Their numbers can be negative, and then the similarity can go below 0, down to −1. A negative number does not mean that two words are opposites either: it is about the numbers in the vectors, not about meaning.

Counting by hand is useful for seeing where closeness comes from. Two vectors being close says that those words are used in a similar way in that text. It does not say that they mean the same.

## Decide before going on

Fictional case, with invented numbers. A bank’s help program reads requests. If it has no answer for a word, it replaces it with the closest one and replies. Someone writes: “I want to activate notifications”.

| Word | Similarity to `activate` | Appearances |
| --- | --- | --- |
| `deactivate` | 0.95 | 210 |
| `enable` | 0.71 | 40 |

Would you let it make the replacement? Does raising the accepted minimum to 0.90 fix it? What check would you add? Keep your decision for the check.

## To take with you

- A vector of neighbors is a list of counts with the columns always in the same order. The window and the edges are fixed beforehand.
- The similarity is the product divided by the two lengths. If a vector is all zeros, there is no similarity to work out.
- A high similarity says that two words have similar neighbors in that text. They may mean the same, the opposite or neither.
- Next to the number go the window, the appearances and the columns that contribute the most.

Sources: Kim Anh Nguyen, Sabine Schulte im Walde and Ngoc Thang Vu (2016), [Integrating Distributional Lexical Contrast into Word Embeddings for Antonym-Synonym Distinction](https://aclanthology.org/P16-2074/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: paraphrase of an idea from the introduction. The effect of the window is explained in our own words from Jurafsky and Martin, [Speech and Language Processing, chapter 5, section 5.7](https://web.stanford.edu/~jurafsky/slp3/5.pdf); link only. The cases and the calculations are our own.
