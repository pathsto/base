---
original: d5ff93a1e81e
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

When the answer ends, the model gives the token `<end>` and the application stops asking for more. If the person writes again, another text is built, a longer one, with everything from before inside it.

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

## Before you go on

Now the person pastes an email inside their message. What mark would you use and what would change in the second column? Keep your answer for the next reading.

> **Source:** that a conversation becomes a sequence of tokens with marks, that each model uses its own and what the mark at the end is for are adapted from [Chat templates](https://huggingface.co/docs/transformers/en/chat_templating), by Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary in our own words. The marks, the case and the tables are our own.
