---
original: 0876d21cb927
---
# When not everything fits

The **context window** is the maximum number of tokens the model can look at in one go. The reply takes up room too: the model writes it one token at a time, and each one is added to the text it looks at to choose the next. That is why the program leaves a **reserve** for the reply:

```text
request limit = window − reserve
```

Back to the bike shop chat, which sent 20, 80 and 135 tokens. If the window is 160 and the reserve is 50, the limit is 110. The first two requests fit. The third does not.

## Three programs, three results

What happens to the third one? That is set by **the program that builds the request**, not by the model. These are three possible rules.

**Cut the old part.** The program removes whole messages, starting with the oldest, until the request fits:

| Left in the request | Tokens | Up to 110? |
| --- | --- | --- |
| everything | 135 | no |
| without question 1 | 115 | no |
| without question 1 or reply 1 | 65 | yes |

Look at the middle row: 115 is less than 160. Anyone who compares with the window and forgets the reserve cuts too little.

**Summarize.** The program replaces the two oldest messages with a 12-token summary: 12 + 65 = 77. It fits. If the summary does not mention the noise when braking, that fact does not arrive either. And if a model writes the summary, another request was needed.

**Give an error.** The program sends nothing and says so. There is no reply, but the person finds out.

With the first two there is a reply that can sound right even though a fact is missing. The model did not decide to forget it: it did not receive it.

## Fitting is not the same as being used

Suppose you enlarge the window and now everything fits. The fact is in the request. Is that enough for the reply to use it?

It is not guaranteed. A study published in 2024 tested several models from 2023 with long texts and moved the needed fact around. Many were right more often when the fact was at the beginning or the end, and less often when it was in the middle. Models change, and the result may be different in today’s. What is useful is the test: keep the same text, change where the fact is and count the right answers.

So, if a reply ignores something said earlier, there are two questions, in this order:

1. Was the fact in **the request that was sent**? You answer that by reading the request.
2. If it was, why was it not used? That has to be tested.

## Complete the reasoning

Another chat, with a window of 100 and a reserve of 30. The third request brings these messages, from oldest to newest: 25, 20, 15, 10 and 12 tokens. The program cuts the old part.

- The limit is ____ and the full request measures ____.
- Without the first message ____ tokens are left. It stops there because ____.
- Someone says there was no need to cut, because the request was smaller than 100. They are missing ____.

Keep your answers for the check.

> **Source:** the effect of where the fact is placed is an adaptation of the abstract and introduction of Nelson F. Liu and colleagues, [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The programs and the calculations are our own.
