---
original: 0d38cb89d6d0
---
# From a row to a decision

The essential part of the practice is parts 1, 2, 3 and 5, and it adds up to 100 minutes. Part 4 is **optional** and adds 45. You can do the rest of the class in full without it.

**Allowed help: documentation.** The three readings, the surprise table, a calculator and, for part 4, the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). Predictions are done without help. No assistant is needed. All the cases are fictional.

**Decimals.** Look up each probability the way the table says and write each surprise with two decimal places. Round the average to two decimal places, only at the end. The program in part 4 does not round the probability, so it can give up to 0.08 more or less than the table. A difference like that is fine.

**You can do the class in several sessions.** The best places to stop are before this practice, when you finish part 3 and when you finish part 5.

## 1. Cutting 1 in half (20 min)

1. **Without the table.** Write the surprise of 1, 1/2, 1/8 and 1/32.
2. **Between which whole numbers.** For 0.6, 0.3, 3/8 and 0.07, first write which two whole numbers the surprise falls between and why. Then look it up in the table.
3. **Right in the middle.** 3/8 is right in the middle between 1/4 and 1/2. Is its surprise right in the middle between 2 and 1?
4. **Doubling.** Look up 0.14 and 0.07. How much does the surprise change? Use that rule to work out the one for 0.0035, which is not in the table.
5. **The other way round.** A token had 3.32 bits. What probability did the model give it?

If a value does not fall between your two whole numbers, check the row and the column first, and then the whole numbers.

**To pick up again:** keep the rule from point 4 in your own words.

## 2. Two models, the same sentences (30 min)

Two models were built by counting pairs in different texts. Each row says how many times each token followed. What is not listed has 0.

| After | Model A | Model B |
| --- | --- | --- |
| the | cat 4, dog 6 | cat 16, dog 4 |
| cat | eats 2, sleeps 2 | eats 12, sleeps 4 |
| dog | eats 4, sleeps 2 | eats 4 |
| eats | bread 4, fish 2 | bread 15, fish 1 |
| sleeps | `<end>` 4 | `<end>` 4 |
| bread | `<end>` 4 | `<end>` 15 |
| fish | `<end>` 2 | `<end>` 1 |

The probability is the count divided by the total of its row. In A, after “the” there are 4 + 6 = 10, so “cat” has 4/10 = 0.40.

First sentence: **the cat eats fish `<end>`**. Four tokens are measured, starting from “cat”.

1. Count in how many of the four the one that followed was the most likely in its row. A tie for first place counts as yes. With only that, write down which model you would choose.
2. Work out the surprise of each token and the average of each model. Use a table with the token, the probability and the surprise.
3. Multiply the four probabilities of each model. Which model gave the sentence more probability? Does it agree with the average?
4. Explain in two lines why point 1 and point 2 do not choose the same one.

Second sentence: **the cat eats bread `<end>`**.

5. Before calculating, write down which one you expect to win. Work out the two averages.
6. A single model has to be chosen for the two sentences together. Over how many tokens do you average? Which one do you choose?

If your points 2 and 3 do not choose the same model, there is a calculation error: check the totals of each row first.

**To pick up again:** keep the two tables.

## 3. The one that hardly read (30 min)

Two other models use the same list of **8 tokens**: the, cat, dog, eats, sleeps, and, fish and `<end>`. They were built by counting pairs in these sentences, each one finished with `<end>`:

1. the cat eats fish
2. the dog sleeps
3. the cat sleeps and the dog eats
4. the dog eats and sleeps
5. the cat eats and sleeps
6. the dog sleeps and the cat eats fish
7. the dog eats fish and sleeps
8. the cat sleeps and eats fish

The **short** model counted only the first two. The **long** model counted all eight.

| After | Short | Long |
| --- | --- | --- |
| the | cat 1, dog 1 | cat 5, dog 5 |
| cat | eats 1 | eats 3, sleeps 2 |
| dog | sleeps 1 | eats 3, sleeps 2 |
| eats | fish 1 | fish 4, and 2, `<end>` 1 |
| sleeps | `<end>` 1 | `<end>` 4, and 3 |
| and | no counts | sleeps 3, the 2, eats 1 |
| fish | `<end>` 1 | `<end>` 3, and 1 |

The test has two sentences that are not on that list: **the cat sleeps `<end>`** and **the dog eats fish `<end>`**. 3 + 4 = 7 tokens are measured.

1. Work out the surprise of the seven tokens in each model, with the counts just as they are. Mark the ones that have probability 0.
2. Someone reports: “In the short model I averaged the ones that had a number. It beats the long one”. Repeat their calculation. How many tokens did they measure in each model? What are they rewarding?
3. Add 1 to each count in both models. Write out the whole row for “cat” in the short model, with its 8 cells, and check that it adds up to 1.
4. Before calculating, write down what you expect to happen to the two averages. Then work them out over the seven tokens.
5. Which model do you choose? How much does sharing equally among the 8 give? Where does each one stand?
6. What probability does each token have after “and” in the short model, before and after adding 1?

If a row does not add up to 1, check whether you divided by the new total, which is the old total plus 8.

**To pick up again:** keep the four averages. You will use them in what you hand in.

## 4. Optional: let a program count it (45 min)

**This part is optional.** If you skip it, you do not have a program that repeats the measurement. The calculations in part 3 already show the same thing: go to part 5.

Save this in a file called `measure.py`. It has four gaps, marked with `____`.

