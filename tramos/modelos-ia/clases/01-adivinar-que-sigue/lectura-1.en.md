---
original: 0a235d6fd88e
---
# A number for each continuation

What is already written is the **context**. Each word that could come next is a **continuation**. In the opening you put continuations in order. Now you are going to see how they get a number.

A **language model** does just that: it receives a context and gives a score to each possible continuation. It does not read the sentence the way you do. It does a calculation and returns a table.

## A worked case

I made up these scores by feel, from 0 to 10. Higher means “I expect it more”.

**Context A:** “I opened the fridge and took out ___”

| Continuation | Score |
| --- | --- |
| the | 6 |
| a | 6 |
| some | 5 |
| my | 5 |
| milk | 3 |
| cheese | 2 |
| after | 0 |

**Context B:** “And they all lived happily ever ___”

| Continuation | Score |
| --- | --- |
| after | 10 |
| since | 1 |
| more | 1 |
| the | 0 |

I read them in three steps:

1. **I look at the shape, not just the first row.** In A there are four continuations that are almost level: there is only one point between the first and the fourth. In B there is only one at the top and the rest are far behind.
2. **I say how much doubt there is.** In A, several are reasonable. In B there is almost no doubt.
3. **I say what it does not guarantee.** If sentence A goes on with “my”, the table did not fail: it gave it 5, almost the same as the first one. And in B someone can write “happily ever since” as a joke. A high score is not a promise.

## What the score says and what it does not

- It compares continuations **of the same context**. It says which one is expected more.
- It does not say whether the sentence is true, or well written, or a good idea.
- The same word changes its score in another context: “the” has 6 in A and 0 in B.
- Giving scores and choosing a word are two separate steps. The table does not choose.

Two people’s tables can be different and both be reasonable. What matters here is that you can explain the shape.

## With probabilities

In language models, the score is a **probability**: a number between 0 and 1. Later in the stage you are going to build it by counting and dividing. For now this is enough: higher is more expected.

The book by Jurafsky and Martin has this example, for what follows “So long and thanks for”:

| Continuation | Probability |
| --- | --- |
| all | 0.44 |
| the | 0.33 |
| your | 0.15 |
| that | 0.08 |

The first one is the most expected and does not even reach half. Anyone who looks only at “all” misses that “the” was close.

> **Sources:** the definition of a language model and the four numbers come from Dan Jurafsky and James H. Martin, [Speech and Language Processing, section 1.1](https://web.stanford.edu/~jurafsky/slp3/1.pdf), draft of August 19, 2026. It has no open license: link and paraphrase only. Contexts A and B and their scores are our own.
