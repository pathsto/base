---
original: 318c4ec4d0c0
---
# From three vectors to three results

**Help allowed: documentation.** The three readings, a calculator and [the Python tutorial](https://docs.python.org/3.14/tutorial/introduction.html#lists). Predictions are made without help. The sentences, the vectors and the cases are fictional.

**What you need.** Python 3 on your machine, with no libraries to install. Run the program from the terminal, inside its folder: `python3 attention.py`, or `py attention.py` on Windows. **If you cannot use Python,** do parts 1, 2 and 5 anyway: they only need paper and a calculator. In parts 3 and 4, write the missing lines and the predictions, and compare with the outputs in the solution. Note that you did not run it.

**Round to 3 decimals** at the end of each calculation. A difference of 1 in the last one is fine.

**Before each check,** write what you expect and what would make you change your mind. Do not erase the prediction. Close each part with something your test does not show.

**You can do the class in two sessions.** Stop when you finish part 2.

## 1. Three results by hand (30 min)

| Place | Token | Vector |
| --- | --- | --- |
| 1 | `ana` | (1, 2) |
| 2 | `opens` | (2, 0) |
| 3 | `letters` | (0, 1) |

1. For each token, write which ones it is compared with. How many comparisons are there in total?
2. Calculate the three results. For each one show the scores, the powers of 2, the total, the weights and the average.
3. In the row for `letters`, which token weighs most? Explain it with the scores.

**If a result does not add up,** check in this order: which tokens it is compared with, the scores, that the weights add up to 1 and, last, the average. The two numbers of the result are calculated separately, with the same weights.

**To pick up later:** keep the table with the three results. It is your reference for the program.

## 2. Change the last one (15 min)

`letters` is replaced by `doors`, with the vector (1, 0).

1. Without calculating, write down which results move and which do not.
2. Calculate only what you need to.
3. Someone proposes redoing the three rows “just in case, because with another vector they might change”. What do you answer?

**To pick up later:** keep the prediction and the calculation. **This is a good place to stop.**

## 3. The program (30 min)

These parts of Python may be new. Read the example before filling anything in:

```python
vector = [5, 8]
print(vector[0], vector[1])
for i in range(3):
    print(i, 2 ** i)
parts = []
parts.append(7)
print(parts, len(vector))
```

- `vector[0]` is the first element of the list and `vector[1]`, the second. Python counts places from 0. This prints `5 8`.
- `range(3)` makes the `for` go through 0, 1 and 2. 3 is not included.
- `2 ** i` is 2 raised to `i`. This prints `0 1`, `1 2` and `2 4`. It also works with a negative exponent: `2 ** -1` is 0.5.
- `parts.append(7)` adds an element at the end, and `len` says how many there are. This prints `[7] 2`.

Save this program as `attention.py`. `current` is the place of the token being calculated, counted from 0. Three parts are missing, marked with `____`.

```python
sentence = ["ana", "opens", "letters"]
vectors = [[1, 2], [2, 0], [0, 1]]

def score(a, b):
    return ____

def up_to(current, count):
    # how many tokens it looks at, counting from the first one
    return ____

def weights(vectors, current):
    powers = []
    total = 0
    for i in range(up_to(current, len(vectors))):
        power = 2 ** score(vectors[current], vectors[i])
        powers.append(power)
        total = total + power
    shares = []
    for power in powers:
        shares.append(power / total)
    return shares

def attend(vectors, current):
    shares = weights(vectors, current)
    result = [0, 0]
    for i in range(len(shares)):
        result[0] = result[0] + ____
        result[1] = result[1] + shares[i] * vectors[i][1]
    return result

def rounded(numbers):
    short = []
    for number in numbers:
        short.append(round(number, 3))
    return short

def show(sentence, vectors):
    print(sentence)
    for current in range(len(vectors)):
        shares = rounded(weights(vectors, current))
        result = rounded(attend(vectors, current))
        print(current + 1, "weights", shares, "result", result)

show(sentence, vectors)
```

1. Write what should come out, with your table from part 1 in front of you. Then run it.
2. Compare the three rows, number by number.

**If you get `NameError: name '____' is not defined`,** one part is still missing. **If row 1 comes out empty,** or row 2 has a single weight, check `up_to`: `current` starts at 0 and each token also looks at itself. **If row 1 has three weights,** it is looking ahead. **If the weights match and the result does not,** check the average. **If you are stuck after ten minutes,** open the three complete lines in the solution, mark the one you were missing and carry on.

**To pick up later:** keep `attention.py` and the first output.

## 4. Predict before running (30 min)

For each item, first write down **which results move and which do not**. Then add the given line at the end, run it and compare. In each call, the second value is the vectors.

1. **Another ending.** `show(["ana", "opens", "doors"], [[1, 2], [2, 0], [1, 0]])`. Compare it with your calculation from part 2 too.
2. **Another beginning.** `show(["luis", "opens", "letters"], [[2, 1], [2, 0], [0, 1]])`. Compare it with the first output.
3. **Another sentence, and its beginning changed.** Run both and compare one with the other:
   - `show(["no", "bread", "today"], [[0, 0], [1, 0], [0, 1]])`
   - `show(["more", "bread", "today"], [[-2, 0], [1, 0], [0, 1]])`

   Look at the weights and the results separately, row by row. What would you now answer to the person in the third reading?
4. **Without the rule.** Change `up_to` so that it returns `count`: each token looks at the whole sentence. Run the original sentence and the one from item 1 again. Which results change between one and the other? What problem would that cause in training? When you finish, put `up_to` back as it was and check that the first output returns.

**If a prediction fails,** do not correct it: write next to it which token went into that calculation and by which of the two routes, the weight or the average.

**To pick up later:** keep the four predictions with their outputs.

## 5. The urgent message (15 min)

A building's management uses a toy program to flag messages. It calculates the attention of three tokens, takes the result for the last one and applies a rule: if the first number is greater than 0.3, the message is **urgent**.

The message `hello leak help` came out urgent:

| Token | Vector | Weight in the row for `help` |
| --- | --- | --- |
| `hello` | (0, 3) | 0.727 |
| `leak` | (4, 0) | 0.091 |
| `help` | (0, 1) | 0.182 |

The report says: “It came out urgent because of `hello`, which takes almost three quarters of the attention. `leak` weighs less than a tenth: it changes nothing. We propose removing it from the program's word list. The weights add up to 1, so the explanation is verified”.

What would you sign? Hand in your verdict with its calculations, the test that supports it and what still cannot be claimed.

**To pick up later:** keep the verdict before opening the solution.

The sentences, the program and the cases are our own.