```python
TOKENS = ["the", "cat", "dog", "eats", "sleeps", "and", "fish", "<end>"]

short = {
    "the": {"cat": 1, "dog": 1},
    "cat": {"eats": 1},
    "dog": {"sleeps": 1},
    "eats": {"fish": 1},
    "sleeps": {"<end>": 1},
    "and": {},
    "fish": {"<end>": 1},
}
long = {
    "the": {"cat": 5, "dog": 5},
    "cat": {"eats": 3, "sleeps": 2},
    "dog": {"eats": 3, "sleeps": 2},
    "eats": {"fish": 4, "and": 2, "<end>": 1},
    "sleeps": {"<end>": 4, "and": 3},
    "and": {"sleeps": 3, "the": 2, "eats": 1},
    "fish": {"<end>": 3, "and": 1},
}
test = [
    ["the", "cat", "sleeps", "<end>"],
    ["the", "dog", "eats", "fish", "<end>"],
]


def surprise(p):
    if p == 0:
        return None
    rest = 1
    cuts = 0
    while rest > p:
        rest = rest * 0.9999306876841536
        cuts = cuts + 1
    return round(cuts / 10000, 2)


def probability(counts, current, following, extra):
    row = counts[current]
    total = 0
    for token in TOKENS:
        if token in row:
            total = total + row[token]
    times = 0
    if following in row:
        times = row[following]
    return ____


def average(counts, sentences, extra):
    total_bits = 0
    measured = 0
    for sentence in sentences:
        current = None
        for token in sentence:
            if current != None:
                s = surprise(probability(counts, current, token, extra))
                if s == None:
                    return None
                total_bits = ____
                measured = ____
            current = ____
    return round(total_bits / measured, 2)


print("surprises:", surprise(1 / 2), surprise(1 / 8), surprise(1 / 3), surprise(0))
print("without adding:", average(short, test, 0), average(long, test, 0))
print("adding 1:", average(short, test, 1), average(long, test, 1))
```

**What may be new:**

- `/` divides: `3 / 4` gives `0.75`.
- `round(x, 2)` rounds to two decimal places: `round(0.2857, 2)` gives `0.29`. It does not write zeros at the end: 2.50 comes out as `2.5`.
- `len(TOKENS)` gives how many elements the list has: `8`.
- `short` is a **dictionary of dictionaries**: each token leads to its row, and each row leads to its counts. `short["the"]` is `{"cat": 1, "dog": 1}` and `short["the"]["cat"]` is `1`.
- `test` is a list of lists: each element is a sentence.

**How `surprise` does the calculation.** It does the same as the strip, with much smaller cuts. Each cut multiplies by 0.99993…, a number chosen so that 10,000 cuts in a row leave half. The program counts the cuts until it gets to `p` and divides them by 10,000: that gives halvings, with decimals.

**Where to run it.** On your computer, with Python 3 and without internet: open a terminal in the file’s folder and type `python3 measure.py`. On Windows it may be `py measure.py`. If you do not have Python, the console at [python.org/shell](https://www.python.org/shell/) works, pasting one function at a time. **If you cannot run it**, complete the gaps on paper, compare with the solution, which has the outputs, and write down that you did not run it.

1. **Complete the four gaps.** In `probability`, `extra` is what is added to each count. In `average`, follow the first sentence with a pencil to decide what goes at the end of each round.
2. **Predict the three lines** it will show. Use your results from part 3.
3. **Run and compare.** If `NameError: name '____' is not defined` comes out, a gap was left. If an average is more than 0.08 away from yours, find which token differs: add `print(current, token, s)` below the line that works out `s`.
4. **A whole row.** Add these lines at the end. What has to come out? And if you change `"cat"` to `"and"`?

```python
total = 0
for token in TOKENS:
    total = total + probability(short, "cat", token, 1)
print(round(total, 6))
```

5. **The version that skips.** Copy `average` under another name, `average_skipping`. In the copy, replace the four lines that go from `if s == None:` to the one that changes `measured` with these:

```python
                if s != None:
                    total_bits = total_bits + s
                    measured = measured + 1
```

   Run `print(average_skipping(short, test, 0), average_skipping(long, test, 0))` and compare with your part 3.

6. **A stubborn model.** This one always expects “and”, except in two rows. Predict what `average_skipping` gives with `extra` at 0, and what `average` gives with `extra` at 1. Run both and explain which one you believe.

```python
stubborn = {
    "the": {"and": 1},
    "cat": {"and": 1},
    "dog": {"and": 1},
    "eats": {"and": 1},
    "sleeps": {"<end>": 1},
    "and": {"the": 1},
    "fish": {"and": 1},
}
print(average_skipping(stubborn, test, 0), average(stubborn, test, 1))
```

**To pick up again:** keep `measure.py` and its outputs.

## 5. The report that arrived (20 min)

A team has to choose a model that **completes messages and tells where they end**. The two candidates read “today I take bread home `<end>`”. They send you this table, with the probability they gave to what followed, and this report:

| What followed | Model X | Model Y |
| --- | --- | --- |
| I | 1/2 | 1/4 |
| take | 1/4 | 1/4 |
| bread | 1/2 | 1/4 |
| home | 1/4 | 1/4 |
| `<end>` | 1/32 | 1/2 |

> Both models use the same list of tokens. We added 1 to all the counts in both before measuring, so no probability was left at 0. Model X: 6 bits in 4 tokens, average 1.5. Model Y: 9 bits in 5 tokens, average 1.8. The calculations were checked twice. We recommend model X.

Approve, reject or set a condition. Hand in what you would sign, with your calculations and with what that table does not let you claim.

**To pick up again:** keep your verdict before opening the solution.

The texts, the tables, the programs and the report are our own.
