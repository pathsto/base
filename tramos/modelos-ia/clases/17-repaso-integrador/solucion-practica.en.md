---
original: 4b9fa21fd46b
---
# The calculation, the causes and the cases

The outputs come from running the program with Python 3.14.3.

## 1. One prediction from start to finish

4 fit: `seal`, the oldest, goes out, and `holiday` is replaced by `<unknown>`.

| Place | Token | Comparison | Power | Weight | Contribution |
| --- | --- | --- | --- | --- | --- |
| 1 | `octopus` | 3 + 0 = 3 | 8 | 0.5 | (2, 0) |
| 2 | `<unknown>` | 1 + 1 = 2 | 4 | 0.25 | (0, 0.5) |
| 3 | `today` | −1 + 2 = 1 | 2 | 0.125 | (0, 0) |
| 4 | `menu` | 1 + 0 = 1 | 2 | 0.125 | (0, 0) |

The powers add up to 16 and the contributions, to (2, 0.5).

| Output | Score | Power | Probability | Running total |
| --- | --- | --- | --- | --- |
| `crab` | 4 − 0.5 = 3.5 | 11.314 | 0.883 | 0.883 |
| `fish` | −2 + 1 = −1 | 0.5 | 0.039 | 0.922 |
| `<end>` | 0 | 1 | 0.078 | 1 |

- **The most likely one:** `crab`.
- **With 0.90:** `fish`. 0.883 is not greater than 0.90 and 0.922 is. Having only 0.039 does not stop it from coming out.
- **With temperature 1/2:** the squares are 0.780, 0.002 and 0.006. After sharing out, `crab` is at 0.990 and with 0.90 `crab` comes out.
- **Surprise:** with `crab`, 0.18 bits. With `fish`, 4.68. With the table, a nearby value is fine too.
- **`seal` and `holiday`:** `seal` did not arrive, so it weighs nothing. `holiday` arrived without its meaning: it weighs 0.25 and pushes a little towards `fish`, just like any unknown word in that place.

It does not show that the model is always right. It shows what it did with this note.

## 2. The program

```python
        tokens.pop(0)
```

```python
        comparisons.append(key[tokens[i]] + places[i])
```

```text
octopus seal menu -> fish
  go in ['octopus', 'seal', 'menu']
  weights [0.25, 0.5, 0.25] sum [1.0, 2.0]
  scores [0.0, 3.0, 0.0] probabilities [0.1, 0.8, 0.1]
seal octopus holiday today menu -> crab
  go in ['octopus', '<unknown>', 'today', 'menu']
  weights [0.5, 0.25, 0.125, 0.125] sum [2.0, 0.5]
  scores [3.5, -1.0, 0.0] probabilities [0.883, 0.039, 0.078]
```

`tokens.pop(0)` takes out the oldest. With nothing between the parentheses, `pop()` takes out the last one, which is `menu`.

## 3. Three errors, six causes

### Error 1

```text
--- error 1
seal today shift afternoon menu -> crab
  go in ['today', 'shift', 'afternoon', 'menu']
  weights [0.091, 0.182, 0.364, 0.364] sum [0.727, 0.0]
  scores [1.455, -0.727, 0.0] probabilities [0.631, 0.139, 0.23]
seal afternoon menu -> fish
  go in ['seal', 'afternoon', 'menu']
  weights [0.471, 0.059, 0.471] sum [0.118, 1.882]
  scores [-1.647, 3.647, 0.0] probabilities [0.023, 0.905, 0.072]
seal today shift afternoon menu -> fish
  go in ['seal', 'today', 'shift', 'afternoon', 'menu']
  weights [0.291, 0.036, 0.073, 0.018, 0.582] sum [0.036, 1.164]
  scores [-1.091, 2.291, 0.0] probabilities [0.074, 0.769, 0.157]
seal afternoon menu -> fish
  go in ['seal', 'afternoon', 'menu']
  weights [0.471, 0.059, 0.471] sum [0.118, 1.882]
  scores [-1.647, 3.647, 0.0] probabilities [0.023, 0.905, 0.072]
```

| Test | With the window cause (4) | With the draw cause (5) | Does it separate? |
| --- | --- | --- | --- |
| (a) same note, the most likely one | `crab` | `fish` | yes |
| (b) `seal afternoon menu` | `fish` | `fish` | no |

(b) is tempting because it fixes the answer. But with three tokens nothing is cut, and besides you no longer draw: with both causes it comes out right.

With the window cause no animal is left, and `afternoon` leans towards `crab`. With the draw cause, `crab` has 0.074: it comes out about 7 times in 100. Changing the temperature does not bring `seal` back, and a larger window does not prevent an unlikely draw. That is why it matters which one it is.

If (a) gives `crab`, the draw is left weaker, but the window is not proven. With the wrong value for `seal`, (4, 0), and all 5 tokens inside, `crab` also comes out (0.786). To separate those two, (b) is useful: with the window `fish` comes out and with the wrong value, `crab` (0.928). Whether a test is useful depends on which causes it compares.

### Error 2

