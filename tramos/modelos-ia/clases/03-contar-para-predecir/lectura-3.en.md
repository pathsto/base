---
original: 2a88a599e799
---
# One row per token

To count words, one number per key was enough. Now each token needs **its own row of counts**. This is the second new thing: a dictionary whose values are other dictionaries.

```python
counts = {"it": {"rains": 2, "blows": 1}, "and": {"it": 2}}
print(counts["it"])
print(counts["it"]["blows"])
```

`{'rains': 2, 'blows': 1}` and `1` come out. You read it from left to right: `counts["it"]` is the row for `it`, and `["blows"]` looks inside that row. The order is always **`counts[current][following]`**: first the one that already came out, then the one that came after it.

## Counting the pairs

Fictional case. The list already has the end in place.

```python
tokens = ["it", "rains", "and", "it", "blows", "<end>"]
counts = {}
for token in tokens:
    counts[token] = {}
current = ""
for following in tokens:
    if current != "":
        row = counts[current]
        if following in row:
            row[following] = row[following] + 1
        else:
            row[following] = 1
    current = following
for token in counts:
    print(token, counts[token])
```

**First loop: an empty row for each token.** `it` appears twice, so its row is created and then overwritten with another empty one. Nothing is lost, because no pair has been counted yet.

**Second loop: the pairs.** To form a pair you need to remember the token from the previous round. That is what `current` stores.

- It starts as `""`, the empty string, which means “there has not been one yet”. `split` never returns an empty token, so it is not confused with one.
- `row = counts[current]` does not copy the row. `row` and `counts[current]` are two names for the same dictionary, so adding in `row` changes the table.
- The `if following in row` is the usual one: add 1 if the key is there, create it with 1 if not.
- `current = following` goes **at the end** of the round and outside the `if`. What was just the next one becomes the current one of the next round.

| Round | `current` | `following` | What changes |
| --- | --- | --- | --- |
| 1 | `""` | `it` | nothing: there is no pair |
| 2 | `it` | `rains` | `counts["it"]["rains"]` becomes 1 |
| 3 | `rains` | `and` | `counts["rains"]["and"]` becomes 1 |
| 4 | `and` | `it` | `counts["and"]["it"]` becomes 1 |
| 5 | `it` | `blows` | `counts["it"]["blows"]` becomes 1 |
| 6 | `blows` | `<end>` | `counts["blows"]["<end>"]` becomes 1 |

There are 6 tokens and 5 pairs.

**Third loop: showing.** A `for` over a dictionary gives its **keys**, one per round, in the order in which they were created. With the key you ask for the value:

```text
it {'rains': 1, 'blows': 1}
rains {'and': 1}
```

Three lines are missing. Write them on your sheet before going on. Look at the table to decide what is in the row for `<end>`.

## What is not there

`counts["it"]["it"]` stops the program with `KeyError: 'it'`: the row exists, but that pair did not appear. Only the pairs that appeared are stored. In a table drawn on paper there would be a cell with 0.

Keep your three lines for the check.

> **Sources.** The Python rules are explained in our own words from [The Python Tutorial, section 5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries), and [Built-in Types, `dict`](https://docs.python.org/3.14/library/stdtypes.html#mapping-types-dict), by the Python Software Foundation. Link only. The program, the table and the examples are our own.
