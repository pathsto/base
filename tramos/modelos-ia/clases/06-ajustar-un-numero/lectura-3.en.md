---
original: f2981f700d82
---
# The program and the size of the step

## Surprise without a table

Python comes with the **base-2 logarithm**. `math.log2(x)` says which number 2 has to be raised to in order to reach x: `math.log2(8)` gives `3.0`, because 2 × 2 × 2 = 8. With numbers less than 1 it gives a negative one: `math.log2(0.25)` gives `-2.0`, because 1 has to be halved twice. The surprise is that number with its sign changed.

```python
import math

def surprise(p):
    return -math.log2(p)

print(surprise(0.5), surprise(0.25))
print(round(surprise(0.7), 3))
```

```text
1.0 2.0
0.515
```

These are the values in the table. `import math` goes only once, at the top: it brings in the math functions that come with Python. `round(x, 3)` rounds to three decimals. With 0 there is no result: `math.log2(0)` stops the program with a `ValueError`.

## The whole adjustment

```python
import math

def surprise(p):
    return -math.log2(p)

def average(p, cold, hot):
    total = cold * surprise(p) + hot * surprise(1 - p)
    return total / (cold + hot)

def adjust(p, step, cold, hot):
    moves = 0
    going = True
    while going:
        best = p
        for neighbor in [round(p + step, 4), round(p - step, 4)]:
            if neighbor > 0 and neighbor < 1:
                if average(neighbor, cold, hot) < average(best, cold, hot):
                    best = neighbor
        if best == p:
            going = False
        else:
            p = best
            moves = moves + 1
    return [p, moves]

counts = {"feels": {"cold": 2, "hot": 1}}
row = counts["feels"]
print(adjust(0.5, 0.1, row["cold"], row["hot"]))
```

`[0.7, 2]` comes out: the place where it stopped and how many moves it made, the same as by hand.

- `/` divides. `total / (cold + hot)` is the average surprise.
- The `if` with `neighbor > 0 and neighbor < 1` is the rule of staying inside.
- `<` and not `<=`: a tie does not move p.
- `round(…, 4)` cleans up leftovers. In Python, `0.1 + 0.2` gives `0.30000000000000004`. It is enough for the steps in this class; one of 0.00001 would be erased by the rounding.

**Why it ends.** Each move lowers the average surprise, so p never goes back to a place where it has already been. And the numbers between 0 and 1 with four decimals are many, but they run out.

## Large step, small step

The same row, from 0.1, with three steps. The counted proportion is 0.667.

| Step | Stops at | Moves | Average surprise | Distance to 0.667 |
| --- | --- | --- | --- | --- |
| 0.4 | 0.5 | 1 | 1.000 | 0.167 |
| 0.1 | 0.7 | 6 | 0.922 | 0.033 |
| 0.01 | 0.67 | 57 | 0.918 | 0.003 |

The step of 0.4 was fast and stopped far away: from 0.5, both 0.1 and 0.9 give more. The one of 0.01 ended up very close and took 57 moves. What the small step guarantees is that, when it stops, the bottom is **no more than one step away**. A large one may land close by chance, depending on where it starts.

## In a large model

A large model adjusts a huge number of numbers at once, and trying both sides of each one would cost too much. Instead of trying, it **calculates which way each number should move**, moves them a little, measures again and repeats. The best-known method is called *gradient descent*. There, how much it moves also depends on how much the error changes at that place, and a step that is too large can bounce from one side to the other. Here it stops, because only improvements are accepted.

## To take away

- An adjustment measures the error, tries a nudge and keeps whatever lowers it.
- Each case is measured with the probability that what came next had: p or 1 − p.
- Stopping means “with this step it does not improve”. Here, in addition, the proportion is no more than one step away.
- A large step makes fewer moves and may stop far away. A small one ends up closer and takes longer.

`math.log2` is explained in our own words from the [Python documentation](https://docs.python.org/3.14/library/math.html#math.log2), by the Python Software Foundation, link only. The size of the step adapts [Hyperparameters](https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters), section *Learning rate*, and the adjustment, [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), by Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, our own program, table and example.
