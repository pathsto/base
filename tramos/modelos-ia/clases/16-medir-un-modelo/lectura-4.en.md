---
original: 31f463fb3246
---
# Reading a model’s card

Many models are published with a **model card**: a document that says what the model is, what it was designed for, how it was measured and where it can fail. It is almost always written by whoever made the model. Reading it well means separating what it claims from what it supports that with.

## Four columns

| Column | What goes there |
| --- | --- |
| **What it claims** | A sentence from the card, short and without changing its meaning |
| **With what evidence** | The figure that supports it **in the same card**, or “not given” |
| **From what date** | The date of the model or version, and the day you read it |
| **What it does not say** | What would be needed to repeat or compare the measurement |

“Not given” does not mean that the claim is false or that anyone is hiding something. The evidence may be in another document. Write it down and carry on.

## One example, worked out

Let’s do it with what the authors of the two models in this class published, on the GSM8K page:

| What it claims | With what evidence | From what date | What it does not say |
| --- | --- | --- | --- |
| There are solutions from four models for each test problem | The file with the answers: we opened it and the 1319 of each one are there | Published in October 2021; page read on December 23, 2026 | A version number for each model |
| About 1% of the answers have failures of the calculator they used | The count is not given. It warns that the code was fixed, but the answers were not generated again | The same | Which answers are affected |

The first claim can be checked. The second is a useful warning, and you have to believe it or go and look for more.

## Three questions for a table of results

1. **On how many cases?** In a test of 30 questions, a single one is worth more than 3 points.
2. **Compared with what?** A table that only has models from the same family does not compare them with a baseline or with others.
3. **Did they look for repeated cases?** If the card does not say, write “it does not say”.

Cards change. Keep the date and, if the page allows it, the link to that version.

## To take away

- A percentage is read next to a baseline, the number of cases and the results by group.
- Look for the cases that were already in the training text and take them out for all the models. Not finding them in the text you could check does not prove that the models never saw them.
- Drawing the same cases with repetition shows how much the advantage depends on which ones came up. It does not add cases or say anything about those of another kind.
- From a card, write down what it claims, with what evidence and from what date.

> **Source:** the idea of giving each model a card that says what it is for and how it was measured by groups is from Margaret Mitchell et al., [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) (2019), told in our own words. Link only. The example comes from the [GSM8K README](https://github.com/openai/grade-school-math), OpenAI, [MIT license](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: summary. The four columns are our own.
