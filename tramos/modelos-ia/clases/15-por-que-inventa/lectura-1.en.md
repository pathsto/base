---
original: 84d2facfa5bd
---
# Two true sentences and a false one

A language model can write, with complete fluency, something that is not true. This is often called a **hallucination**. Here we say that it makes things up: it gives a false answer with the same form as a true one.

A tempting explanation is that it read something false. Sometimes that happens. But a model that read only true sentences also makes things up, and that can be followed by hand.

## A workshop

Fictional case. This is the whole training text. Each word is a token; it is a simplification, because large models use smaller pieces.

```text
Ana repairs the radio <end>
Bruno repairs the lamp <end>
```

Both sentences are true. We use the smallest model, the **table of pairs**: it counts which token came after each one and, to continue, it looks only at the last one. We add a `<start>` row, which counts which word each sentence begins with.

| Current | Next and how many times |
| --- | --- |
| `<start>` | `Ana` 1, `Bruno` 1 |
| `Ana` | `repairs` 1 |
| `Bruno` | `repairs` 1 |
| `repairs` | `the` 2 |
| `the` | `radio` 1, `lamp` 1 |
| `radio` | `<end>` 1 |
| `lamp` | `<end>` 1 |

## Every sentence that can come out

We follow each path from `<start>` to `<end>`. To know how often a sentence comes out, you multiply the proportions along the path. Half of the time it begins with `Ana`; of those, half end in `radio`. Half of a half is 1/2 × 1/2 = 1/4. The other rows have a single option and multiply by 1.

To say which ones are true you need a **criterion from outside**. Here it is the workshop's notebook, which is complete: Ana repairs radios and lamps; Bruno, only lamps.

| Sentence | How often | Is it in the text? | According to the notebook |
| --- | --- | --- | --- |
| Ana repairs the radio | 1/4 | yes | true |
| Ana repairs the lamp | 1/4 | no | true |
| Bruno repairs the radio | 1/4 | no | **false** |
| Bruno repairs the lamp | 1/4 | yes | true |

## What happened in the `the` row

When the model reaches `the`, it has nothing left of who was repairing. The row brings together what came after `the` in every sentence. Two new sentences come out of that mix: one is true and the other is false.

Both have the same proportion, 1/4. There is nothing in the counts that tells them apart. The notebook does, but the model did not get the notebook: it got two true examples, with no mark of what is left out.

There is something else. Each row shares out a total of 1 among what it saw. If nobody wrote “I don't know” in the text, that output does not exist: something in the row has to come out.

## What about a large model?

A large model looks at much more than the last word, so it does not go wrong because of this same mix. But it shares the underlying problem: it gives a probability to sentences it never saw, and the text does not come with a list of the false ones.

It shows most with facts that follow no pattern, such as the date of a birthday. No other birthday helps you work it out. In 2025, Kalai and others showed, under assumptions they spell out, that a model fitted to a text without errors still generates errors, and that with loose facts like those it matters how many appear only once. They also make clear that a model that only repeats its text does not make that mistake. What it loses is everything else.

## Before you go on

If we add another true sentence to this text, does the false one disappear? Write down what you expect. You will test it in the practice.

> **Source:** that a model can generate errors even if its text has none, the facts without a pattern and the model that only repeats are adapted from [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664), by Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala and Edwin Zhang, §§1.1 and 3, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The workshop and the tables are our own.
