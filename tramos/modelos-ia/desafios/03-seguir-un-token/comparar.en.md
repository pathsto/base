---
original: d8bb4d43f63b
---

It has the solution, in the order of the steps. If you use an assistant, it also helps you review what it answers.

Read one part, compare and fix before going on to the next: if the text that gets in is not this one, everything else changes.

## 1. What gets in

- The limit is 7 − 3 = **4**. The full request has 2 + 1 + 2 + 1 = 6 tokens and does not fit.
- The oldest message, `hail frost`, comes out whole. That leaves 4 tokens, which just fit.
- The model receives `wind` (place 1), `dry` (2), `hail` (3) and `now` (4).
- Pairs: 4 × 5 / 2 = **10**. With all six tokens it would be 6 × 7 / 2 = **21**.

If you compared 6 with 7, you missed the reserve.

**Objective 1 is “achieved”** if the four points match.

## 2. The answer

| Place | Token | Entry | Key | Value | Comparison | Power | Weight |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `wind` | (0, 2) | (2, 0) | (0, 0) | 2 | 4 | 0.5 |
| 2 | `dry` | (−2, 2) | (0, 0) | (−4, 0) | 0 | 1 | 0.125 |
| 3 | `hail` | (1, −1) | (0, 0) | (2, 0) | 0 | 1 | 0.125 |
| 4 | `now` | (0, 1) | (1, 0) | (0, 0) | 1 | 2 | 0.25 |

- The query of `now` is (1, 0). The powers add up to 8.
- The average is 0.125 × (−4, 0) + 0.125 × (2, 0) = (−0.25, 0). Adding the entry of `now`, the sum is **(−0.25, 1)**.
- Unit A: −0.25 + 1 − 2 = −1.25, so it gives **0**. Unit B: 0.25 + 2 − 1 = **1.25**.
- Scores: `cover` 0, `water` 1.25 and `<end>` 0.
- Probabilities: 0.228, **0.543** and 0.228. It answers **`water`**.

**Objective 2 is “achieved”** if each step matches. The probabilities can stay written as powers if it is clear which one is highest.

## 3. The two changes

These are all the possible one-word changes. “Sum” is the first number of the sum; the second one is always 1.

| Text | Comparisons | Weights | Sum | A and B | Answer |
| --- | --- | --- | --- | --- | --- |
| `dry` dry hail now | 0, 0, 0, 1 | 0.2 · 0.2 · 0.2 · 0.4 | −1.2 | 0 and 2.2 | `water` 0.697 |
| `hail` dry hail now | 3, 0, 0, 1 | 0.667 · 0.083 · 0.083 · 0.167 | 1.167 | 0.167 and 0 | **`cover`** 0.359 |
| `frost` dry hail now | 4, 0, 0, 1 | 0.8 · 0.05 · 0.05 · 0.1 | 3.1 | 2.1 and 0 | **`cover`** 0.682 |
| wind `wind` hail now | 2, 2, 0, 1 | 0.364 · 0.364 · 0.091 · 0.182 | 0.182 | 0 and 0.818 | `water` 0.469 |
| wind `hail` hail now | 2, 3, 0, 1 | 0.267 · 0.533 · 0.067 · 0.133 | 1.2 | 0.2 and 0 | **`cover`** 0.365 |
| wind `frost` hail now | 2, 4, 0, 1 | 0.174 · 0.696 · 0.043 · 0.087 | 2.870 | 1.870 and 0 | **`cover`** 0.646 |
| wind dry `wind` now | 2, 0, −1, 1 | 0.533 · 0.133 · 0.067 · 0.267 | −0.533 | 0 and 1.533 | `water` 0.591 |
| wind dry `dry` now | 2, 0, −3, 1 | 0.561 · 0.140 · 0.018 · 0.281 | −0.632 | 0 and 1.632 | `water` 0.608 |
| wind dry `frost` now | 2, 0, 1, 1 | 0.444 · 0.111 · 0.222 · 0.222 | 0.444 | 0 and 0.556 | `water` 0.424 |

