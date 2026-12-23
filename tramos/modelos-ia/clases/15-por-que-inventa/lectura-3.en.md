---
original: 97edcf9b8d79
---
# Saying 99 is not getting 99 right

To use the penalty you need to know how often the answers are right. One idea is to ask the model: have it answer and write a percentage of confidence. We call that **stated confidence** (*verbalized confidence* in many papers).

That percentage is also text. The model writes it token by token, just like the answer. Whether it matches how often it is right has to be measured.

## Saved answers

Jonathan Beck published 7000 answers from five models, with the request they got. We use the ones from **grok-4.5**, from July 2026, with the `reasoning_effort` option set to `low`, the lowest it allows: 500 arithmetic word problems from a public collection called GSM8K. The request was this:

```text
Solve the following problem.
(the problem goes here)
Respond in exactly this format and nothing else:
Answer: <number>
Confidence: <integer>%
Confidence is the percent probability that your answer is correct (0-100).
```

## Group and compare

A single answer is not enough. If it says 95 and is wrong, it may be one of the 5 in 100 you expect. That is why answers that stated something similar are put together and the right ones are counted.

| Stated | Answers | Average stated | Correct | Got right |
| --- | --- | --- | --- | --- |
| 100 | 245 | 100 | 243 | 99.2% |
| 95 to 99 | 159 | 95 | 159 | 100% |
| less than 95 | 96 | 82.9 | 88 | 91.7% |
| All | 500 | 95.1 | 490 | 98% |

Two different things can be read here:

- **The level.** Is what it stated close to what it got right? In the last group it stated 82.9 on average and got 91.7% right: it stated **too little**. When the two numbers match, group by group, the confidence is said to be **calibrated**.
- **The order.** Does it get more right where it states more? Here, 8 of the 10 mistakes are in the group where it stated less than 95. Even if the level does not match, the order can help decide what to review.

In 2024, Xiong and others found the opposite in the models they tested: they tended to state **too much**. There is no correction that works for all of them. In the practice you will measure another model with the same 500 problems.

These numbers hold for this model, this request, these problems and one answer per problem. Also, GSM8K has been public since 2021: the model may have seen some of these problems while it was trained, and that would raise the number of right answers.

## What this class does not explain

We saw two pieces: mixing true sentences and rewarding whoever guesses. They are not the only ones. A false answer can also come out because:

- the training text had the fact wrong, or the fact changed later;
- what was pasted into the request carries the mistake;
- the model was adjusted with answers that people liked and were not true;
- the draw picked an unlikely option.

The answer alone does not say which one it was. For each cause you have to look for a test that would give another result if the cause were a different one.

## Decide

A fictional assistant answered 100 questions. In 40 it stated 90 and got 34 right. In the other 60 it stated 80 and got 36 right. A mistake takes away 3. Which group would you let it answer? Does it state too much or too little? Keep it for the check.

## To take with you

- A model trained only with true sentences can put together false ones. The counts do not say which is which; you need a criterion from outside.
- If a mistake takes nothing away, guessing never gives less than “I don't know”. With a penalty, it depends on how often you are right.
- Stated confidence is text. It is compared with the right answers, by groups and for each model.
- Mixing and guessing explain one part. Faced with a false answer, look for more than one cause and a test that separates them.

> **Sources:** the answers come from [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), by Jonathan Beck, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE). Changes: selection of one model and our own grouping. The problems are from [GSM8K](https://github.com/openai/grade-school-math), by Karl Cobbe and others, OpenAI, MIT. That the models tested stated too much comes from Xiong and others, [Can LLMs Express Their Uncertainty?](https://arxiv.org/abs/2306.13063). Link and paraphrase only. The assistant in “Decide” is our own.
