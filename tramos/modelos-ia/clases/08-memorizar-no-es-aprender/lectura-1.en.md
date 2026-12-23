---
original: 3bb2a2a4b9b0
---
# Split before you measure

Fictional case. A program predicts the next word in the notes from a stop. It learns by counting these four:

```text
the train leaves late
the train arrives late
the train leaves full
the bus arrives today
```

In this class each word is a token, the piece of text the model works with. This is a simplification: large models also use pieces of words. At the end of each note there is a token of our own, `<end>`.

To predict, the program looks at what followed each word and divides. After `the` came `train` 3 times and `bus` 1: it gives them 3/4 and 1/4. To measure it we use **surprise**: how many times you have to halve 1 to reach the probability it gave to what actually followed. With 1/2 it is 1 bit, with 1/4 it is 2. Less average surprise is better. In other texts it appears as *loss* or *cross-entropy*.

## Why two parts are needed

If you measure with the same four notes, the program already has written down what came next. A table that only copies would come out well. To know whether it works with new notes, you need a text it has not counted:

- **Training set**: what the program counts.
- **Unseen text** (*held-out*): what is set aside beforehand and is used only for measuring.

## What is decided before the first measurement

**1. What is left out.** It is chosen without looking at results. If a note is repeated in both parts, it is removed from the unseen one: the program has already counted it.

**2. Which words exist.** The **vocabulary** is the list of tokens the program can predict. It comes **only from the training text**. Here there are 8 words, plus `<end>` and a reserved token, `<unknown>`: 10 in total.

**3. What happens with a new word.** The note `the train leaves early` arrives. `early` is not in the vocabulary, so it is read as `<unknown>`:

```text
the train leaves <unknown> <end>
```

There are 5 predictions and 1 is an unknown one. Both amounts are reported along with the surprise.

## Why the order matters

Each of these decisions, if taken later, can improve the number without improving the predictions:

- **Building the vocabulary with all the notes.** `early` would already have its place and there would be 0 unknown ones. The program would “know” in advance which words are going to appear.
- **Skipping the new words.** The hard ones are exactly what gets deleted from the calculation.
- **Measuring many times and keeping the best.** The program did not count the notes set aside, but you used them to choose. To report a final number you need another part that was not used to decide.

That unseen text wears out if it is used many times, and that repeated items must be removed from it, comes from Google for Developers, [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and adaptation to a model that counts words. The notes and the calculations are our own.
