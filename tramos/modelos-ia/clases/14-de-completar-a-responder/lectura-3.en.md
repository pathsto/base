---
original: 355f980603d8
---
# Training further with answers

A model trained only to continue text can get a question and write another question. It is not broken: in its text, that is what came next. To make it answer, it is trained further with examples of a request and an answer. That is called ***instruction tuning***, and it is a case of ***fine-tuning***: training a bit more, with new data, a model that was already trained.

It is easy to see with the smallest model, the **table of pairs**. It counts which token came after each one, and to continue a text it looks at **only the last token**.

## Before

In a library there is a notebook where people write down questions, one after another. It is made up:

```text
where is the map ? where is the book ? where is the map ? where is the map ? <end>
```

After `?` came `where` three times and `<end>` once. If we always choose the most likely one, after a question comes another question. There is not a single answer in the notebook.

## The examples

Now we add texts like these to **the same table**, each one separately:

```text
<person> where is the map ? <assistant> upstairs <end>
<person> where is the book ? <assistant> downstairs <end>
```

Each example adds one `<assistant>` to the `?` row. If there is a tie, the rule chooses the one that comes first in the row.

| `?` row | `where` | `<end>` | `<assistant>` | Most likely |
| --- | --- | --- | --- | --- |
| before | 3 | 1 | 0 | `where` |
| with 2 examples | 3 | 1 | 2 | `where` |
| with 3 examples | 3 | 1 | 3 | `where`, because of the tie |
| with 5 examples | 3 | 1 | 5 | `<assistant>` |

With 2 and with 3 examples the table has already changed, but the output has not. With 5, the proportion of `<assistant>` is 5 out of 9, or 0.556, and the model answers. The questions from the notebook are still there: when drawing, 3 out of every 9 times, on average, a question comes out again.

## What changes and what does not

- **Counts are added** to the rows of the tokens that have something after them in the examples. Their proportions can move or stay the same.
- **The other rows do not change.**
- **How it works does not change:** the model still looks at the last token and completes.

What was learned is that after `?` comes the form of an answer. Whether the answer matches the question is another matter.

## Complete the other row

The 5 examples are three about the map, which is upstairs, and two about the book, which is downstairs. Make the `<assistant>` row. Then say what the table answers, with the most likely rule, if it is asked about the map and if it is asked about the book. Keep it for the check.

## In a large model

The idea is the same, with three differences. It does not add up counts: it starts from the numbers it already had and moves them again so that the answers in the examples are less surprising to it. It usually measures the error only on the answer part. And it does not look at a single token but at everything it is given, so the answer can depend on the question. That does not ensure it is true.

> **Sources:** what training further is and that the parameters change are adapted from [LLMs: Fine-tuning, distillation, and prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning), by Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The question answered with another question and the error measured only on the answer are explained in our own words from Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), draft of August 19, 2026, §8.1. Link only. The notebook and the tables are our own.
