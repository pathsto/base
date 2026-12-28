---
original: 03fade9bb8e7
---
# One conversation, a single text

In a chat app you see separate bubbles: yours on one side, the answer on the other. The model does not get bubbles. It gets **a single text**, from start to finish, and it keeps doing just one thing: giving a probability to each token that could come next.

In this class each word is a token. This is a simplification: large models use smaller pieces.

## The marks

To show who is speaking, the application adds **marks** (*control tokens* in many texts). Fictional case: a club's assistant. This is what you see on the screen:

| Who | What they say |
| --- | --- |
| The club, once and without showing it | Answer in one sentence. |
| A person | What time does the gym open? |

And this is what the model gets:

```text
<system> Answer in one sentence. <person> What time does the gym open? <assistant>
```

There are three marks:

- `<system>`: the directions of whoever built the application come next.
- `<person>`: what the person using the chat wrote comes next.
- `<assistant>`: the answer comes next. The application leaves it at the end, with nothing after it, so that what gets completed is an answer.

When the answer ends, the model gives the token `<end>` and the application stops asking for more. If the person writes again, another text is built, a longer one, with everything from before inside it, as long as it fits.

These marks are made up. Each model uses its own, the ones in the text it was trained on. With others it works worse.

## Why the model follows the marks

There is no written rule that says “after `<assistant>`, answer”. The model saw many examples in which an answer came after that mark. Its numbers were adjusted with those examples. The same happens with any other word: if “morning” almost always comes after “good”, “morning” gets a high probability.

A model that never saw those marks gets them as odd tokens. What it lacks is the training, not an instruction.

## Two columns, and one does not arrive

Take the text above and write down who wrote each part:

| Part of the text | Who wrote it |
| --- | --- |
| `<system>` | the application |
| Answer in one sentence. | the club |
| `<person>` | the application |
| What time does the gym open? | the person |
| `<assistant>` | the application |

You know the second column. The model gets only the first one, one part after another. All it has left of “who wrote it” is the marks, and the marks are part of the same text.

## How much fits

That text has a maximum. The **context window** is the largest number of tokens the model can use at once, counting what it receives and what it writes. That is why the program sets aside a **reserve** for the answer:

```text
request limit = window − reserve
```

Fictional case. The window is 50 tokens and the reserve is 10. The limit is 40. The request has four parts, with their marks already counted:

| Part, from oldest to newest | Tokens |
| --- | --- |
| The club's directions | 7 |
| First message | 12 |
| Answer | 15 |
| New question | 9 |
| **Total** | **43** |

43 is less than 50, and it still does not fit: it is over the limit of 40. This program removes whole messages, starting with the oldest, without touching the directions. Without the first message 31 are left, and that is what it sends.

**Whoever made the program chose that rule.** Another one could remove the directions too, replace the old part with a summary, or warn that it does not fit. The model does not choose what to forget: it did not receive what was left out. Meanwhile, the whole chat may still be there on the screen.

## Fitting is not the same as being used

With what did fit, the model works out how much each part weighs in choosing what comes next. This is called **attention**. The calculation is in classes 10 and 12, for going deeper. Two ideas are enough here:

- It can use any part of what fitted, whoever wrote it.
- Being there does not guarantee that something is used.

So, if an answer ignores a fact, ask in this order:

1. Was it in the request that was sent? You answer that by reading the request, not the screen.
2. If it was, why was it not used? That has to be tested.

## Before you go on

Now the person pastes an email inside their message. What mark would you use and what would change in the second column? Keep your answer for the next reading.

> **Sources:** that a conversation becomes a sequence of tokens with marks, that each model uses its own and what the mark at the end is for are adapted from [Chat templates](https://huggingface.co/docs/transformers/en/chat_templating), by Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary in our own words. That being there does not guarantee that something is used is an adaptation of the abstract and introduction of Nelson F. Liu and colleagues, [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. Attention is explained in our own words from Dan Jurafsky and James H. Martin, [Speech and Language Processing, chapter 7](https://web.stanford.edu/~jurafsky/slp3/7.pdf). Link only. The marks, the cases and the tables are our own.
