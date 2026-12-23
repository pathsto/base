---
original: 9b072268df81
---
# From three scores to a trained table

**Allowed help: documentation.** The three readings, a calculator and the [Python reference](https://docs.python.org/3.14/reference/expressions.html#the-power-operator). Predictions are done without help. The texts and the cases are fictional.

**What you need.** Python 3 on your machine, with no libraries to install. Save each program in a file and run it from the terminal, from inside that folder: `python3 scores.py`, or `py scores.py` on Windows. **If you cannot use Python,** still do parts 1, 2, 3 and 5, which work with paper and a calculator. In part 4, count the table, write the predictions and compare with the outputs in the solution. Write down that you did not run it.

**Round to 3 decimals.** A difference of 1 in the last one is fine. Because of rounding, a row can add up to 0.999 or 1.001.

**Before each check,** write what you expect and what would make you change your mind. Do not erase the prediction. Close each part with something your test does not show.

**You can do the class in two sessions.** Stop when you finish part 3.

## 1. Scores by hand (20 min)

Use `2 ** 0.5` = 1.414.

| Row | bread | milk | tea |
| --- | --- | --- | --- |
| A | 3 | 1 | 0 |
| B | 0 | −1 | −2 |
| C | 1.5 | 0.5 | 0 |

1. Calculate the three probabilities of each row. Write the powers and the total.
2. In row A, someone says: “bread has 3 and milk has 1, so bread is three times as likely”. How many times as likely is it?
3. Without doing the calculation, which probabilities does the row 7, 6, 5 give? Which of the three rows does it match?
4. Invent a row with three negative scores that gives the same probabilities as A.
5. Copy the function `probabilities` from the first reading into `scores.py` and check everything.

**If a number does not match,** compare the powers first, then the total and only then the division.

**To pick up later:** keep `scores.py`.

## 2. Temperature, in two ways (25 min)

A row has the scores 2, 1 and 1 for bread, milk and tea.

1. Calculate its probabilities with temperature 1.
2. With temperature 1/2: do the calculation by dividing the scores and also by squaring the probabilities from point 1. The two have to match.
3. With temperature 2: do the calculation by dividing the scores and also with the square root of the probabilities. The root of 0.5 is 0.707 and the root of 0.25 is 0.5.
4. Add to `scores.py` a function `with_temperature(row, temperature)`. It receives a row of scores and returns **another** row, with each score divided. Check points 1, 2 and 3 with `probabilities(with_temperature(row, 0.5))` and the other temperatures.
5. Predict what happens to the probabilities if the temperature is 100. Run it.

**If the two ways do not match,** check whether you divided again by the new sum: the squares and the roots on their own do not add up to 1.

**To pick up later:** keep both calculations for each temperature.

## 3. Nudges by hand (25 min)

After `have`, `bread` followed three times and `tea` once. Both scores start at 0 and the step is 1.

| Probability | 8/9 | 4/5 | 2/3 | 1/2 | 1/3 | 1/5 | 1/9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Surprise | 0.170 | 0.322 | 0.585 | 1.000 | 1.585 | 2.322 | 3.170 |

1. Do the first pass: first `bread`, then `tea`, with the score of `bread` already changed. For each one write the average surprise as it is, with one point more and with one point less. There are four pairs: `bread` counts three times in the average.
2. Do the second pass. Does anything move?
3. Compare the final probabilities with the counted proportions, 3/4 and 1/4. Why did the training not get there exactly? What would you change?
4. Which two whole numbers is the difference in scores between that would give exactly 3/4 and 1/4?

**If something moves in the second pass,** check that you changed only one score per try and that you started from the last value that was kept.

**To pick up later:** keep both passes. **This is a good place to stop.**

## 4. The whole table (45 min)

This is the text. `<end>` is the token that marks the end:

```text
the cat watches the moon and the cat sleeps and the moon watches the cat <end>
```

**First count (10 min).** Build the table of pairs by hand: what follows each token and in what proportion. There are 15 pairs. Keep it: it is your reference.

**Then complete (10 min).** Save this program as `train.py`. Three parts are missing, marked with `____`. Some lines that may be new:

- `from math import log2` brings in `log2` from `math`, which comes with Python. It goes once, at the top. `perf_counter` works the same way.
- `log2(p)` calculates which number you have to raise 2 to in order to reach `p`. With 1/4 it gives −2. Subtracting it adds the surprise, 2.
- `text.split()` splits the text into words.
- `for current, following in pairs` takes the two values of each pair and gives them those names.
- `range(passes)` makes the `for` go round that many times.
- `round(x, 3)` rounds to 3 decimals.
- `perf_counter()` reads a clock, in seconds.
- `train` has no `return`: it changes the `scores` dictionary it receives from the inside, and the change shows outside.
- The block that starts at `pairs = []` goes through the text once. `previous` remembers the word from the last round, and that is how each pair is built. Then the two `for` loops, one inside the other, put the starting score in every row and column.

```python
from math import log2
from time import perf_counter

text = "the cat watches the moon and the cat sleeps and the moon watches the cat <end>"
step = 0.1
passes = 100
start = 0

def probabilities(row):
    powers = {}
    total = 0
    for token in row:
        powers[token] = ____
        total = total + powers[token]
    result = {}
    for token in powers:
        result[token] = powers[token] / total
    return result

def surprise(scores, pairs):
    total = 0
    count = 0
    for current, following in pairs:
        p = probabilities(scores[current])[following]
        total = total - log2(p)
        count = count + 1
    return total / count

def train(scores, pairs, step, passes):
    for pass_number in range(passes):
        for current in scores:
            for following in scores[current]:
                original = scores[current][following]
                now = surprise(scores, pairs)
                scores[current][following] = original + step
                more = surprise(scores, pairs)
                scores[current][following] = ____
                less = surprise(scores, pairs)
                if more < now:
                    scores[current][following] = original + step
                elif less < now:
                    scores[current][following] = original - step
                else:
                    scores[current][following] = ____

def rounded(row):
    short = {}
    for token in row:
        short[token] = round(row[token], 3)
    return short

pairs = []
previous = ""
scores = {}
for token in text.split():
    scores[token] = {}
    if previous != "":
        pairs.append([previous, token])
    previous = token
for current in scores:
    for following in scores:
        scores[current][following] = start

print("Before:", round(surprise(scores, pairs), 3))
clock = perf_counter()
train(scores, pairs, step, passes)
print("Seconds:", round(perf_counter() - clock, 2))
print("After:", round(surprise(scores, pairs), 3))
for current in scores:
    print(current, rounded(probabilities(scores[current])))
```

**Predict and run (25 min).** Write all the predictions before running.

1. Which row is not going to move? Which probabilities will it show?
2. What will come out in the row `the`? Run it and compare each row that has counts with your counted table. What is the largest difference?
3. Add at the end `print(probabilities(scores["the"])["watches"])`, without rounding. The number after `e-` says how many places to move the point to the left: `3e-05` is 0.00003. What happens to it with 200 passes? And to the probability of that pair in your counted table?
4. Go back to 100 passes. Add at the end `print(rounded(scores["the"]))` and run with `start = 0` and with `start = 5`. What changed and what stayed the same? Compare with what you decided in the third reading.
5. Go back to `start = 0`. Try `passes = 10`. Then, with 100 passes, `step = 0.5`. In both cases, `cat` after `the` ends farther from your counted proportion than in the run from point 2. Is it for the same reason? Check it by changing one thing at a time.

**If you get `NameError: name '____' is not defined`,** there is still a part to complete. **With step 0.1, 100 passes and start 0, `After` has to be 0.774.** If you get another number, even one lower than `Before`, look at the second and third parts: they have to use `original`. **If after ten minutes it does not work out,** open the three complete lines in the solution, mark which one you were missing and go on with the predictions.

**To pick up later:** keep the output of each run with its step, passes and start.

## 5. Three models in a folder (15 min)

A team finds three files with the scores of the same row. Nobody wrote down how each one was made.

| File | bread | milk | tea |
| --- | --- | --- | --- |
| one | 4 | 3 | −6 |
| two | 1 | 0 | −9 |
| three | 2 | 1.5 | −3 |

The report says: “File two learned less than file one: its three scores are lower. We delete it. File three splits more evenly between bread and milk, so it was trained on another text. We keep it as a separate model”.

What would you sign? Submit your verdict with its calculations, what remains unknown and what you would ask for to find out.

**To pick up later:** keep the verdict before opening the solution.

The texts, the program and the cases are our own.
