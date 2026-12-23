---
original: 95a571cbf7ef
---
# Drawing according to the proportions

The second rule does the same as the cup: options with a larger proportion come out more often, but the others can come out too. To be able to repeat the calculation, instead of slips we use numbers between 0 and 1. The 0 can come out; the 1 cannot.

## From a number to an option

Place the proportions of the row one after another and keep adding. The `the` row looks like this:

| Option | Proportion | Sum so far | It gets the numbers |
| --- | --- | --- | --- |
| `cat` | 0.5 | 0.5 | from 0 up to just before 0.5 |
| `window` | 0.3 | 0.8 | from 0.5 up to just before 0.8 |
| `rain` | 0.2 | 1 | from 0.8 up to just before 1 |

**The rule: choose the first option whose sum is greater than the number.** With 0.62, the sum for `cat` is not enough, because 0.5 is not greater than 0.62. The one for `window` is. `window` comes out.

**What about the boundary?** With exactly 0.5, `window` comes out: 0.5 is not greater than 0.5. The number at the boundary always belongs to the option that follows. That way each number belongs to just one option.

## A whole sentence

Each choice uses up one number from the list, even if the row has a single option. The sentence ends with `<end>` or when it reaches 8 words. The list is 0.30 · 0.71 · 0.50 · 0.90 · 0.10 · 0.80 · 0.20. The first steps are solved:

| Current | Number | Sums in the row | Comes out |
| --- | --- | --- | --- |
| `the` | 0.30 | 0.5 · 0.8 · 1 | `cat` |
| `cat` | 0.71 | 0.6 · 1 | `sleeps` |
| `sleeps` | 0.50 | 0.5 · 1 | `and`, by the boundary rule |
| `and` | 0.90 | 1 | `watches` |
| `watches` | 0.10 | 0.75 · 1 | ____ |
| ____ | 0.80 | ____ | ____ |
| ____ | 0.20 | ____ | ____ |

Copy the last three rows and complete them. Then check whether the sentence that came out is among the six in the text. Keep your answer for the check.

## Where the numbers come from

The **standard library** is what already comes with Python. One of its parts is called `random`, and you have to ask for it with `import`:

```python
import random
chance = random.Random(5)
print(round(chance.random(), 3))
print(round(chance.random(), 3))
other = random.Random(5)
print(round(other.random(), 3))
```

This comes out:

```text
0.623
0.742
0.623
```

- `random.Random(5)` builds a **generator**. The 5 is the **seed**: the number that fixes where it starts.
- Each `chance.random()` gives the next number, from 0 and always less than 1.
- `round(x, 3)` rounds to 3 decimals, only to show it.
- `other` was built with the same seed, so it starts again with the same number.

The numbers look random, but they come from a calculation. Python promises that `random()` will keep giving the same list for the same seed in future versions, if the same way of seeding is used.

**The seed repeats the draw. It does not improve it.** No seed knows more than another. If you try several and keep the sentence you liked, you did the choosing: the model is the same. And what is repeated is the list of numbers. If the table changes, that same list can give another sentence.

Drawing according to the proportions is explained in our own words from Jurafsky and Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §3.4 and §7.6.2. What Python promises is in [random, “Notes on Reproducibility”](https://docs.python.org/3.14/library/random.html#notes-on-reproducibility), from the Python Software Foundation. Links only. The examples and the list of numbers are our own.
