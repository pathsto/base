---
original: a2ba8d394a15
---
# Notes on three programs

Fictional cases. The notebook has **four wrong notes**.

**Oven.** It says how many minutes a loaf needs according to its weight.

```python
def minutes(kilos):
    if kilos > 2:
        return 90
    return 60
    print("Ready")
print(minutes(2))
```

**Fair.** It adds up the tokens from each stall.

```python
def add_up(tokens):
    total = 0
    for t in tokens:
        total = total + t
    print(total)
total = 10
result = add_up([5, 5, 2])
print(total, result)
```

**Scoreboard.** It adds 5 points and doubles.

```python
def bonus(points):
    points = points + 5
    return points
def final(points):
    return bonus(points) * 2
points = 10
print(final(points))
print(points)
```

- **J.** In the oven, `Ready` does not come out with any weight, because both paths return something before reaching that line.
- **K.** In the oven, `minutes(3)` returns 60, because line 4 is outside the `if` and is always carried out.
- **L.** In the fair, the first thing that comes out is `12`, and the function shows it.
- **M.** In the fair, the `total` on line 6 does not get mixed up with the sum: the function uses another name spelled the same.
- **N.** In the fair, `result` refers to the 12 that the function worked out.
- **O.** In the fair, if line 5 said `return total`, a single line would come out: `10 12`.
- **P.** In the scoreboard, the last output is `15`, because line 2 adds 5 to `points`.
- **Q.** In the scoreboard, if `final` is defined before `bonus`, the program stops with a `NameError`.
- **R.** In the scoreboard, `bonus` can be tested on its own with any number, even if `final` is not written yet.

Write your verdict for each note before making the tables. Then make them and check in Python Tutor. If you cannot open it, the tables are enough. For each error, quote the line and the value that refute it, and write a note you would sign. For each correct one, point to what backs it. Keep your ruling before opening the solution.

The programs and the notes are our own.
