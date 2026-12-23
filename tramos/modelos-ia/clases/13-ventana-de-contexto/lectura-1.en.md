---
original: 5bf914896f25
---
# Each request carries everything again

Fictional case. Someone writes to the assistant of a bike shop: “my bike makes noise when braking”. The assistant answers. Then they ask: “and how much is it?”. Read on its own, that question does not say what has to be fixed.

The assistant’s model receives a text and predicts how it goes on. It does not keep the chat between one request and the next. The **chat program**, which builds each request, keeps it. The text the model receives is usually called the prompt. In this class the program always does the same thing: it sends all the earlier messages, with their replies, and the new question at the end.

```text
my bike makes noise when braking check whether the pads are worn and how much is it
```

Here each word is a token. This is a simplification: large models also use pieces of words. The marks that separate who is speaking also take up tokens; we leave them out of these calculations.

## A worked case

A **turn** is a question and its reply. This chat has three. The tokens are made-up data:

| Turn | Question | Reply | Request that is sent |
| --- | --- | --- | --- |
| 1 | 20 | 50 | 20 |
| 2 | 10 | 40 | 20 + 50 + 10 = 80 |
| 3 | 15 | 30 | 80 + 40 + 15 = 135 |

Each request adds up what the previous one carried, the reply that came back and the new question.

Three different numbers come out of the same table:

- **The last request:** 135. It is what the model receives in turn 3.
- **The sum of the requests:** 20 + 80 + 135 = 235. It is everything that was sent during the chat, repeats included.
- **The whole chat:** 135 + 30 = 165. It is what ended up written, counting each message only once.

## What each one is for

The last request tells you whether the text fits in what the model can look at in one go. That is the topic of the next block.

The sum tells you how much text it was given to read in total. It grows fast because old messages are sent many times. You can check it by counting per message: the first question goes in all three requests, its reply in two, and so on.

```text
20 × 3 + 50 × 2 + 10 × 2 + 40 × 1 + 15 × 1 = 235
```

It gives the same as adding per request. The new questions on their own are 45 tokens.

The sum counts tokens sent, not seconds. Some programs store results from what was already read so as not to calculate them again.

> **Source:** storing results so as not to recalculate them is explained in Dan Jurafsky and James H. Martin, [Speech and Language Processing, chapter 7, section 7.8](https://web.stanford.edu/~jurafsky/slp3/7.pdf) (*KV cache*). Link only. The chat and the calculations are our own.
