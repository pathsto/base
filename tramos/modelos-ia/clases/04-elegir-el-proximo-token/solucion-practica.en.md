---
original: f829b437e474
---
# Sentences, rows and a report that repeats itself

The outputs come from running the program with Python 3.14.3. With 3.9.6, 3.11.11, 3.12.8 and 3.13 the same came out.

## 1. Always the most likely one

| Row | Proportions |
| --- | --- |
| `the` | `cat` 0.5 · `window` 0.3 · `rain` 0.2 |
| `cat` | `watches` 0.6 · `sleeps` 0.4 |
| `watches` | `the` 0.75 · `<end>` 0.25 |
| `rain` | `<end>` 0.5 · `wets` 0.5 |
| `sleeps` | `<end>` 0.5 · `and` 0.5 |
| `window`, `and`, `wets` | a single option, with 1 |

- From `the`: the cat watches the cat watches the cat. The limit cut it.
- From `rain`: rain. There is a tie and `<end>` comes first.
- From `and`: and watches the cat watches the cat watches. The limit cut it.

**A single count.** There are several answers. Yours is valid if, when you redo the sentence with the changed table, you reach `<end>` before 8 words. For example:

- `watches` → `<end>` goes from 1 to 4: “the cat watches” comes out. 3 is not enough: it ties with `the`, which comes first.
- `cat` → `sleeps` goes from 2 to 4: “the cat sleeps” comes out, because of the tie in `sleeps`.
- `the` → `window` goes from 3 to 6: “the window” comes out.

It does not show: that a limit of 8 is the best one. It only ensures that the sentence is cut.

## 2. Draw with a list

**List A.** It ends with `<end>`: “the cat sleeps and watches the window”.

| Current | Number | Sums | Comes out |
| --- | --- | --- | --- |
| `the` | 0.12 | 0.5 · 0.8 · 1 | `cat` |
| `cat` | 0.65 | 0.6 · 1 | `sleeps` |
| `sleeps` | 0.55 | 0.5 · 1 | `and` |
| `and` | 0.30 | 1 | `watches` |
| `watches` | 0.20 | 0.75 · 1 | `the` |
| `the` | 0.50 | 0.5 · 0.8 · 1 | `window`, by the boundary |
| `window` | 0.05 | 1 | `<end>` |

**List B.** The limit cuts it: “the rain wets the cat sleeps and watches”.

| Current | Number | Sums | Comes out |
| --- | --- | --- | --- |
| `the` | 0.85 | 0.5 · 0.8 · 1 | `rain` |
| `rain` | 0.50 | 0.5 · 1 | `wets`, by the boundary |
| `wets` | 0.90 | 1 | `the` |
| `the` | 0.45 | 0.5 · 0.8 · 1 | `cat` |
| `cat` | 0.60 | 0.6 · 1 | `sleeps`, by the boundary |
| `sleeps` | 0.75 | 0.5 · 1 | `and` |
| `and` | 0.30 | 1 | `watches` |

The sentence from list A is in the text. The one from B is not: all its pairs are there, but nobody wrote that sentence. The program does not copy whole sentences; it chains pairs.

It does not show: how often each sentence comes out. These are two lists.

## 3. Change the temperature

| Row | T | Squares or roots | Sum | You get |
| --- | --- | --- | --- | --- |
| `cat` | 1/2 | 0.36 · 0.16 | 0.52 | 0.692 · 0.308 |
| `cat` | 2 | 0.775 · 0.632 | 1.407 | 0.551 · 0.449 |
| `watches` | 1/2 | 0.5625 · 0.0625 | 0.625 | 0.9 · 0.1 |
| `watches` | 2 | 0.866 · 0.5 | 1.366 | 0.634 · 0.366 |

**What does not change:** the rows with a single option, which stay at 1, and `rain` and `sleeps`: two equal numbers give equal squares and equal roots.

| Row | Sums with T 1/2 | Sums with T 1 | Sums with T 2 |
| --- | --- | --- | --- |
| `the` | 0.658 · 0.895 · 1 | 0.5 · 0.8 · 1 | 0.415 · 0.737 · 1 |
| `cat` | 0.692 · 1 | 0.6 · 1 | 0.551 · 1 |
| `watches` | 0.9 · 1 | 0.75 · 1 | 0.634 · 1 |

