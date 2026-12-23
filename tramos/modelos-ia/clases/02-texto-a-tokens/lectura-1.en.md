---
original: 8b742f30ecca
---
# Merging the pair that repeats the most

A **token** is each piece of text that a model receives as one unit. It can be a letter, a sign, part of a word, a whole word or even several. The program that splits the text into tokens is called a **tokenizer**.

How are the pieces decided? A widely used procedure is **byte pair encoding** (BPE). It starts with small pieces and merges, over and over, the pair of neighbors that repeats the most. Nobody tells it what a syllable or a word is: it only counts.

## The rules of this class

1. Split the text into characters. The space is also a character. On paper it is written `_`.
2. Count each pair of **neighboring** pieces, from left to right.
3. Choose the pair with the highest count. **If there is a tie, the pair that appears first in the text wins**, reading from left to right.
4. Merge it everywhere it appears, also from left to right.
5. Go back to step 2 and **count everything again**. Stop when you have done the merges you wanted or when no pair appears twice.

## A worked case: `banana bandana`

It has 14 pieces: `b a n a n a _ b a n d a n a`.

| Merge | Pairs with the highest counts | Merged | How it looks | Pieces |
| --- | --- | --- | --- | --- |
| 1 | `a`+`n` 4, `n`+`a` 3, `b`+`a` 2 | `a`+`n` | `b an an a _ b an d an a` | 10 |
| 2 | `b`+`an` 2, `an`+`a` 2 | `b`+`an` | `ban an a _ ban d an a` | 8 |
| 3 | `an`+`a` 2 | `an`+`a` | `ban ana _ ban d ana` | 6 |

After the third one, no pair repeats and it ends.

- **There is a tie in merge 2.** `b`+`an` wins because it is at the start of the text. Without a tie rule, two people could reach different pieces, and both would be right. If `an`+`a` won, there would also be 8 pieces, but different ones.
- **The counts change.** At first `n`+`a` had 3. After the first merge it no longer exists: every `n` ended up inside `an`. That is why you have to count again and the first list is not enough.
- **What was learned is the list of merges, in order:** `a`+`n`, `b`+`an`, `an`+`a`.

## A pair that overlaps itself

In `aaa`, the pair `a`+`a` appears twice: the first with the second, and the second with the third. Both are counted. But when merging, the middle one is used only once and the result is `aa a`. Here, counting 2 did not mean there were two merges to make.

## Two checks on paper

- The sum of all the counts is the number of pieces minus one. With 14 pieces it has to be 13.
- When you glue the pieces together, the text has to come back, letter by letter.

## How the real ones differ

The tokenizers of large models start from the same idea and add rules of their own. Many begin with the **bytes** the computer uses to store each character: an `ñ` takes two in UTF-8, the most common way of storing text. They also usually split the text into words, numbers and signs beforehand, so that nothing is merged across them. And they do tens of thousands of merges with a huge amount of text. Not all of them use BPE.

> **Source:** the procedure adapts section 3.2 of [Neural Machine Translation of Rare Words with Subword Units](https://aclanthology.org/P16-1162/), by Rico Sennrich, Barry Haddow and Alexandra Birch, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, tie rule, spaces as one more character and our own examples. The comparison with real ones is told in our own words from [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §2.4, by Dan Jurafsky and James H. Martin, and from the README of [minbpe](https://github.com/karpathy/minbpe), by Andrej Karpathy. Link only.
