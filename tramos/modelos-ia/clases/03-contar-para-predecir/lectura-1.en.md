---
original: 60f451d149c2
---
# From counts to proportions

A language model gives a number to each token that can come next. A token is a piece of text. In the models used today it is often a part of a word. **In this class, each word is a token**: it is a simplification so you can count by hand.

Where do those numbers come from? The simplest way is to count, in a text, what came after each word. Fictional case, a notebook that says:

> it rains and it rains and it blows and it rains

## The pairs

Write down each word with the one that follows it: `it` → `rains`, `rains` → `and`, `and` → `it`… Each note is a **pair**. Other texts call it a bigram.

The last word has nothing after it. So as not to lose it, a token of its own, `<end>`, is added at the end of the text. The signs `<` and `>` keep it from being confused with the word “end”. That way the last pair is `rains` → `<end>`, and the table also stores where the text stops.

There are 11 words and 11 pairs: each word has exactly one token after it.

## The counts

One row per token. The row for `it` holds what came after `it`:

| Current | Next ones, with their counts | Row total |
| --- | --- | --- |
| `it` | `rains` 3, `blows` 1 | 4 |
| `rains` | `and` 2, `<end>` 1 | 3 |
| `and` | `it` 3 | 3 |
| `blows` | `and` 1 | 1 |
| `<end>` | none | 0 |

The totals add up to 11, one per pair. If they do not, something is missing or there is something extra.

## The proportions

After `it`, `rains` came 3 times **out of the 4** in which there was something after `it`. That is a **proportion**: 3 ÷ 4 = 0.75. You divide by the row total, not by the 11 words, because the question is “if `it` has already come out, what comes next?”. The other rows do not talk about that.

| Current | Next ones, with their proportions | Sum |
| --- | --- | --- |
| `it` | `rains` 3/4 = 0.75, `blows` 1/4 = 0.25 | 1 |
| `rains` | `and` 2/3 ≈ 0.67, `<end>` 1/3 ≈ 0.33 | 1 |
| `and` | `it` 3/3 = 1 | 1 |
| `blows` | `and` 1/1 = 1 | 1 |

In this class we round to two decimals. If you get 0.66 instead of 0.67, it is just as good.

The sum is 1 because the parts together are the total: 2/3 + 1/3 = 3/3. Do it with the fractions. With numbers that are already rounded it may come out a little less or a little more: three times 0.33 is 0.99, and there is no counting mistake.

When you use one of these proportions for a text you have not seen yet, you call it a **probability**. The number is the same. What changes is what you use it for.

## The row for `<end>`

One row is missing from the second table. Nothing comes after `<end>`, so its total is 0. For a row to add up to 1 there has to be a total to share out, and here there is none. It is not that each proportion is 0: the calculation “0 out of 0” has no answer. That row is left without proportions, and you say so.

## What this table does and does not do

This table is already a language model, a very small one. You give it a token and it returns a number for each continuation.

- It looks back at **a single token**. After `and`, it makes no difference how the sentence began.
- What did not appear in that place gets 0. That says it did not happen in this text, not that it is impossible.
- It does not look up what “rains” means: it only stores how many times each token came after another.

> **Sources.** Counting pairs and dividing by the total of those that start the same way, and adding an end symbol, is explained in our own words from Dan Jurafsky and James H. Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), draft of August 19, 2026, §3.1.2. Link only. The name “bigram” comes from Wikipedia contributors, [Word n-gram language model](https://en.wikipedia.org/w/index.php?title=Word_n-gram_language_model&oldid=1388662249), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a token can be a word or a part of one, from Google for Developers, [Introduction to Large Language Models](https://developers.google.com/machine-learning/crash-course/llm), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, with our own text, tables and examples.
