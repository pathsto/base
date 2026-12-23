---
original: 1e6653050c17
---
# From the table to the sentence

**Allowed help: documentation.** The three readings, a calculator with square root and the [`random` page](https://docs.python.org/3.14/library/random.html). Predictions are done without help. The texts and cases are fictional.

**Rules for the whole practice.** The table below is used. The sentence is cut at 8 words, counting the first one; `<end>` is not counted. Each choice uses up one number. If there is a tie for the most likely one, the first in the row is chosen. Calculations are rounded to 3 decimals, and a difference in the last one is fine.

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

**When comparing**, stop at the first difference and do not erase your prediction. Close each part with something your tests do not show.

**You can do it in several sessions.** Good places to stop: when you finish part 3 and when you finish part 4.

## 1. Always the most likely one (15 min)

- Turn the eight rows into proportions. Check that each one adds up to 1.
- Write the sentence that comes out with the most-likely rule if you start from `the`, from `rain` and from `and`.
- For each one, note whether it ended with `<end>` or was cut by the limit.
- Change **a single count** in the table so that the sentence starting from `the` ends on its own. Write the new sentence.

**To pick up again:** keep the proportions. You use them in parts 2 and 3.

## 2. Draw with a list (25 min)

Start both from `the`, with the proportions unchanged.

- **List A:** 0.12 · 0.65 · 0.55 · 0.30 · 0.20 · 0.50 · 0.05
- **List B:** 0.85 · 0.50 · 0.90 · 0.45 · 0.60 · 0.75 · 0.30

For each list make a table with four columns: current, number, sums in the row and what comes out.

- Mark the steps where you used the boundary rule.
- Which one ended with `<end>` and which one was cut by the limit?
- Is either sentence in the text from the first reading? What does that tell you?

**To pick up again:** keep both tables at hand. In part 3 you draw again with the same lists.

## 3. Change the temperature (35 min)

1. Work out the `cat` row and the `watches` row with temperature 1/2 and with temperature 2. Write the squares or the roots, the sum and the result of dividing. You already have the `the` row from the reading: with 1/2 it gives 0.658, 0.237 and 0.105; with 2 it gives 0.415, 0.322 and 0.263.
2. Which rows do not change at any temperature? Say why without doing the calculation.
3. Write the running sums of `the`, `cat` and `watches` at each temperature.
4. **Predict before drawing:** of the four combinations (list A or B, temperature 1/2 or 2), which ones will give a sentence different from the one in part 2? Write why in one line.
5. Do the four draws and compare.

**If a row does not add up to 1**, check whether you divided by the new sum. It may give 0.999 or 1.001 because of rounding.

**To pick up again:** keep the six sentences: two from part 2 and four from this one. They are the reference for the program.

## 4. Repeat it with a program (35 min)

**Where to run it.** If you have Python 3 on your machine, copy the program into a text file, `choose.py`, and run `python3 choose.py` in a terminal opened in that folder. On Windows it is usually `py choose.py`. Nothing else needs to be installed. **If you do not have Python**, use the console at [python.org/shell](https://www.python.org/shell/): type one function at a time and press *Enter* on an empty line to close it. **If you cannot use either**, fill in the gaps on paper and compare with the solution, which has the outputs. Write down that you did not run it.

Two things are missing, marked with `____`. Fill them in before running.

```python
import random
counts = {
    "the": {"cat": 5, "window": 3, "rain": 2},
    "cat": {"watches": 3, "sleeps": 2},
    "watches": {"the": 3, "<end>": 1},
    "window": {"<end>": 3},
    "rain": {"<end>": 1, "wets": 1},
    "sleeps": {"<end>": 1, "and": 1},
    "and": {"watches": 1},
    "wets": {"the": 1},
}
def proportions(row):
    total = 0
    for token in row:
        total = total + row[token]
    parts = {}
    for token in row:
        parts[token] = row[token] / total
    return parts
def change(parts, temperature):
    new = {}
    for token in parts:
        new[token] = parts[token] ** (1 / temperature)
    return ____
def draw(parts, number):
    running = 0
    for token in parts:
        running = running + parts[token]
        if ____:
            return token
    return token
def generate(table, first, numbers, temperature):
    sentence = [first]
    current = first
    for number in numbers:
        parts = change(proportions(table[current]), temperature)
        current = draw(parts, number)
        sentence.append(current)
        if current == "<end>":
            return sentence
    return sentence
def random_list(seed, quantity):
    chance = random.Random(seed)
    numbers = []
    while quantity > 0:
        numbers.append(chance.random())
        quantity = quantity - 1
    return numbers
list_a = [0.12, 0.65, 0.55, 0.30, 0.20, 0.50, 0.05]
list_b = [0.85, 0.50, 0.90, 0.45, 0.60, 0.75, 0.30]
print(generate(counts, "the", list_a, 1))
print(generate(counts, "the", list_b, 1))
```

The last `return token` in `draw` is there because of rounding: if the proportions add up to barely less than 1 and the number falls just above, it returns the last option. For the same reason, if you try another table and the number falls exactly on a boundary, the program may give the neighboring option: for Python, `0.1 + 0.2` ends up just above 0.3. It does not happen with the lists in this practice.

The limit of 8 words is the first one plus the 7 numbers in the list.

1. **Against your calculations.** Run lists A and B with temperatures 1, 0.5 and 2. They have to give your six sentences. If one does not match, look at the first token that differs and redo that row by hand.
2. **With a seed.** Add this. The numbers for seed 5, rounded, are 0.623 · 0.742 · 0.795 · 0.942 · 0.740 · 0.922 · 0.029. Predict the sentence with temperature 1 and with 0.5 before running it. Run it twice.

   ```python
   print(generate(counts, "the", random_list(5, 7), 1))
   print(generate(counts, "the", random_list(5, 7), 0.5))
   ```

3. **Many draws.** Add this function and count 1000 draws from the `the` row with seeds 1 and 2, and temperatures 1, 0.5 and 2. First, write how many times you expect `cat` at each temperature.

   ```python
   def count(row, temperature, seed):
       chance = random.Random(seed)
       parts = change(proportions(row), temperature)
       times = {}
       for token in parts:
           times[token] = 0
       draws = 0
       while draws < 1000:
           token = draw(parts, chance.random())
           times[token] = times[token] + 1
           draws = draws + 1
       return times
   print(count(counts["the"], 1, 1))
   ```

4. Is either of the two seeds better? Answer with your numbers.

**If Python reports an error**, check the colons, the parentheses and the spaces on that line and on the one above. A `KeyError` means that token has no row in the table.

**To pick up again:** keep the program. In part 5 the table changes, not the functions.

## 5. The library notice (20 min)

A neighborhood library has a program that completes sentences with a table of pairs taken from its old and new notices. **Today the loan lasts fifteen days.**

```python
notices = {
    "loan": {"lasts": 9},
    "lasts": {"seven": 6, "fifteen": 3},
    "seven": {"days": 6},
    "fifteen": {"days": 3},
    "days": {"<end>": 9},
}
```

The report says: “We lowered the temperature to 1/2 so it does not make things up. We ran it 20 times with seed 8 and all 20 times it answered *loan lasts fifteen days*. It is always right. It is approved for the front desk”.

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** save your verdict before opening the solution and write down what you expect it to confirm or contradict.

The texts, tables, programs and cases are our own.
