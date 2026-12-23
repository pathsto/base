---
original: 817043f51175
---
# Using the merges on another text

There are two moments that are best kept apart.

- **Learning the merges.** You count in a sample text and keep the list of merges, in order.
- **Tokenizing.** Any text arrives. It is split into characters and those merges are applied, in the same order. **Nothing is counted in the new text.**

With `banana bandana` you learned `a`+`n`, `b`+`an` and `an`+`a`. See what happens with `cabana`, which was not there:

| Merge | How it looks |
| --- | --- |
| at the start | `c a b a n a` |
| `a`+`n` | `c a b an a` |
| `b`+`an` | `c a ban a` |
| `an`+`a` | `c a ban a`, no change: there is no longer a separate `an` |

That is 4 tokens. The order matters: if `an`+`a` came before `b`+`an`, the result would be `c a b ana`.

Whatever the merges do not know stays separate. `¡Ñu!` is still `¡ Ñ u !`. In our program, a character never seen before is its own token. With the table from the opening, on the other hand, `caos` and `taco` could not be written: the `s` and the `t` were missing. `coco` could, and in only one way: `15 15`.

## Why the text comes back

Merging only glues two neighbors. It does not erase, change the order or add anything. So after each merge, gluing all the pieces gives the same text as before. It holds at the start, with the separate characters, and it keeps holding at each step. That is why the way back works with any text: repeated spaces, accents or signs.

That does not say the pieces are *good*. A program that merges nothing also gives the text back.

## What the model receives

Each different token has a number in a table. The model gets the list of numbers. The number 412 can be `error`, and nothing in that 412 says there are three `r` letters inside. It is what happened in the opening: the message was `cacao cocoa`, and the four `c` letters showed up only with the table.

That is why a model can get letter counting wrong even if the question looks easy. It can get it right if its examples had data about that word, or if the word reaches it split into letters. Getting it right once does not show that it counted them.

## The same sentence in two languages

A sentence can take more tokens than its translation. One group measured several tokenizers in 2023 and found cases in which the same text took up to 15 times more in one language than in another. It matters: some services charge per token, and the amount of text a model can look at in one go is also measured in tokens.

Where does the difference come from? Part of it may come from the sample: merges save where there are pairs that repeated **in it**. Another part may come from the text itself: a translation can have more characters, and each character can take more bytes. In that study, counting characters or bytes, with no merges at all, also gave differences of more than 4 times between some languages.

Before you blame the language, compare the lengths and ask which text the merges were built from. In the practice you will use two phrases of the same length, so that only the sample changes.

## Decide before testing

Fictional case. A tokenizer learned its merges from cooking recipes in Spanish. Two messages in Spanish arrive, with the same number of letters: one asks for a recipe and the other talks about a football match. Which one do you expect to take fewer tokens? What result would make you change your mind? Keep your decision for the practice.

## To take with you

- A token is a piece of text treated as one unit: a single character, or several that were merged because they repeated in the sample. It may or may not match a word.
- First the merges are learned. Then they are applied, in order, to any text.
- Gluing the tokens gives the text back, because merging does not erase or change anything.
- A number of tokens depends on the text and also on the sample the merges were built from.

> **Source:** learning the merges and applying them later adapts section 3.2 of [Sennrich, Haddow and Birch](https://aclanthology.org/P16-1162/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own examples. The 2023 measurement and charging per token are told in our own words from the abstract and introduction of [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425), by Aleksandar Petrov and colleagues. Link only. The number 412 is made up.
