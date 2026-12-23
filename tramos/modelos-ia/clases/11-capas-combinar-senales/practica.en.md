---
original: 6ad5bfb409ac
---
# From one unit to two layers

**Help allowed: documentation.** The three readings and the [Python documentation](https://docs.python.org/3.14/). Predictions are done without help. The cases are fictional.

**What you need.** Paper and Python 3 on your machine, with no libraries to install. You will use a single file, `layers.py`. Run it from the terminal, in that folder: `python3 layers.py`, or `py layers.py` on Windows. **If you cannot use Python,** still do parts 1, 2, 4 and 5 on paper. In part 3, write the predictions and, after saving the practice, compare them with the output in the solution. Note that you did not run it.

**The rule does not change:** a unit switches on if the sum is **greater** than the threshold. Use whole numbers.

**Before each check,** write what you expect and what would make you change your mind. Do not erase the prediction. Close each part with something your test does not prove.

**You can do the class in two sessions.** Stop when you finish part 3.

## 1. Units by hand (20 min)

| Unit | Weight of A | Weight of B | Threshold |
| --- | --- | --- | --- |
| U | 2 | 3 | 3 |
| V | 2 | 3 | 2 |
| W | −1 | −1 | −2 |

1. For each one, calculate the four sums and the four outputs. Write in words when it switches on.
2. In V, A has weight 2. Does the output change in any row when A goes from 0 to 1? Explain why.
3. Choose weights and a threshold for “A or B”, without repeating the ones in the reading. Do the same for “B and not A”.
4. Copy the program from the first reading into `layers.py`. Change the weights and the threshold in the last line to check your five units.

**If a row does not match,** compare the sum first. If the sum is equal to the threshold, the output is 0.

**To pick up again:** save the five tables and `layers.py`.

## 2. Can a single one do it? (20 min)

Someone asks for two tables, each with a single unit. One can be done and the other cannot.

| A | B | “if A, then B” | “both or neither” |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

1. Write the four conditions for each table, with a, b and L.
2. For the one that can be done, give weights and a threshold, and check all four rows.
3. For the one that cannot, show that the conditions clash, without choosing any number.

**If you cannot find where to start,** look at row 0, 0. Which sign does L need to have?

**To pick up again:** save the eight conditions.

## 3. Search with a program (30 min)

The program will try every whole weight and threshold from −3 to 3, and count how many units produce each table. Add this at the end of `layers.py`. Two parts are missing, marked with `____`.

- `range(-3, 4)` goes from −3 to 3: the last number is not included.
- The three `for` loops, one inside the other, try each combination of a, b and threshold.
- `==` between two lists gives `True` if they have the same values in the same order.

```python
def table(weights, threshold):
    outputs = []
    for case in cases:
        outputs.append(____)
    return outputs

def count(requested, first, last):
    how_many = 0
    for a in range(first, last + 1):
        for b in range(first, last + 1):
            for threshold in range(first, last + 1):
                if ____:
                    how_many = how_many + 1
    return how_many

requests = {
    "A and B": [0, 0, 0, 1],
    "A or B": [0, 1, 1, 1],
    "if A, then B": [1, 1, 0, 1],
    "one or the other": [0, 1, 1, 0],
    "both or neither": [1, 0, 0, 1],
}
for name in requests:
    print(name, count(requests[name], -3, 3))
```

Write the predictions before running it.

1. How many combinations does it try per table? Which tables will give 0?
2. Run it. “A and B” gives more than one. What does that tell you about comparing your weights with someone else’s?
3. Change `-3, 3` to `0, 3` in the last line. Which table now gives 0? Does that mean a unit cannot do it?
4. Two tables give 0 in both runs. What do you know from the program and what do you know from the conditions?

**If you get `NameError: name '____' is not defined`,** one part is still missing. **If you get `NameError: name 'weights' is not defined`,** look at the second part: inside `count` the weights are called `a` and `b`, and `table` expects them together in a list. If Python suggests another name, do not use it. **With `-3, 3`, “A and B” has to give 10.** If it gives another number, check that the first part calls `unit` with `case`, `weights` and `threshold`. **If it does not work after ten minutes,** note which blank you were missing, delete from `layers.py` what you added in this part and go on to part 4. When you save the practice, compare with the two lines in the solution.

**To pick up again:** save both outputs. **This is a good place to stop.**

## 4. Two layers and one change (35 min)

This is the network from the third reading. Add it at the end of `layers.py`:

```python
def network(inputs):
    p = unit(inputs, [1, 1], 0)
    q = unit(inputs, [1, 1], 1)
    output = unit([p, q], [1, -1], 0)
    return [p, q, output]

for case in cases:
    print(case, network(case))
```

**Four changes (20 min).** Each one starts from the **original** network and touches a single number. First fill in by hand a table with P, Q and the output. Mark which rows change in the middle and which ones in the output. Only then run all four.

1. The weight of Q in the output goes from −1 to −2.
2. The weight of P in the output goes from 1 to 2.
3. The weight of B in P goes from 1 to −1.
4. The weight of B in Q goes from 1 to 2.

In which one did the middle change in more rows than the output? Why didn’t the whole change get through?

**Another solution (15 min).** Build another two-layer network that does “one or the other, but not both”. At least one unit in the middle has to produce a table different from “at least one” and from “both”. Do the table by hand and check it with the program.

**If your network fails in one row,** do not change everything. Look at what reaches the output in that row and whether the middle does what you expected.

**To pick up again:** save the four predictions, the outputs and your network.

## 5. The report on words that flip (20 min)

Fictional case. A program reads short sentences and decides whether it has to flip the meaning of each word, as in “not bad” or “never bad”. It looks only at **the previous word**. A is 1 if that word is “not”. B is 1 if that word is “never”. Today it uses a single unit, with weight 1 for A, weight 3 for B and threshold 0.

The report says: “The weight of ‘never’ is 3 and that of ‘not’ is 1, so ‘never’ has three times as much influence on the decision. Besides, the word must be flipped when one or the other appears, but the two never happen together. That is the table a single unit cannot do. We recommend moving to two layers.”

What would you sign? Hand in your judgment with its calculations, what remains unknown and which change in the program would make you review the decision.

**To pick up again:** save the judgment before opening the solution.

The cases and the programs are our own.
