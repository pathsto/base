---
original: 6c76517edf7b
---

It has the solution, in the order of the steps. If you use an assistant, it also helps you review what it answers.

Read one part, compare and fix before going on to the next: a mistake in the tokens changes everything else.

## 1. The tokens

| Merge | Pair | Count | Tie |
| --- | --- | --- | --- |
| 1 | `k`+`a` | 5 | with `m`+`i`, which also has 5. `ka` appears first, in `kamika` |
| 2 | `m`+`i` | 5 | no |
| 3 | `mi`+`ka` | 4 | no |

| Name | Tokens |
| --- | --- |
| `kamika` | `ka mika` |
| `lulu` | `l u l u` |
| `tul` | `t u l` |
| `mikami` | `mika mi` |
| `mika` | `mika` |
| `tumika` | `t u mika` |
| `luk` | `l u k` |

That is 18 tokens. `lukamikat` ends up as `l u ka mika t`: the `k` merges with the `a` that follows it, even though it was on its own in `luk`.

**Objective 1 is “achieved”** if everything matches.

## 2. The table

| Current | Next ones, with their counts | Total | Proportions |
| --- | --- | --- | --- |
| `ka` | `mika` 1 | 1 | 1 |
| `mika` | `<end>` 3, `mi` 1 | 4 | 3/4 and 1/4 |
| `l` | `u` 3, `<end>` 1 | 4 | 3/4 and 1/4 |
| `u` | `l` 2, `<end>` 1, `mika` 1, `k` 1 | 5 | 2/5, 1/5, 1/5 and 1/5 |
| `t` | `u` 2 | 2 | 1 |
| `mi` | `<end>` 1 | 1 | 1 |
| `k` | `<end>` 1 | 1 | 1 |

The counts add up to 18, one per token. `<end>` has no row with counts. Neither do `m`, `i` or `a`: they all ended up inside another token.

**Objective 2 is “achieved”** if the seven rows match, with their counts and proportions. The order of the rows does not matter. The order of the options inside a row does: it decides the ties and the draw.

## 3. The predictions

**From `t`, the most likely:** `t` → `u` → `l` → `u` → `l` → `u`. It writes `tululu` and the limit of 6 tokens cuts it off. It never ends on its own: from `u` it goes to `l` and from `l` it goes back to `u`.

**From `t`, with 0.95 · 0.65 · 0.75 · 0.10**

| Temperature | Step | Totals | Comes out |
| --- | --- | --- | --- |
| 1 | `t`, 0.95 | 1 | `u` |
| 1 | `u`, 0.65 | 0.4 · 0.6 · 0.8 · 1 | `mika` |
| 1 | `mika`, 0.75 | 0.75 · 1 | `mi`, because of the boundary |
| 1 | `mi`, 0.10 | 1 | `<end>` |
| 1/2 | `t`, 0.95 | 1 | `u` |
| 1/2 | `u`, 0.65 | 0.571 · 0.714 · 0.857 · 1 | `<end>` |

With temperature 1 it writes `tumikami`, which is not in the list. With 1/2, `tu`.

**From `l`, with 0.74 · 0.39 · 0.75 · 0.90 · 0.50**

| Temperature | Step | Totals | Comes out |
| --- | --- | --- | --- |
| 1 | `l`, 0.74 | 0.75 · 1 | `u` |
| 1 | `u`, 0.39 | 0.4 · 0.6 · 0.8 · 1 | `l` |
| 1 | `l`, 0.75 | 0.75 · 1 | `<end>`, because of the boundary |
| 1/2 | `l`, 0.74 | 0.9 · 1 | `u` |
| 1/2 | `u`, 0.39 | 0.571 · 0.714 · 0.857 · 1 | `l` |
| 1/2 | `l`, 0.75 | 0.9 · 1 | `u` |
| 1/2 | `u`, 0.90 | 0.571 · 0.714 · 0.857 · 1 | `k` |
| 1/2 | `k`, 0.50 | 1 | `<end>` |

With temperature 1 it writes `lul`. With 1/2, `luluk`.

