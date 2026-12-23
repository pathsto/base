---
original: 7d381aabe785
---
# Counting neighbors in Python

To turn the procedure into a program you need four things you may not have used: going through a string, asking for an element by its position, keeping one dictionary inside another and going through a dictionary.

## Splitting a text

A `for` also goes through a string. It does one round per character, and the space counts as one.

```python
pieces = []
for letter in "banana":
    pieces.append(letter)
print(pieces)
print(len(pieces))
```

It prints `['b', 'a', 'n', 'a', 'n', 'a']` and `6`. `len` says how many elements a list has.

## Asking by position

Positions are counted **from 0**. With that list, `pieces[0]` is `'b'`, `pieces[1]` is `'a'` and `pieces[5]` is the last one. `pieces[6]` does not exist: the program stops with an `IndexError`.

Two neighbors are `pieces[i]` and `pieces[i + 1]`. To look at every pair, `i` goes up one at a time and stops **before** running out of neighbors:

```python
i = 0
while i + 1 < len(pieces):
    print(pieces[i], pieces[i + 1])
    i = i + 1
```

Five lines come out: `b a`, `a n`, `n a`, `a n` and `n a`. With six pieces there are five pairs.

## A dictionary inside another

We want to ask “how many times was this `a` followed by an `n`?”. The count goes in `counts[current][following]`: the first key leads to another dictionary, and the second one, to the number.

```python
counts = {}
counts["a"] = {}
counts["a"]["n"] = 0
counts["a"]["n"] = counts["a"]["n"] + 1
print(counts)
```

It prints `{'a': {'n': 1}}`. Lines 2 and 3 are needed because adding 1 to a key that does not exist gives a `KeyError`. In the program they are done only if the key is missing: `if current not in counts:` means “if `current` is not among the keys”.

## Going through a dictionary

A `for` over a dictionary does one round per **key**, in the order in which they were created. The value is asked for separately. This is the complete table for `banana`:

```python
counts = {"b": {"a": 1}, "a": {"n": 2}, "n": {"a": 2}}
total = 0
for current in counts:
    for following in counts[current]:
        print(current, following, counts[current][following])
        total = total + counts[current][following]
print("Sum:", total)
```

```text
b a 1
a n 2
n a 2
Sum: 5
```

The inner `for` starts again for each `current`. The sum is 5, the five pairs.

## Complete the reason

Copy onto your sheet and complete:

- With `pieces = ["ban", "ana"]`, `len(pieces)` is ____, and not 6, because ____.
- With the six letters of `banana`, if the condition were `while i < len(pieces):`, the program would stop with `i` at ____, because ____.
- With `pieces = ["a"]`, the `while` does ____ rounds and the sum has to be ____.
- In the table for `banana`, `for x in counts["a"]:` gives `x` the value ____, and not 2, because ____.

Keep your answers for the check.

> **Source:** the rules of Python are explained in our own words from [The Python Tutorial, sections 3.1.2 and 3.1.3](https://docs.python.org/3.14/tutorial/introduction.html#text) and [5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries), and from [Built-in Types, `dict`](https://docs.python.org/3.14/library/stdtypes.html#mapping-types-dict), by the Python Software Foundation. Link only. The programs and outputs are our own.
