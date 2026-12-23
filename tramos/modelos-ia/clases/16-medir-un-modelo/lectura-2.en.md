---
original: e9a4ac2878a4
---
# Cases the model had already seen

If a test question was in the training text, getting it right may be copying. This is called *data contamination*. The number goes up and you do not know how much of that will be repeated with new questions.

## How to look for them

You need both texts at hand, the training one and the test one. Three searches, from the strictest to the broadest:

1. **Identical letter by letter.** It is fast and it misses copies: `Ana drinks mate.` and `ana drinks mate` are not the same to a program.
2. **Identical after cleaning.** Everything is put in lowercase and punctuation is removed.
3. **Almost identical.** You look for the longest run of consecutive words they share. You decide from what length it counts as a near copy, before seeing the right answers.

None of the three finds the same question told in other words or in another language.

## What came out in GSM8K

We compared the 1319 test problems with the 7473 training ones. Identical after cleaning: **none**. With 13 or more consecutive words in common: **three**. This is one of them:

| | Problem, shortened |
| --- | --- |
| Training | Bella bought 11 snowflake stamps, 9 more truck stamps than snowflake stamps, and 13 fewer rose stamps than truck stamps. How many did she buy in all? |
| Test | Max bought 16 snowflake stamps, 3 more truck stamps than snowflake stamps, and 9 fewer rose stamps than truck stamps. How many did he buy in all? |

It is the same calculation with other numbers. Both models got Max’s right. This is what changes when the three are taken out:

| | Cases | A | B |
| --- | --- | --- | --- |
| All | 1319 | 515 | 458 |
| Without the three | 1316 | 513 | 455 |

Here the count hardly moves. In the practice you will see another test where the winner changes.

**What this search does not say.** We only looked at the problems used in the last part of their training. Before that, the models had read other text, a huge amount of it, which is not published there. When that text cannot be checked, the honest thing is to write “it could not be checked”.

## Redoing the count

The repeated cases are taken out **for all the models**, whoever got them right. If you take out only one model’s right answers, the models are no longer taking the same test.

## Complete the reason

Fictional case. M and N answered 40 questions. M got 30 right and N, 28. 10 of the 40 were in M’s training text: there M got all 10 right and N, 6. N’s training text could not be checked.

- Without the 10, M gets ____ out of 30 right and N, ____ out of 30.
- Now ____ is ahead, because ____.
- About N I still do not know ____.

> **Source:** the problems are from [GSM8K](https://github.com/openai/grade-school-math), OpenAI, 2021, [MIT license](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: shortened, and our own search. That seeing the test beforehand inflates the result, and that it is detected by looking for identical texts if the training text is public, is summarized from [NLP Evaluation in trouble](https://aclanthology.org/2023.findings-emnlp.722/), by Oscar Sainz et al. (2023), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), sections 1 to 5. Changes: summary and our own examples.
