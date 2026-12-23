---
original: 723e731703ec
---
# How many halves to get there

Fictional case. A very small language model read “the” and gave a **probability** to each word that could follow. It is a number between 0 and 1: the higher it is, the more the model expected that word. Those of all the options add up to 1.

| After “the” | cat | dog | train | bread |
| --- | --- | --- | --- | --- |
| Probability | 1/2 | 1/4 | 1/8 | 1/8 |

The text went on with “dog”. How wrong was the model?

A model like this works with **tokens**, the pieces it splits the text into. Here each word is a token, to keep it simple. Large models also use pieces of words.

## A single cell

Saying “it failed, because it expected cat” is not enough. It also expected “dog”, though less. If it had given it 1/1000, the failure would be much bigger.

That is why you look at **the probability it gave to the token that really followed**. Here, 1/4. The other cells do not enter the calculation for this token.

## Surprise

The **surprise** is how many times you have to cut 1 in half to get to that probability. It is measured in **bits**: each halving is one bit.

| What followed | Probability | How you get there | Surprise |
| --- | --- | --- | --- |
| cat | 1/2 | 1 → 1/2 | 1 bit |
| dog | 1/4 | 1 → 1/2 → 1/4 | 2 bits |
| train | 1/8 | 1 → 1/2 → 1/4 → 1/8 | 3 bits |

With “dog”, the model had 2 bits of surprise.

- If it gave it **1**, it was certain and it was right: 0 bits. Nothing had to be cut.
- **Less probability is more surprise.** Every time the probability drops to half, 1 bit is added.
- “Surprise” is the name of a calculation. The model does not feel anything.

## When it does not land exactly

Suppose it gave it 1/3. A third is between 1/2 and 1/4. So the surprise is between 1 and 2 bits: one halving is not enough and two go too far.

The value in between comes from cutting in steps smaller than a half. That calculation is already done in the table that comes next: for 1/3, about 1.6 bits.

Before looking in the table, always say which whole numbers it has to fall between. If the number you found is not there, you misread the row or the column.

> **Source:** the definition of surprise, the bit and the rule that dropping to half adds one bit are adapted from [Information Theory, §25.1.1.1](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), in *Dive into Deep Learning*, by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: rewording, explanation with halves instead of the formula, and our own case and tables.
