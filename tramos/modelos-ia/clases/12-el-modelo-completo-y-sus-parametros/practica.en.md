---
original: d0d72f670ddc
---
# One token from start to finish

**Allowed help: documentation.** The three readings, a calculator and the [Python reference](https://docs.python.org/3.14/tutorial/datastructures.html). Predictions are done without help. The texts and the cases are fictional.

**What you need.** Python 3 on your machine, with no libraries to install. Save the program in a file and run it from the terminal, from inside that folder: `python3 follow.py`, or `py follow.py` on Windows. **If you cannot use Python,** do parts 1, 2, 4 and 6 with paper and a calculator. In parts 3 and 5, write the predictions and compare with the outputs in the solution. Write down that you did not run it.

**Round to 3 decimals** only at the end of each calculation: until then use fractions such as 2/3. A difference of 1 in the last one is fine.

**Before each check,** write what you expect and what would make you change your mind. Do not erase the prediction. Close each part with something your test does not show.

**You can do the class in two or three sessions.** Stop when you finish part 2 and, if you need to, when you finish part 4.

The model is the one from the readings:

| Token | Vector | Output row (A, B) |
| --- | --- | --- |
| `tea` | (2, 0) | (1, 0) |
| `bread` | (−1, 0) | (0, 1) |
| `first` | (0, 1) | (−1, −1) |
| `<end>` | (0, −1) | (0, 0) |

| | Position 1 | Position 2 | Position 3 |
| --- | --- | --- | --- |
| Vector of the place | (0, −1) | (0, 1) | (0, 0) |

| | Query | Key | Value |
| --- | --- | --- | --- |
| Row 1 | (0, 1) | (0, 1) | (3, 0) |
| Row 2 | (−1, 0) | (1, 0) | (0, 0) |

| Unit | Weights | Threshold |
| --- | --- | --- |
| A | 1 and 2 | 1.5 |
| B | −1 and 2 | 1 |

## 1. The other way round, with position (30 min)

Follow `first` in `bread tea first`.

1. Predict: which item will end up more likely? Do the weights 2/3, 1/6 and 1/6 change places?
2. Add its position to each token. Calculate the key and the value of all three, and the query of `first`.
3. Do the comparisons and the weights. Put the values together and add the vector of `first`.
4. Calculate what each unit gives, the four scores and the four probabilities.

**If something does not add up,** check in this order: that the weights add up to 1, that the second number of the final sum is 1 and that the probabilities add up to 1, apart from rounding.

**To pick up later:** keep the whole calculation on one sheet.

## 2. Without position (25 min)

Now each token comes in with its vector alone, with nothing added.

1. Look up what you decided in the second reading for `tea bread first` and `bread tea first` without position. Now predict whether `tea` and `bread` will end up tied.
2. Do both calculations up to the units. At which step can you see that they will end the same?
3. Calculate the probabilities. Use that 2 raised to 1.7 is 3.249 and to −1.7, 0.308.
4. Which of the two sentences gets the wrong answer? Why that one?

**If the two calculations give different results,** check that `first` keeps the same query in both and that each token takes its value wherever it goes.

**To pick up later:** keep both calculations. **This is a good place to stop.**

## 3. With the program (35 min)

Save this program as `follow.py`. Three parts are missing, marked with `____`. Each step has a comment with the name used in the readings. Some things that may be new:

- **A list is read by place, and counting starts at 0.** `vector[0]` is the first number. In a list of lists, `table[1][0]` is the second row, first number. That is why place 1 of the text is `positions[0]`.
- `items.append(x)` adds `x` at the end. `len(items)` says how many elements it has.
- `range(3)` goes through 0, 1 and 2.
- `text.split()` splits the text into words, and `2 ** x` is 2 raised to `x`.
- `weights, total_sum, results, probabilities = follow(...)` takes the four elements of the list that `follow` returns, in that order.

```python
vectors = {"tea": [2, 0], "bread": [-1, 0], "first": [0, 1], "<end>": [0, -1]}
positions = [[0, -1], [0, 1], [0, 0]]
query = [[0, 1], [-1, 0]]
key = [[0, 1], [1, 0]]
value = [[3, 0], [0, 0]]
units = [[1, 2], [-1, 2]]
thresholds = [1.5, 1]
output = {"tea": [1, 0], "bread": [0, 1], "first": [-1, -1], "<end>": [0, 0]}

def pass_through(vector, table):
    one = vector[0] * table[0][0] + vector[1] * table[1][0]
    two = vector[0] * table[0][1] + vector[1] * table[1][1]
    return [one, two]

def compare(a, b):
    return a[0] * b[0] + a[1] * b[1]

def share_out(scores):
    total = 0
    for score in scores:
        total = total + 2 ** score
    parts = []
    for score in scores:
        parts.append(2 ** score / total)
    return parts

def follow(text, with_position):
    # 1. Vector of each token, with or without its position
    inputs = []
    place = 0
    for token in text.split():
        item = vectors[token]
        if with_position:
            item = [item[0] + positions[place][0], item[1] + ____]
        inputs.append(item)
        place = place + 1
    last = inputs[place - 1]
    # 2. Attention: only the last token makes its query
    question = pass_through(last, ____)
    comparisons = []
    for item in inputs:
        comparisons.append(compare(question, pass_through(item, key)))
    weights = share_out(comparisons)
    # 3. Sum: its own vector plus the values, each with its weight
    total_sum = last
    for place in range(len(inputs)):
        contribution = pass_through(inputs[place], ____)
        total_sum = [total_sum[0] + weights[place] * contribution[0], total_sum[1] + weights[place] * contribution[1]]
    # 4. Layer of units
    results = []
    for number in range(len(units)):
        result = compare(total_sum, units[number]) - thresholds[number]
        if result < 0:
            result = 0
        results.append(result)
    # 5. One score per token in the vocabulary, and the probabilities
    scores = []
    for token in output:
        score = 0
        for number in range(len(units)):
            score = score + results[number] * output[token][number]
        scores.append(score)
    parts = share_out(scores)
    probabilities = {}
    place = 0
    for token in output:
        probabilities[token] = parts[place]
        place = place + 1
    return [weights, total_sum, results, probabilities]

def round_all(numbers):
    short = []
    for number in numbers:
        short.append(round(number, 3))
    return short

def show(text, with_position):
    weights, total_sum, results, probabilities = follow(text, with_position)
    print(text, "| with position:", with_position)
    print("  weights", round_all(weights), "sum", round_all(total_sum), "units", round_all(results))
    for token in probabilities:
        print("   ", token, round(probabilities[token], 3))

show("tea bread first", True)
show("bread tea first", True)
show("tea bread first", False)
show("bread tea first", False)
```

1. Before completing it, find in `follow` where the weights 2/3, 1/6 and 1/6 from your calculation are worked out, where the vector of `first` is added to what attention gives and where a unit that does not go over the threshold is set to 0. Write down the comment number of each one.
2. Complete the three parts. In the first, the second number of the sum; in the other two, which table is used.
3. Write what you expect from the four runs and run it. Compare with your calculations and with the reading.
4. In the two runs without position, compare the numbers from start to finish. Is any of them different?
5. Look up what you decided in the second reading for `tea first bread` and `first tea bread`. Add these two lines at the end and run it:

```python
show("tea first bread", True)
show("first tea bread", True)
```

6. In those two, the position is in place. Calculate the query of `bread` and explain what you see.

**If you get `NameError: name '____' is not defined`,** one part is still blank. **If you get `IndexError`,** the text has more than three words and there is no position for the fourth. **If you get `KeyError`,** you used a word that is not in the vocabulary; check the spelling and the capital letters too. **If it does not work after ten minutes,** open the three lines in the solution, mark which one you were missing and go on with the predictions.

**To pick up later:** keep the complete `follow.py` and its output.

## 4. Table by table (25 min)

1. Count the parameters of the model by hand: one line per table, with rows times columns, and the total. In the layer of units, do not forget the thresholds.
2. Add this at the end of `follow.py` and check. `vectors.values()` gives the rows of the dictionary without the names, and `[thresholds]` makes a table with a single row.

```python
def count(table):
    total = 0
    for row in table:
        total = total + len(row)
    return total

tables = [["vectors", vectors.values()], ["positions", positions], ["query", query],
          ["key", key], ["value", value], ["units", units], ["thresholds", [thresholds]],
          ["output", output.values()]]
everything = 0
for name, table in tables:
    print(name, count(table))
    everything = everything + count(table)
print("total", everything)
```

3. The parameters of the row `<end>` in the table of vectors were not used in any run. Did you count them? Should you?
4. Another model has the same shape and another size: 1000 tokens, 50 places, vectors of 8 numbers and 16 units. Queries, keys and values also have 8 numbers. Count its parameters.
5. Someone changes the vectors, queries, keys and values from 8 to 16 numbers. The tokens, the places and the units stay the same. Predict by how much each table is multiplied and whether the total doubles. Then count.

**If your count does not match the program,** compare line by line, not the total: two mistakes can cancel out.

**To pick up later:** keep both counting tables. **You can also stop here.**

## 5. Nudging a vector (15 min)

If vectors are parameters, they are adjusted like the rest: try a bit more and a bit less, and keep what lowers the average surprise. There are two examples. After `tea bread first`, `tea` has to follow, and after `bread tea first`, `bread`.

Add this at the end. `log2(p)` says what number you have to raise 2 to in order to get `p`. With the sign changed, it is the surprise.

```python
from math import log2

def surprise(text, following):
    return -log2(follow(text, True)[3][following])

def try_out(token, change):
    original = vectors[token][0]
    vectors[token][0] = original + change
    one = surprise("tea bread first", "tea")
    other = surprise("bread tea first", "bread")
    print(token, change, round(one, 3), round(other, 3), "average", round((one + other) / 2, 3))
    vectors[token][0] = original

try_out("bread", 0)
try_out("bread", 0.1)
try_out("bread", -0.1)
try_out("<end>", 0.1)
try_out("<end>", -0.1)
```

`try_out` moves the first number of a token's vector, shows the surprise in each example and the average, and puts the number back as it was.

1. Predict what the surprise of each example does when the first number of `bread` goes from −1 to −1.1. Run it.
2. Which change do you keep? Does it improve both examples?
3. What happens with `<end>`? Why?

**If the line `bread 0` does not give 0.175 and 0.644,** your model is not the one in part 3: check whether some table was left changed.

**To pick up later:** keep the output.

## 6. A change that passes the tests (25 min)

The team wants the model to answer the **last** of the two items instead of the first. The word `first` stays as it is: only what is expected of it changes.

Someone changes a single parameter, the 3 in the table of values, to −3. They run two tests. With `tea bread first`, `bread` wins, and with `bread tea first`, `tea` wins. They propose calling it done.

Would you sign it? Hand in your ruling with the test that supports it. If you do not sign it, propose another change of **a single number** and show that it solves what this one does not. Say what is left unchecked.

**To pick up later:** keep your ruling before opening the solution.

The texts, the program, the numbers of the model and the cases are our own.
