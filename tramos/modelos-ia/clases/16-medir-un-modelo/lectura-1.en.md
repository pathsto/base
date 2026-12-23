---
original: 21afcf6d546c
---
# Marking and comparing with something simple

Two models answered the same questions and someone saved the answers. That is enough to measure them: there is no need to run them again. In this class you will work with real answers.

## Where they come from

In October 2021, OpenAI published GSM8K, a set of school math problems written in English. It has 7473 for training and 1319 for testing. For each test problem it also saved the solution its models wrote. We will compare two:

- **A: “6B verification”.** A model with 6 billion parameters writes 100 solutions. Another model, the verifier, gives each one a score, and the one with the highest score is submitted.
- **B: “175B finetuning”.** A model with 175 billion parameters writes a single solution.

Both were trained further on the 7473 problems. They are models from 2021: what you measure is about them, not about the ones in use today.

## One marking, worked out

This is the second problem in the test:

> A robe takes 2 bolts of blue fiber and half that much white fiber. How many bolts in total does it take?

| Correct | A answered | B answered |
| --- | --- | --- |
| 3 | 3 | 250 |

A gets it right. B made up that a blue bolt was 100 meters long and a white one, 50, and added meters. The **marking** compares only the final number with the correct answer. That makes it possible to mark 1319 cases without discussing each one, and it leaves something out: a right result can come from wrong reasoning.

## Is that a lot or a little?

A percentage alone does not say. You need a **baseline**: how many someone gets right by always answering the same thing, without reading the question.

- **For these problems the baseline is low.** In the 7473 training problems, the most repeated answer is 4. Always answering 4 gets 35 of the 1319 test problems right, about 3%.
- **For other tasks it is high.** If 80 out of every 100 photos are of cats, always saying “cat” gets 80 right. A model that gets 82 adds little to that.

The fixed answer is chosen by looking at the **training** data. If you choose it by looking at the test, you have already used the correct answers to adjust it.

## One total can hide two stories

It is also worth counting **by group**, with groups decided before looking. In the practice there will be two: problems whose published solution has up to 3 steps and problems with 4 or more. A model can win overall and lose in one of the two.

When you write down a result, always include: which model, from what date, on how many cases, how many it got right and how many the baseline gets right.

> **Source:** the problems and the saved answers are from [GSM8K](https://github.com/openai/grade-school-math), by Karl Cobbe et al. (OpenAI, 2021), [MIT license](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: answers cut down to the final number and our own counts. How each model answers is told in our own words from [their paper](https://arxiv.org/abs/2110.14168), sections 4.1 and 4.2. Link only. The photo example is fictional.
