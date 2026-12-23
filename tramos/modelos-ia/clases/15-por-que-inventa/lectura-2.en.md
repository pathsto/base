---
original: 13efdd95125f
---
# An exam that rewards guessing

A model is measured with questions and adjusted so that it gets good scores. So what the score rewards matters. In this reading we do the calculation with an ordinary exam.

## Without a penalty

A right answer adds 1. A wrong one adds 0. “I don't know” also adds 0.

You get a question with four options and you have no clue. If you choose at random, you get one in four right, on average. Think of it with 100 questions like that:

| What you do | Right | Wrong | Score |
| --- | --- | --- | --- |
| Guess | 25 | 75 | 25 |
| Say “I don't know” | 0 | 0 | 0 |

Guessing wins. And it wins whenever you have some chance of being right, however small, because a mistake costs nothing. The score does not show the 75 false answers either.

That 25 is the **expected score**: what you collect on average. In a single exam you can get more or less.

## With a penalty

Now each mistake **takes away** 1. “I don't know” is still 0.

```text
score for guessing = right answers − penalty × wrong answers
```

With the same 100 questions: 25 − 1 × 75 = −50. “I don't know” is the better choice.

With a penalty of 1/3: 25 − 75/3 = 25 − 25 = 0. **It makes no difference.** With four options and no clue, that penalty exactly offsets what you gain by chance.

## At what point it makes no difference

With a penalty of 3, one mistake takes away what three right answers add. To end up at 0 you need 3 right answers for each mistake: **3 out of 4**, 75%. If you are right more often than that, it is better to answer. If you are right less often, “I don't know” is better.

| Penalty per mistake | It makes no difference if you get right | As a percentage |
| --- | --- | --- |
| 0 | 0 out of 100 | 0% |
| 1/3 | 1 out of 4 | 25% |
| 1 | 1 out of 2 | 50% |
| 3 | 3 out of 4 | 75% |
| 9 | 9 out of 10 | 90% |

In general, it is the penalty divided by the penalty plus 1. With 3: 3 / (3 + 1) = 0.75.

## What this has to do with a model

In 2025, Kalai and others reviewed ten widely used evaluations. In nine of them, “I don't know” got no points at all. Their argument is that, if models are chosen and adjusted to climb those tables, the one that always answers is rewarded. They propose stating in each question how much a mistake takes away.

It is an argument about what gets rewarded. It does not prove that each false answer comes from there. And changing the score, on its own, does not change any number in the model. If the penalty is stated in the question, the text it gets changes and the answer may change. Whether that helps has to be measured.

## Complete it

A mistake takes away 4 and “I don't know” adds 0. On one type of question, an assistant gets 75 out of 100 right.

1. How many right answers out of 100 are needed for it to make no difference?
2. What score does it get on 100 questions if it answers them all? What is its better choice?

Keep your two answers for the check.

> **Source:** the comparison with an exam, the review of the evaluations (table 2) and the stated penalty are adapted from [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664), by Kalai, Nachum, Vempala and Zhang, §§1.2, 4.1 and 4.2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words and other examples. The article writes the penalty with another letter and in another form, but the point is the same. The tables are our own.
