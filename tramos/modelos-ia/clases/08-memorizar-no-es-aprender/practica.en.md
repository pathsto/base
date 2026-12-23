---
original: d720ce27b01a
---
# Does it copy or predict?

**Help allowed: documentation.** The three readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). The calculations and the predictions are done without help. The notes are fictional, written for this class with few words and similar sentences, so that the effect can be seen in a short text.

**Where to run it.** On your computer, with Python 3 and without installing libraries. Save the program in a file called `memory.py`. In a terminal opened in that folder, run `python3 memory.py`, or `py memory.py` on Windows. If you installed Python from [python.org](https://www.python.org/downloads/), you can also open the file with IDLE and press F5. **If you cannot run it**, do parts 1 and 6 on paper and, in the others, predict and compare with the outputs in the solution. Write down that you did not run it.

**Rounding.** Two decimals. A difference in the last one is fine. The program does not write zeros at the end: `1.1` is 1.10.

**You can do it in several sessions.** The best places to stop are at the end of part 2 and at the end of part 4.

## 1. One row per context, by hand (30 min)

Training:

```text
ana washes the cup
ana washes a plate
leo washes the cup
leo dries the cup
```

Unseen: `leo dries a plate` and `ana washes the pot`. Extra: 0.1.

1. Write the vocabulary. How many tokens does it have, with `<end>` and `<unknown>`?
2. Make the table of counts with a one-word context and the one with two. Before the first word, put as many `<end>` as you need.
3. Work out the ten probabilities in the row `the`, with one word of context, and add them up. Do the same with a context you never saw.
4. Work out the probability of each token in the two unseen notes, including the `<end>` at the end, with one and with two words. Turn them into surprise with this table and average each note.

| Probability | Surprise | Probability | Surprise |
| --- | --- | --- | --- |
| 0.70 | 0.51 | 0.37 | 1.45 |
| 0.55 | 0.86 | 0.10 | 3.32 |
| 0.53 | 0.93 | 0.05 | 4.32 |
| 0.42 | 1.25 | 0.03 | 4.91 (from 0.1/3) |
| | | 0.025 | 5.32 |

If a probability is not in the table, check the total of that row: it has to be the sum of its counts plus 0.1 × 10.

**To pick up again:** keep the four averages. The program has to give the same.

## 2. Complete the program (35 min)

These are the pieces of Python it uses. Try the ones you do not remember.

| Piece | What it gives |
| --- | --- |
| `"leo dries the cup".split()` | the list `["leo", "dries", "the", "cup"]` |
| `" ".join(["dries", "the"])` | the text `"dries the"` |
| `tokens[2:4]` | the items in positions 2 and 3, without 4 |
| `row.get("pot", 0)` | the count of `pot`, or 0 if it is not there |
| `"pot" in vocabulary` | `True` or `False`. With `not in`, the other way round |
| `sum(row.values())` | the sum of the counts in the row |
| `-math.log2(0.25)` | `2.0`, the surprise of 1/4 |
| `round(1.4481, 2)` | `1.45` |

The counts go in a dictionary of dictionaries: `counts[context][follower]`. With two words, the context is a text such as `"washes the"`.

Copy the program and replace the four `____`. The last two say which notes the vocabulary and the counts come from.

```python
import math

def build_vocabulary(lines, minimum):
    times = {}
    for line in lines:
        for word in line.split():
            times[word] = times.get(word, 0) + 1
    vocabulary = ["<end>", "<unknown>"]
    for word in times:
        if times[word] >= minimum:
            vocabulary.append(word)
    return vocabulary

def prepare(line, vocabulary):
    tokens = ["<end>", "<end>", "<end>"]
    for word in line.split():
        if word in vocabulary:
            tokens.append(word)
        else:
            tokens.append(____)
    tokens.append("<end>")
    return tokens

def count(lines, vocabulary, length):
    counts = {}
    for line in lines:
        tokens = prepare(line, vocabulary)
        for i in range(3, len(tokens)):
            context = " ".join(tokens[i - length:i])
            if context not in counts:
                counts[context] = {}
            row = counts[context]
            row[tokens[i]] = row.get(tokens[i], 0) + 1
    return counts

def probability(counts, vocabulary, context, follower, extra):
    row = counts.get(context, {})
    total = sum(row.values())
    return ____

def row_sum(counts, vocabulary, context, extra):
    row_total = 0
    for word in vocabulary:
        row_total = row_total + probability(counts, vocabulary, context, word, extra)
    return round(row_total, 6)

def measure(lines, counts, vocabulary, length, extra):
    results = []
    for line in lines:
        tokens = prepare(line, vocabulary)
        for i in range(3, len(tokens)):
            context = " ".join(tokens[i - length:i])
            p = probability(counts, vocabulary, context, tokens[i], extra)
            results.append([context, tokens[i], -math.log2(p)])
    return results

def average(results):
    total = 0
    for result in results:
        total = total + result[2]
    return round(total / len(results), 2)

# Small test
SMALL = ["ana washes the cup", "ana washes a plate", "leo washes the cup", "leo dries the cup"]
SMALL_NEW = ["leo dries a plate", "ana washes the pot"]
vocabulary = build_vocabulary(____, 1)
print("possible words:", len(vocabulary))
for length in [1, 2]:
    counts = count(____, vocabulary, length)
    print("context", length)
    for line in SMALL_NEW:
        print(line, average(measure([line], counts, vocabulary, length, 0.1)))
    print("sums:", row_sum(counts, vocabulary, "the", 0.1), row_sum(counts, vocabulary, "never seen", 0.1))
```

Before running it:

- Why does `prepare` put three `<end>` at the front and why do the `for` loops start at 3?
- If `length` is 2 and the `for` is at position 5, which positions form the context?
- What does each sum have to give?

Run it and compare with your four averages.

- **`NameError` with `____`**: there is a gap left to fill.
- **`IndentationError`**: check that the lines keep their spaces.
- **A sum does not give 1**: check the calculation in `probability`. The extra is added once for each token in the vocabulary.
- **The averages differ by more than the last decimal**: work out a single probability by hand and show the same one with `print(probability(counts, vocabulary, "leo", "dries", 0.1))` at the end.

**To pick up again:** save `memory.py` when it matches your calculations. The parts that follow are added at the end of that file.

## 3. The square (30 min)

A club wrote 40 sentences in the notebook of a town square. The first 30 are the training text and the last 10 are left out. Add this at the end:

```python
TRAINING = [
    "the black dog sleeps under the green bench",
    "the white dog sleeps next to the fountain",
    "the grey cat sleeps on the low wall",
    "the black dog runs next to the fountain",
    "the white dog runs after the red ball",
    "the girl runs after the ball",
    "the boy watches the red ball",
    "the girl watches the fountain from the green bench",
    "the gardener waters the flowers next to the fountain",
    "the gardener sweeps the leaves under the old tree",
    "the grey cat watches the leaves from the old tree",
    "the wind moves the leaves under the bench",
    "the wind moves the flowers next to the wall",
    "the boy leaves the red ball on the bench",
    "the girl leaves the flowers on the low wall",
    "the black dog watches the ball from the green bench",
    "the white dog drinks water at the fountain",
    "the grey cat drinks water next to the fountain",
    "the gardener leaves the shovel next to the old tree",
    "the boy drinks water at the fountain",
    "the girl waters the flowers with the gardener",
    "the wind moves the branch of the old tree",
    "the grey cat climbs the old tree",
    "the boy climbs the low wall",
    "the gardener watches the branch from the bench",
    "the black dog drinks water with the white dog",
    "the boy runs after the grey cat",
    "the girl sweeps the leaves with the shovel",
    "the white dog watches the grey cat from the wall",
    "the red ball sleeps under the old tree",
]

UNSEEN = [
    "the grey cat sleeps under the old tree",
    "the boy watches the flowers from the wall",
    "the black dog runs after the white dog",
    "the gardener waters the old tree with water",
    "the girl drinks water at the fountain",
    "the wind moves the red ball next to the wall",
    "the white dog sleeps on the leaves",
    "the girl climbs the green bench with the cat",
    "the boy sweeps the flowers next to the fountain",
    "the pigeon drinks water on the low wall",
]
```

Before measuring, write on your sheet a short record of what has already been decided: which notes are left out, where the vocabulary comes from, what happens with a new word, the extra (0.01, smaller than the 0.1 in the calculations by hand) and which contexts are compared (1, 2 and 3). Check that none of the 10 is also among the 30. That record does not change after you see the numbers.

Predict: going from one word to three, what does the surprise do in each part? What result would make you change your mind?

Now add this and run it:

```python
# The square
def table(test_lines, extra, minimum):
    vocabulary = build_vocabulary(TRAINING, minimum)
    print("extra:", extra, "possible words:", len(vocabulary))
    for length in [1, 2, 3]:
        counts = count(TRAINING, vocabulary, length)
        seen = measure(TRAINING, counts, vocabulary, length, extra)
        unseen = measure(test_lines, counts, vocabulary, length, extra)
        print(length, average(seen), average(unseen))

def check_rows(test_lines, length):
    vocabulary = build_vocabulary(TRAINING, 1)
    counts = count(TRAINING, vocabulary, length)
    one_follower = 0
    right = 0
    for context in counts:
        if len(counts[context]) == 1:
            one_follower = one_follower + 1
        if row_sum(counts, vocabulary, context, 0.01) == 1:
            right = right + 1
    new = 0
    results = measure(test_lines, counts, vocabulary, length, 0.01)
    for result in results:
        if result[0] not in counts:
            new = new + 1
    print(length, "rows:", len(counts), "sum to 1:", right, "only one follower:", one_follower)
    print("  new contexts:", new, "out of", len(results))

table(UNSEEN, 0.01, 1)
for length in [1, 2, 3]:
    check_rows(UNSEEN, length)

vocabulary = build_vocabulary(TRAINING, 1)
counts = count(TRAINING, vocabulary, 1)
print("never seen:", row_sum(counts, vocabulary, "never seen", 0.01))
```

The first table shows the context, the training surprise and the unseen surprise.

- Mark from which context on a longer one helps only with what was already seen.
- How many rows add up to 1? Which contexts were included in that check, and what does the last line of the output check?
- With three words, what share of the rows has a single follower? What does it have to do with your mark?
- Choose a context. Write a limit of that choice.

**To pick up again:** keep the record, the prediction and the output.

## 4. Adding 1 (10 min)

Predict what happens to the training column if the extra is 1. Then add:

```python
table(UNSEEN, 1, 1)
```

- Did the counts stored in the table change? What changed?
- If you only had this output, what would you say about memorizing? What would you miss?

## 5. Unknown words and another topic (30 min)

Add this text, which is about a kitchen, and a function that separates the unknown ones from the rest. It always measures with one word of context.

```python
OTHER_TOPIC = [
    "the oven warms the kitchen",
    "the dough rests on the table",
    "the baker cuts the dough with the knife",
    "the flour falls on the table",
    "the bread comes golden from the oven",
    "the baker leaves the bread next to the window",
]

def unknown_words(test_lines, minimum):
    vocabulary = build_vocabulary(TRAINING, minimum)
    counts = count(TRAINING, vocabulary, 1)
    are = []
    are_not = []
    for result in measure(test_lines, counts, vocabulary, 1, 0.01):
        if result[1] == "<unknown>":
            are.append(result)
        else:
            are_not.append(result)
    print("unknown:", len(are), "out of", len(are) + len(are_not))
    print("surprise:", average(are), "the others:", average(are_not))
```

**First, the rule.** The second number in `table` sends to `<unknown>` the words that appear fewer times than that minimum in the training text. So far it was 1: none. Predict what happens to the unseen surprise if the minimum is 3 or 8. Run:

```python
for minimum in [1, 3, 8]:
    table(UNSEEN, 0.01, minimum)
    unknown_words(UNSEEN, minimum)
```

- How many unknown ones are there with each minimum?
- Someone suggests using 8 because it gives the lowest surprise. What do you answer?

**Then, the topic.** Predict whether the kitchen will give more or less surprise than the square and whether a longer context will make it worse. Run:

```python
table(OTHER_TOPIC, 0.01, 1)
unknown_words(OTHER_TOPIC, 1)
print("even split:", round(math.log2(43), 2))
```

- Someone says: “The model fails on the kitchen because it memorized the square”. Look in the outputs for two facts that show another cause.
- With two and three words, the surprise gets closer to the even split. Does that mean the model improved?

**To pick up again:** keep the outputs and your answers before opening the next case.

## 6. A new batch (15 min)

The club sends 9 sentences and a report: “We measured the model of the square, with the same vocabulary and the same extra, on sentences that were left out of the 30. The lowest surprise is the one for two words. We recommend using two”.

```python
BATCH = [
    "the white dog runs after the red ball",
    "the white dog drinks water at the fountain",
    "the girl watches the grey cat from the bench",
    "the wind moves the branch of the old tree",
    "the gardener waters the flowers next to the fountain",
    "the black dog sleeps on the leaves",
    "the girl sweeps the leaves with the shovel",
    "the gardener leaves the leaves next to the wall",
    "the wind moves the flowers next to the wall",
]
table(BATCH, 0.01, 1)
```

The output is:

```text
extra: 0.01 possible words: 43
1 1.65 1.88
2 1.1 1.56
3 0.95 1.64
```

Authorize it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

The notes, the program and the cases are our own.
