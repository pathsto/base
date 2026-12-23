---
original: f8179452d2f7
---
# Always the most likely one

A language model does not hand over a word. It hands over a **proportion** for each possible continuation: what part of the total each one gets. It is also called a **probability**. Choosing which one is written is another step, with a separate rule. Changing the rule does not change what the model learned.

In this class each word is a **token**, the piece of text the model works with. This is a simplification: large models usually use smaller pieces.

## The table

The starting text is made up and has six sentences:

```text
the cat watches the window
the cat watches the rain
the cat sleeps
the cat sleeps and watches the window
the rain wets the window
the cat watches
```

This table counts which token comes after each one. `<end>` marks the end of a sentence.

| Current | Next and how many times |
| --- | --- |
| `the` | `cat` 5, `window` 3, `rain` 2 |
| `cat` | `watches` 3, `sleeps` 2 |
| `watches` | `the` 3, `<end>` 1 |
| `window` | `<end>` 3 |
| `rain` | `<end>` 1, `wets` 1 |
| `sleeps` | `<end>` 1, `and` 1 |
| `and` | `watches` 1 |
| `wets` | `the` 1 |

To turn a row into proportions, add up and divide. The `the` row adds up to 10, so you get 5/10, 3/10 and 2/10: **0.5, 0.3 and 0.2**. They always add up to 1.

## The first rule

**Choose the option with the highest proportion. If there is a tie, the one that comes first in the row.** We start with `the`:

| Current | Highest | Sentence so far |
| --- | --- | --- |
| `the` | `cat`, 0.5 | the cat |
| `cat` | `watches`, 0.6 | the cat watches |
| `watches` | `the`, 0.75 | the cat watches the |
| `the` | `cat`, 0.5 | the cat watches the cat |

We are back at `the`. This rule looks only at the current token, so the same thing will always come out of `the`: the cat watches the cat watches the cat… The `<end>` is in the `watches` row, but it is never the highest. **It keeps going round in circles.**

It is not bad luck. With this rule, each token leads to just one other. Since there are few tokens, either you reach `<end>` or sooner or later one is repeated, and from there everything is repeated.

That is why you need a **length limit**. Here it is **8 words, counting the first one**. `<end>` is not counted. If you reach 8, the sentence is cut even if it has not ended: “the cat watches the cat watches the cat”.

Large models look at much more than the last word, so they do not repeat for exactly this reason. Even so, always choosing the most likely option tends to give generic, repetitive texts. This rule is called *greedy decoding*.

## In Python

The table is stored as a dictionary of dictionaries. `counts["the"]` is the row for `the`, and `counts["the"]["cat"]` is 5.

```python
counts = {
    "the": {"cat": 5, "window": 3, "rain": 2},
    "cat": {"watches": 3, "sleeps": 2},
}
row = counts["the"]
total = 0
for token in row:
    total = total + row[token]
print(total)
print(row["cat"] / total)
```

`10` and `0.5` come out. There are two things to look at:

- `for token in row` goes through the **keys** of the dictionary, in the order they were written: `cat`, `window`, `rain`. You ask for the value with `row[token]`.
- `/` divides and gives a number with decimals.

The repetition that comes from always choosing the most likely option is explained in our own words from Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), draft of August 19, 2026, §7.6.1. Link only. The text, the table and the program are our own.