| List | T | Sentence | Did it change? |
| --- | --- | --- | --- |
| A | 1/2 | the cat watches the cat watches the cat | yes: 0.65 is below 0.692 |
| A | 2 | the cat sleeps and watches the window `<end>` | no |
| B | 1/2 | the window `<end>` | yes: 0.85 is below 0.895 |
| B | 2 | the rain wets the window `<end>` | yes: 0.45 is no longer below 0.415 |

The sentence changes only if some number falls on the other side of a boundary that moved. From there everything can be different, because the next row is another one.

It does not show: that temperature 1/2 gives shorter or longer sentences. In A it was cut by the limit and in B it ended right away.

## 4. Repeat it with a program

The gaps: `return proportions(new)` and `if number < running:`.

**Against your calculations.** With temperature 1 this comes out:

```text
['the', 'cat', 'sleeps', 'and', 'watches', 'the', 'window', '<end>']
['the', 'rain', 'wets', 'the', 'cat', 'sleeps', 'and', 'watches']
```

The other four are the ones in the table in part 3. These lists uncover two common errors:

- With `<=` instead of `<`, list B with temperature 1 gives `['the', 'rain', '<end>']`: the 0.50 stayed with `<end>`.
- If `change` returns `new` without dividing again, list A with temperature 2 gives `['the', 'cat', 'watches', 'the', 'cat', 'watches', 'the', 'cat']`.

**With seed 5.** The same comes out both times you run it:

```text
['the', 'window', '<end>']
['the', 'cat', 'sleeps', 'and', 'watches', 'the', 'rain', '<end>']
```

The list of numbers is the same. With temperature 1, 0.623 falls in `window`; with 1/2, in `cat`.

**Many draws.** What you would expect for `cat` is around 500, 658 and 415.

| Temperature | Seed | `cat` | `window` | `rain` |
| --- | --- | --- | --- | --- |
| 1 | 1 | 473 | 309 | 218 |
| 1 | 2 | 496 | 304 | 200 |
| 0.5 | 1 | 640 | 248 | 112 |
| 0.5 | 2 | 660 | 225 | 115 |
| 2 | 1 | 397 | 320 | 283 |
| 2 | 2 | 400 | 343 | 257 |

**Neither seed is better.** Seed 2 came closer to what was expected at all three temperatures. Those are not three tests: each seed uses the same 1000 numbers all three times. The result describes those numbers. The table is the same, and the seed does not know which row is going to be drawn from.

It does not show: that another seed will not give a result further away.

## 5. The library notice

**I would reject it.** There are two reasons, and each is enough on its own:

1. **Twenty runs with the same seed are just one.** The list of numbers is identical, so the sentence is too. It does not say how often it is right.
2. **Lowering the temperature made the chances worse.** In the `lasts` row, `fifteen` has 3/9 = 0.333. With temperature 1/2 the squares are 0.444 and 0.111, they add up to 0.555 and `fifteen` ends at 0.2. What is repeated most is “seven”, which is false today.

The test: 20 different seeds, from 1 to 20, looking at whether the sentence says `fifteen`. With temperature 1/2 it was right 5 out of 20 times; with temperature 1, 10 out of 20. Twenty is too few for a firm figure. With `count(notices["lasts"], 0.5, 1)`, `fifteen` comes out 218 times out of 1000; with temperature 1, 354.

```python
seed = 1
right = 0
while seed <= 20:
    if "fifteen" in generate(notices, "loan", random_list(seed, 7), 0.5):
        right = right + 1
    seed = seed + 1
print(right)
```

`"fifteen" in` a list asks whether that element is there. `5` comes out.

**What would help:** taking out the expired notices and counting again. The problem is in the data, not in the draw.

What I would sign: “Rejected. With temperature 1/2 it says *fifteen* about 1 in every 5 times. Repeating seed 8 adds no evidence. It will be evaluated again with a table made only from current notices”.

A condition is also valid: use it only once the expired notices are taken out and the counts are redone. If the expired ones are those that say “seven”, `lasts` is left with a single option, `fifteen`, and it always comes out, with any seed and any temperature. Trying different seeds is needed if some row in the new table still has several options. A condition that only asks for another seed or another temperature is not valid: none of the three temperatures puts `fifteen` above `seven`.

Limit: this holds for this table. It does not say what happens with other questions at the desk.

The texts, tables and programs are our own.
