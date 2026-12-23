---
original: 2f11eb23f41a
---
# Who ends up close to whom?

**Help allowed: documentation.** The three readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). You can use a calculator. The hand calculations and the predictions are done without help. All the notes are fictional, written for this class with similar sentences, so that the effect can be seen in a short text.

**Where to run it.** On your computer, with Python 3 and without installing libraries. Save the program in a file called `vectors.py`. In a terminal opened in that folder, run `python3 vectors.py`, or `py vectors.py` on Windows. If you installed Python from [python.org](https://www.python.org/downloads/), you can also open the file with IDLE and press F5. **If you cannot run it**, first do parts 1 and 6 on paper, write your predictions for parts 2 to 5 and save everything. Only then open the solution and compare with its outputs. Write down that you did not run it.

**Rounding.** Lengths, with four decimals. Similarity, with two. A difference in the last one is fine. The program does not write zeros at the end: `1.0` is 1.00.

**You can do it in several sessions.** The best places to stop are at the end of part 2 and at the end of part 4.

## 1. Three pairs, by hand (30 min)

```text
someone opens the door
someone closes the door
someone opens the box
the lamp shines
```

Window of 2. The columns go in the order in which the words appear: `someone`, `opens`, `the`, `door`, `closes`, `box`, `lamp`, `shines`.

1. **Before counting**, order these three pairs from most similar to least similar: `opens` and `closes`, `opens` and `door`, `door` and `lamp`. Write why.
2. Write the vectors of `opens`, `closes`, `door` and `lamp`. Check the sum of each one against its neighbors, and check that `opens` has `door` as many times as `door` has `opens`. If a sum does not match, go back to that note and mark one and two places on each side, without going past the edge.
3. For each pair, work out the product, the two lengths and the similarity.
4. Compare with your order. Which column explains the similarity between `door` and `lamp`?

**To pick up again:** save the four vectors and the three similarities. The program has to give the same.

## 2. Complete the program (35 min)

These are the pieces of Python it uses. Try the ones you do not remember.

| Piece | What it gives |
| --- | --- |
| `"the cat sleeps".split()` | the list `["the", "cat", "sleeps"]` |
| `max(0, -2)` and `min(4, 6)` | `0`, the larger, and `4`, the smaller |
| `range(2, 5)` | goes through 2, 3 and 4, without 5 |
| `row.get("door", 0)` | the count for `door`, or 0 if it is not there |
| `list(counts)` | the list of the words that have a row |
| `math.sqrt(9)` | `3.0`, the square root |
| `round(0.4472, 2)` | `0.45` |
| `p is None` and `p is not None` | whether `p` is “there is no data”, and the reverse |

The counts go in a dictionary of dictionaries: `counts[word][neighbor]`. Copy the program and replace the four `____`.

```python
import math

def count_neighbors(sentences, window):
    counts = {}
    for sentence in sentences:
        words = sentence.split()
        for i in range(len(words)):
            if words[i] not in counts:
                counts[words[i]] = {}
            row = counts[words[i]]
            start = max(0, i - window)
            stop = min(len(words), i + window + 1)
            for j in range(start, stop):
                if ____:
                    row[words[j]] = row.get(words[j], 0) + 1
    return counts

def vector(counts, word, columns):
    numbers = []
    for column in columns:
        numbers.append(counts[word].get(column, 0))
    return numbers

def product(a, b):
    total = 0
    for i in range(len(a)):
        total = total + ____
    return total

def length(a):
    return ____

def similarity(a, b):
    if length(a) == 0 or length(b) == 0:
        return None
    return round(____, 2)

# Small tests
print("same proportions:", similarity([1, 2], [2, 4]))
print("nothing in common:", similarity([1, 0], [0, 1]))
print("no neighbors:", similarity([0, 0], [1, 2]))

SMALL = ["someone opens the door", "someone closes the door", "someone opens the box", "the lamp shines"]
counts = count_neighbors(SMALL, 2)
columns = list(counts)
print(columns)
for word in ["opens", "closes", "door", "lamp"]:
    v = vector(counts, word, columns)
    print(word, v, "length:", round(length(v), 4))
for pair in [["opens", "closes"], ["opens", "door"], ["door", "lamp"]]:
    print(pair[0], pair[1], similarity(vector(counts, pair[0], columns), vector(counts, pair[1], columns)))
```

Before running it:

- With a window of 2 and `i` equal to 0, what are `start` and `stop` in a four-word sentence? Which places does `j` go through?
- What do the three small tests have to give?
- `length` can use `product`. Which two lists would you give it?

Run it and compare with your vectors and your similarities.

- **`NameError` with `____`**: there is still a gap to complete.
- **`IndentationError`**: check that the lines keep their spaces.
- **A word counts itself too many times**: check the first gap.
- **The vectors match and the similarities do not**: compare the length of `opens` with yours. If it gives 8, you used `len`.
- **The first test does not give 1.0**: work it out by hand and compare each step.

**To pick up again:** save `vectors.py` when it matches your calculations. The parts that follow are added at the end of that file.

## 3. The cabin notebook (25 min)

Someone left 32 notes in a cabin. Add this at the end:

```python
CABIN = [
    "the door is open",
    "the door is closed",
    "the window is open during the storm",
    "the window is closed during the storm",
    "the door stays open until late",
    "the window stays closed until late",
    "someone opens the door with the key",
    "someone closes the door with the key",
    "someone opens the window",
    "someone closes the window during the storm",
    "someone opens the box with the key",
    "someone closes the box",
    "the box is open on the table",
    "the box is closed under the table",
    "the soup is hot",
    "the soup is cold",
    "the milk is cold",
    "the milk is hot",
    "today the soup is very hot",
    "today the milk is very cold",
    "the milk stays cold until late",
    "the soup is freezing",
    "today the milk is freezing",
    "someone heats the soup in the pot",
    "someone heats the milk in the pot",
    "someone cools the milk with ice",
    "someone leaves the key on the table",
    "someone leaves the pot on the table",
    "someone loses the key",
    "the lamp lights the table",
    "the lamp lights the kitchen",
    "silence",
]

def appearances(sentences, word):
    times = 0
    for sentence in sentences:
        for other in sentence.split():
            if other == word:
                times = times + 1
    return times

def closest(word, counts, columns, how_many):
    wanted = vector(counts, word, columns)
    used = [word]
    print("close to", word)
    for turn in range(how_many):
        best = None
        best_similarity = -1
        for other in counts:
            if other not in used:
                p = similarity(wanted, vector(counts, other, columns))
                if p is not None and p > best_similarity:
                    best = other
                    best_similarity = p
        if best is not None:
            print("  ", best, best_similarity, "appearances:", appearances(CABIN, best))
            used.append(best)
```

`closest` goes through all the words, keeps the one with the highest similarity and repeats without the ones it has already shown. If two are tied on both decimals, the one that appeared earlier in the notes comes first.

**Predict** before going on: which will be the closest to `freezing`, out of `cold` and `hot`? And the closest to `opens`? Which output would make you change your mind?

```python
counts = count_neighbors(CABIN, 2)
columns = list(counts)
for word in ["freezing", "opens", "open"]:
    closest(word, counts, columns, 3)
```

Each time you run the file, the earlier outputs are repeated: look at the last ones. If something fails, in this part or in the ones that follow:

- **`KeyError`**: that word is not in the notes. Check the spelling.
- **`NameError`** with the name of a function: a block is missing or was pasted further down.
- **A number does not fit the notes**: add `print(len(CABIN))`. It has to give 32.

When it runs:

- Compare with your predictions.
- Find two pairs of close words that mean the opposite.
- `freezing` and `cold` mean almost the same. Why does another one end up closer? Look for the notes of each one before answering.

Now look at where a similarity comes from. This function shows how much each column contributes to the product:

```python
def contributions(a, b, counts, columns):
    print("product of", a, "and", b)
    for column in columns:
        contribution = counts[a].get(column, 0) * counts[b].get(column, 0)
        if contribution > 0:
            print("  ", column, contribution)

contributions("opens", "closes", counts, columns)
```

- Write a sentence with what the two words share. Is there anything in those numbers that says that one action undoes the other?

## 4. Change the window (20 min)

`key` appears five times. Predict which words will end up close to it with a window of 1 and with a window of 4. Look at its notes first.

```python
for window in [1, 2, 4]:
    print("window", window)
    counts = count_neighbors(CABIN, window)
    closest("key", counts, columns, 3)

counts = count_neighbors(CABIN, 1)
contributions("key", "storm", counts, columns)
```

- With a window of 1, why do `key` and `storm` end up so close? Which column explains it?
- With a window of 4, is the closest one another thing or an action? Why does it come in now?
- Someone asks for “the right window”. What do you answer?

**To pick up again:** save the outputs and your answers.

## 5. Without the word that is everywhere (15 min)

You can compare leaving out one column. We keep the window of 1. Predict what happens with `key` and `storm` if `the` is taken out.

`counts` has to come from the end of part 4, with a window of 1. If `key` and `storm` do not give 0.98 with `the`, run `counts = count_neighbors(CABIN, 1)` again before this block.

```python
without_the = []
for column in columns:
    if column != "the":
        without_the.append(column)

for other in ["storm", "pot", "door", "silence"]:
    kept = similarity(vector(counts, "key", columns), vector(counts, other, columns))
    removed = similarity(vector(counts, "key", without_the), vector(counts, other, without_the))
    print("key", other, "with the:", kept, "without the:", removed)
```

- Explain what happened in each of the four rows. For `pot`, also run `contributions("key", "pot", counts, without_the)`: how many counts does that number rest on?
- What would be lost if the program wrote 0 instead of `None`?

## 6. The club notices (15 min)

A mountain club has 14 notices. It wants its search tool, when someone looks for a word, to also show the notices that have the closest one. This report arrives, with a window of 2:

| Pair | Similarity |
| --- | --- |
| `buys` and `sells` | 1.00 |
| `flashlight` and `compass` | 1.00 |
| `rope` and `cord` | 0.98 |

“The numbers match the ones from the program. We recommend starting with the two pairs with 1.00 and leaving `rope` and `cord` for later”.

```text
someone buys the rope for the tent
someone sells the rope for the tent
someone buys the cord for the tent
someone sells the cord with the bag
someone buys the tent
someone sells the tent with the bag
someone buys the bag
someone sells the bag
someone lends the rope
someone lends the cord
the rope is new
the cord is new
the flashlight fails
the compass fails
```

Decide pair by pair whether you would turn it on, reject it or ask for something first. For each one write the fact that leads you to that decision and what would make you change it. Save your verdict before opening the solution.

All the notes, the programs and the calculations are our own.