**Where the ones for temperature 1/2 come from.** In `u`, the squares are 4/25, 1/25, 1/25 and 1/25. They add up to 7/25 and become 4/7, 1/7, 1/7 and 1/7. In `l`, 9/16 and 1/16 become 9/10 and 1/10.

**Objective 3 is “achieved”** if the five names match and so does each step, with its running totals when there is a draw. A difference of 1 in the last decimal is fine.

## 4. Your name

Many work. Check yours like this:

1. Count the letters: up to 12.
2. Split it with the three merges, in order.
3. Add its pairs to the table, with its `<end>`.
4. In the row `u`, `mika` has to have a **higher** count than `l` and than any other. The same count is not enough: `l` is first in the row and wins the tie.
5. In the row `mika`, `<end>` has to stay the highest. In the row `t`, so does `u`.

Two that work:

| Name | Tokens | New row `u` | New row `mika` |
| --- | --- | --- | --- |
| `tumikatumika` | `t u mika t u mika` | `l` 2, `<end>` 1, `mika` 3, `k` 1 | `<end>` 4, `mi` 1, `t` 1 |
| `umikaumika` | `u mika u mika` | `l` 2, `<end>` 1, `mika` 3, `k` 1 | `<end>` 4, `mi` 1, `u` 1 |

One that does not work: `tumika`, repeated. `mika` gets to 2, ties with `l` and the model keeps writing `tululu`. `mika` needs to follow `u` twice in the new name.

**Objective 4 is “achieved”** if your name passes the five points and you wrote the rows that change.

## 5. A program to check, if you like

It is optional. It does the four steps with the functions from classes 2, 3 and 4, slightly shortened. It runs with Python 3 on your machine, with no libraries to install: save it as `robots.py` and use `python3 robots.py`. Change `new` to try your name.

```python
NAMES = ["kamika", "lulu", "tul", "mikami", "mika", "tumika", "luk"]
new = "tumikatumika"

def merge(parts, pair):
    result = []
    i = 0
    while i < len(parts):
        if i + 1 < len(parts) and [parts[i], parts[i + 1]] == pair:
            result.append(parts[i] + parts[i + 1])
            i = i + 2
        else:
            result.append(parts[i])
            i = i + 1
    return result

def tokenize(name, merges):
    parts = list(name)
    for pair in merges:
        parts = merge(parts, pair)
    return parts

def learn(names, amount):
    merges = []
    while len(merges) < amount:
        counts = {}
        for name in names:
            parts = tokenize(name, merges)
            for i in range(len(parts) - 1):
                pair = (parts[i], parts[i + 1])
                counts[pair] = counts.get(pair, 0) + 1
        best = max(counts, key=counts.get)
        merges.append(list(best))
    return merges

def count(names, merges):
    table = {}
    for name in names:
        tokens = tokenize(name, merges) + ["<end>"]
        for i in range(len(tokens) - 1):
            row = table.setdefault(tokens[i], {})
            row[tokens[i + 1]] = row.get(tokens[i + 1], 0) + 1
    return table

def most_likely(table, first):
    written = [first]
    while len(written) < 6:
        row = table[written[-1]]
        following = max(row, key=row.get)
        if following == "<end>":
            return written + ["<end>"]
        written.append(following)
    return written

merges = learn(NAMES, 3)
print(merges, tokenize("lukamikat", merges))
table = count(NAMES, merges)
for token in table:
    print(token, table[token])
print(most_likely(table, "t"))
print(tokenize(new, merges), most_likely(count(NAMES + [new], merges), "t"))
```

`list("tul")` gives `['t', 'u', 'l']`. `max(row, key=row.get)` gives the key with the highest number and, if there is a tie, the first one.

## 6. What to do next

- **All the objectives “achieved”:** the challenge is complete. Keep your work.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and do it again another day, without looking.
- **If you use an assistant and it tells you something else,** find the same fact here and do that calculation again. If you get the same as here, the assistant was wrong.

> **Source:** the names, the tables and the program are our own.