- **For change X** the five that stay at `water` work. **For Y**, the four that go to `cover`.
- **The place counts.** `frost` in places 1 or 2 flips the answer and in place 3 it does not. There the position takes 1 off the comparison instead of adding 2, and it weighs 0.222 instead of about 0.7 or 0.8.

**Objective 3 is “achieved”** if your two changes are in the table, in the right row, and your numbers match.

## 4. The explanation

It is not so in this case. An answer that is enough:

> `wind` weighs the most, 0.5, but its value is (0, 0): it contributes 0.5 × 0 = 0. `dry` weighs 0.125 and contributes 0.125 × (−4) = −0.5. `hail` weighs the same and contributes 0.25. The sum ends up at −0.25 because of `dry`. That takes unit A further from its threshold and raises what B gives, and B is the one for `water`.

- **Where the weight of `wind` comes in.** It contributes nothing, but it takes half of the share and shrinks what the others contribute. With `dry` in its place, `water` goes up from 0.543 to 0.697.
- **What you cannot say.** That a high weight never matters. In `frost dry hail now`, the one that weighs the most does decide. It holds for each text, and you check it with the calculation.

**Objective 4 is “achieved”** if you said no and gave the weight and the contribution of each word. If `now` is missing, that is fine too. “Weight is not everything”, with no numbers, is not enough.

## 5. A program to check, if you like

It is optional. It runs with Python 3 on your machine, with no libraries to install: save it as `greenhouse.py` and use `python3 greenhouse.py`. Change the text in the last line. It works for texts of up to 4 tokens that end in `now`.

```python
vectors = {"dry": [-2, 0], "frost": [2, 0], "hail": [1, 0], "wind": [0, 0], "now": [0, 1]}
positions = [[0, 2], [0, 2], [0, -1], [0, 0]]
query = [[0, 1], [1, 0]]
key = [[1, 0], [1, 0]]
value = [[2, 0], [0, 0]]
units = [[1, 1], [-1, 2]]
thresholds = [2, 1]
output = {"cover": [1, 0], "water": [0, 1], "<end>": [0, 0]}

def pass_through(v, table):
    return [v[0] * table[0][0] + v[1] * table[1][0], v[0] * table[0][1] + v[1] * table[1][1]]

def compare(a, b):
    return a[0] * b[0] + a[1] * b[1]

def share(scores):
    total = 0
    for s in scores:
        total = total + 2 ** s
    parts = []
    for s in scores:
        parts.append(2 ** s / total)
    return parts

def short(numbers):
    result = []
    for n in numbers:
        result.append(round(n, 3))
    return result

def follow(text):
    entries = []
    for token in text.split():
        v = vectors[token]
        place = positions[len(entries)]
        entries.append([v[0] + place[0], v[1] + place[1]])
    question = pass_through(entries[-1], query)
    comparisons = []
    for e in entries:
        comparisons.append(compare(question, pass_through(e, key)))
    weights = share(comparisons)
    total = entries[-1]
    for i in range(len(entries)):
        given = pass_through(entries[i], value)
        total = [total[0] + weights[i] * given[0], total[1] + weights[i] * given[1]]
    results = []
    for i in range(2):
        results.append(max(0, compare(total, units[i]) - thresholds[i]))
    scores = []
    for answer in output:
        scores.append(compare(results, output[answer]))
    print(text)
    print("  comparisons", comparisons, "weights", short(weights), "sum", short(total))
    print("  units", short(results), "cover, water and <end>:", short(share(scores)))

follow("wind dry hail now")
```

## 6. What to do next

- **All the objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and do it again another day, without looking.
- **If you use an assistant and it tells you something else,** find the same fact here and do that calculation again. If you get the same as here, the assistant was wrong.

> **Source:** the model, the tables and the program are our own.
