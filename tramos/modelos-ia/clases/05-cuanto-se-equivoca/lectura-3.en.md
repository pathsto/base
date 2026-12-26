---
original: b79a8047d89f
---
# What the model took to be impossible

Fictional case. A model was built by counting which token follows each one in a text. It is a **pair table**. The probability is a division: the times that token followed over the total of its row. Its list has 8 tokens. This is the row for “cat”:

| After “cat” | eats | sleeps | the other 6 | Total |
| --- | --- | --- | --- | --- |
| Count | 3 | 1 | 0 | 4 |
| Probability | 3/4 | 1/4 | 0 | 1 |

In the text it is measured on, “cat bread” appears. That pair was never seen: its probability is 0. How many times do you cut 1 in half to get to 0?

You never get there. Each half is smaller than the one before and is still more than 0. **There is no number of bits to put there.** The model said it was impossible, and it happened.

## Three fixes that mislead

- **Skipping that token.** The average goes down exactly where the model failed worst. The more pairs it declares impossible, the less it is measured. Besides, the two models are no longer measured on the same tokens.
- **Writing down 0 bits.** Zero bits means “it was certain and it was right”. It is the opposite.
- **Writing down a big number, chosen by hand.** With 10 one model may win and with 30, the other. And the table still says it is impossible.

The problem is in the table. A pair not appearing in a short text does not make it impossible.

## A simple way out: add 1

Before measuring, add 1 to **each** count in the row, including those that are 0. The total grows by as many tokens as the list has: here, 4 + 8 = 12.

| After “cat” | eats | sleeps | each of the other 6 | Total |
| --- | --- | --- | --- | --- |
| Count plus 1 | 4 | 2 | 1 | 12 |
| Probability | 4/12 | 2/12 | 1/12 | 1 |

Now “bread” has 1/12 = 0.083: the surprise table gives 3.59 bits. A lot, but it can be added up.

The row must still add up to 1: 4 + 2 + 6 × 1 = 12. That is why what the new pairs gain is lost by the known ones. “Eats” went down from 3/4 to 1/3. It is not free.

## The rules that make it valid

- **It is decided before measuring**, without looking at which tokens followed.
- **It is applied equally to both models**, in all the rows and with the same list of tokens, including `<end>`.
- **It is stated in the report.** How much to add is a decision. If you add 0.5 instead of 1, the total grows by 0.5 for each token on the list: here, 8 × 0.5 = 4. The row goes from 4 to 8, and “bread” ends up at 0.5/8, which is 1/16. Adding 1 is the simplest, and in rows with few counts it takes a lot away from the known pairs. If two models end up very close, the winner may change with another amount. How to choose it is in class 8, if you want to go on.

All this assumes that every token in the test is on the list. What to do with a word that is not there is also in that class.

## To take with you

- Surprise counts how many times you cut 1 in half to get to the probability the model gave to what followed.
- The average compares two models if both are measured on the same tokens, all the ones that followed.
- A probability of 0 has no surprise you can write down. It is not skipped: the table is changed before measuring, in the same way for both.
- The average is about that text. It does not say whether what the model writes is true.

> **Source:** that a model that declares impossible something that happens has a surprise without limit is adapted from [Information Theory, §25.1.2.1](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), in *Dive into Deep Learning*, by Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: rewording, explanation with halves, and our own case and tables. Adding 1 to all the counts is known as *Laplace smoothing*; it is in §3.6.1 of [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), by Dan Jurafsky and James H. Martin. Link only.