```text
--- error 2, unknown word
otter today menu -> fish
  go in ['<unknown>', 'today', 'menu']
  weights [0.182, 0.091, 0.727] sum [0.0, 0.364]
  scores [-0.364, 0.727, 0.0] probabilities [0.226, 0.482, 0.291]
plim today menu -> fish
  go in ['<unknown>', 'today', 'menu']
  weights [0.182, 0.091, 0.727] sum [0.0, 0.364]
  scores [-0.364, 0.727, 0.0] probabilities [0.226, 0.482, 0.291]
--- error 2, old data
otter today menu -> fish
  go in ['otter', 'today', 'menu']
  weights [0.471, 0.059, 0.471] sum [0.0, 1.882]
  scores [-1.882, 3.765, 0.0] probabilities [0.018, 0.914, 0.067]
plim today menu -> fish
  go in ['<unknown>', 'today', 'menu']
  weights [0.182, 0.091, 0.727] sum [0.0, 0.364]
  scores [-0.364, 0.727, 0.0] probabilities [0.226, 0.482, 0.291]
```

With **unknown word**, `otter` and `plim` give the same numbers, because both go in as `<unknown>`. With **old data** they do not: `fish` goes from 0.914 to 0.482.

That shows that `otter` is in the vocabulary. It does not show that the data is old: it may have been entered wrongly. To find out you have to look at the training boards.

If you could only see the food, **this test** is not enough: `fish` comes out all four times. You can look at the probabilities or change the text. With `octopus otter menu`, if it is unknown `crab` comes out (0.816), because the octopus decides; with old data `fish` comes out (0.8). Repeating `otter today menu` does not separate them either. Looking up whether `otter` is in the table is valid too, if you have it.

### Error 3

```text
--- error 3
octopus seal menu -> crab
  go in ['octopus', 'seal', 'menu']
  weights [0.444, 0.444, 0.111] sum [1.778, 1.778]
  scores [1.778, 1.778, 0.0] probabilities [0.436, 0.436, 0.127]
seal octopus menu -> crab
  go in ['seal', 'octopus', 'menu']
  weights [0.444, 0.444, 0.111] sum [1.778, 1.778]
  scores [1.778, 1.778, 0.0] probabilities [0.436, 0.436, 0.127]
octopus seal menu -> crab
  go in ['octopus', 'seal', 'menu']
  weights [0.5, 0.25, 0.25] sum [2.0, 1.0]
  scores [3.0, 0.0, 0.0] probabilities [0.8, 0.1, 0.1]
seal octopus menu -> fish
  go in ['seal', 'octopus', 'menu']
  weights [0.5, 0.25, 0.25] sum [1.0, 2.0]
  scores [0.0, 3.0, 0.0] probabilities [0.1, 0.8, 0.1]
```

With **no place**, both animals have the same weight and the foods tie. `crab` comes out because it is first in the table. When you swap the note, no number changes. **Reversed**, the model does use the order, but it gives more weight to the first animal: when you swap the note it goes to `fish`.

Another cause that is valid: the value of `seal` is wrong and points to `crab`, (4, 0). With that one, swapping the note does not change the food either, so that test does not separate it from “no place” if you only look at what comes out. `seal today menu` does: no place gives `fish`, and with the wrong value, `crab`. One more: the foods are swapped, `octopus` with (0, 4) and `seal` with (4, 0). It gives the same numbers as `reversed_places` in both notes. A note with a single animal separates them: with `octopus menu`, reversed gives `crab` and swapped, `fish`.

An unlucky draw does not explain this error, because the most likely one was chosen.

## 4. Five loose cases

**A. Pencil.** I want to know how wrong it is: average surprise. Pencil: (3 + 2 + 1 + 2) / 4 = 2. Ink: (1 + 1 + 5 + 2) / 4 = 2.25. Place 3 decides it: without it, Ink is ahead, 1.333 against 2.333. Averaging the probabilities leads to the wrong choice: it gives 0.281 for Pencil and 0.320 for Ink. They are only four places, so it is not enough to prefer one in general.

**B.** The table of places goes from 12 × 5 = 60 to 120 numbers: double. The table of vectors stays at 800 × 5 = 4000. The comparisons go from 12 × 13 / 2 = 78 to 24 × 25 / 2 = 300, almost four times. The most common mistake is doubling everything.

**C.** It gets 40 out of 50 right, 80%. The 95% it states does not go into the calculation. If a mistake takes away 5, it makes no difference at 83%: it is better not to, 40 − 5 × 10 = −10. If it takes away 2, it makes no difference at 67%: let it answer, 40 − 2 × 10 = 20. With 5, the 80% is close to the balance point: another 50 answers could change it.

**D.** It is not enough. They took away a permission, but not the one this request uses: it can still delete. The comment reaches the model as text and nothing guarantees that it will not follow it. I would change what it can do: let it only propose the deletion and have a person approve it seeing the photo. Taking away deletion is valid too. Keeping a copy helps to recover it, but does not stop it from being deleted.

**E.** `buzz` comes out eight times and the limit cuts it: 5 beats 3 at each step. Drawing, “buzz buzz” and `<end>` is 5/8 × 3/8 = 15/64, about 23 in 100. The most common mistake is adding the two parts.

## 5. What to review

This one is yours. It is useful if it names a specific exercise and a way to know that it came out, such as “redo the draw in class 4 without looking and get all six outputs to match”.

All the material is our own.
