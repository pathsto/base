---
original: 538954c2c67f
---
# A handmade tokenizer

**Allowed help: documentation.** The three readings and the Python tutorial, sections [3.1](https://docs.python.org/3.14/tutorial/introduction.html) and [5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries). Predictions and merges by hand are done without help. The texts are made up.

**Where to run it.** Choose one:

- **On your machine, with Python 3.** Save the program from part 2 in a file called `tokens.py` and run it from a terminal with `python3 tokens.py`. On Windows it is usually `py tokens.py`. You do not need internet. Python is a free download from [python.org/downloads](https://www.python.org/downloads/).
- **In the console at [python.org/shell](https://www.python.org/shell/)**, free and with no account. Paste one function at a time and press *Enter* on an empty line after each one. If you correct one, paste only that one again. If you reload the page, everything is erased.
- **If you cannot use either of them**, follow each call on paper and compare with the solution, which has the outputs. In part 4, do by hand only the first two merges of each sample and use the table in the solution to reach the conclusion. Write down that you did not run it.

**If `NameError: name '____' is not defined` appears**, a gap is still empty. **If an `IndentationError` appears**, count the spaces of the line it marks and of the one above. **If a program does not end**, press Ctrl+C and look at which line should move `i` forward.

**Before checking** write what you expect. **When comparing**, stop at the first difference and do not erase your prediction.

**You can do the class in two sessions.** Stop when you finish part 2.

## 1. Four merges by hand (30 min)

The text is `error terror horror`. They are three words that are spelled the same in Spanish and in English. Write the space as `_`.

1. Split it into characters and number them. How many are there?
2. Count all the pairs of neighbors. Check that the sum is the number of pieces minus one. If it is not, count again before going on.
3. Do four merges with the rules of the first reading. **If there is a tie, the pair that appears first in the text wins.** Copy the table and add rows:

| Merge | Chosen pair | Its count | Was there a tie? With which? | How it looks | Pieces |
| --- | --- | --- | --- | --- | --- |
| 1 | ____ | ____ | ____ | ____ | ____ |

4. Glue the pieces in the last row. Did the text come back?
5. Write the list of the four merges, in order. With that list, and **without counting anything**, tokenize `territorial`. Which merges were not used?
6. Without doing them, decide how many more merges the text allows until no pair repeats. Then check it.

**If you get stuck** on a count, write the text on a strip and mark each appearance of a single pair with an arc. Move on to the next pair only when you finish that one.

**To pick up later:** keep the table and the list of merges. You will compare them with the program.

## 2. Three gaps (45 min)

This program does the same as you did. **Three** parts are missing, marked with `____`. Everything else is complete and correct.

```python
def split_text(text):
    pieces = []
    for letter in text:
        pieces.append(letter)
    return pieces

def count_pairs(pieces):
    counts = {}
    i = 0
    while i + 1 < len(pieces):
        current = pieces[i]
        following = pieces[i + 1]
        if current not in counts:
            counts[current] = {}
        if following not in counts[current]:
            counts[current][following] = 0
        counts[current][following] = ____   # gap 1
        i = i + 1
    return counts

def choose_pair(pieces, counts):
    chosen = []
    highest = 1
    i = 0
    while i + 1 < len(pieces):
        count = counts[pieces[i]][pieces[i + 1]]
        if ____:   # gap 2
            highest = count
            chosen = [pieces[i], pieces[i + 1]]
        i = i + 1
    return chosen

def merge(pieces, pair):
    new_pieces = []
    i = 0
    while i < len(pieces):
        if i + 1 < len(pieces) and pieces[i] == pair[0] and pieces[i + 1] == pair[1]:
            new_pieces.append(pieces[i] + pieces[i + 1])
            i = ____   # gap 3
        else:
            new_pieces.append(pieces[i])
            i = i + 1
    return new_pieces

def glue(pieces):
    text = ""
    for piece in pieces:
        text = text + piece
    return text

def learn(text, amount):
    pieces = split_text(text)
    merges = []
    while len(merges) < amount:
        pair = choose_pair(pieces, count_pairs(pieces))
        if pair == []:
            return merges
        pieces = merge(pieces, pair)
        merges.append(pair)
    return merges

def tokenize(text, merges):
    pieces = split_text(text)
    for pair in merges:
        pieces = merge(pieces, pair)
    return pieces
```

Three things to help you read it:

- What follows `#` is a comment: Python does not read it.
- A pair is kept as a list of two pieces. `pair[0]` is the one on the left and `pair[1]`, the one on the right.
- In `merge`, if `i + 1 < len(pieces)` is false, Python does not look at the rest of the `and`. That is why it does not ask for a position that does not exist.

**Complete one gap at a time, in order.** After each one, run only its check. Each `print` shows first what your function gives and then what it has to give.

**Gap 1.** It has to add 1 to the count of that pair.

```python
print(count_pairs(split_text("aaab")), {'a': {'a': 2, 'b': 1}})
```

**Gap 2.** It has to keep the highest count and, if there is a tie, the pair that appears first. `highest` starts at 1 so that a pair that appears only once is never chosen.

```python
for text in ["banana bandana", "cacao cocoa", "mar"]:
    pieces = split_text(text)
    print(text, choose_pair(pieces, count_pairs(pieces)))

```

`['a', 'n']`, `['c', 'a']` and `[]` have to come out.

**Gap 3.** It has to move forward to the first piece that has not been used yet.

```python
print(merge(["a", "a", "a", "b"], ["a", "a"]), ['aa', 'a', 'b'])
print(merge(["x", "a", "b"], ["a", "b"]), ['x', 'ab'])
```

**If a check does not match,** do not touch the other functions. Make the table of that call, with one row per round and the value of `i`, and look for the first row that does not match.

**All together.**

1. Run `print(learn("error terror horror", 4))` and compare with your list. If they do not match, look for the first merge that differs and decide who was wrong.
2. Predict `learn("error terror horror", 50)`. Will there be 50 merges?
3. Run `print(tokenize("territorial", learn("error terror horror", 4)))`.
4. **Write a new function**, `show_repeated(counts)`, that goes through the table and shows only the pairs with 2 or more, one per line, with their count. Test it with `count_pairs(split_text("error terror horror"))`. How many lines do you expect?

**To pick up later:** keep the complete program. **This is a good place to stop.**

## 3. There and back (20 min)

1. Write `comes_back(text, merges)`: it has to return `True` if tokenizing and gluing gives the same text, and `False` if not.
2. Use `merges = learn("error terror horror", 4)`. Predict the result for these four texts and run it:
   - `"error terror horror"`
   - `"¿Qué? ¡Ñandú!  20 °C"`, with **two** spaces before the 20
   - `"Terror, error..."`
   - `""`, the empty text
3. Write why **any** text has to come back, not only those. Use this sentence to help you: “at the end of each round of `merge`, if I glue the pieces of `new_pieces` I get ____”.
4. Now break it on purpose: in `merge`, change gap 3 to `i + 1`. Predict which of the four texts stop coming back and run it. Which texts were **no** use for finding this fault? Why?
5. Leave the program as it was and repeat the checks of part 2.

**To pick up later:** keep the table of the four texts, with the sound program and with the broken one.

## 4. The same sentence in two languages (25 min)

You will learn merges from two samples that say the same thing. Copy them carefully, with no capital letters:

```python
sample_es = "la gata mira la luna y la luna mira la gata. el perro mira la puerta y la puerta no mira al perro."
sample_en = "the cat looks at the moon and the moon looks at the cat. the dog looks at the door and the door does not look at the dog."
phrases = ["el perro y la puerta", "the dog and the door"]
```

The two phrases say the same thing and have **20 characters** each.

1. Before running, complete the table with what you expect: more, fewer or the same? Use 20 merges in each case.

| Merges learned from | `el perro y la puerta` | `the dog and the door` |
| --- | --- | --- |
| none | 20 | 20 |
| `sample_es` | ____ | ____ |
| `sample_en` | ____ | ____ |

2. Run this and complete it with the numbers. Then change `sample_es` to `sample_en` and run it again.

```python
merges = learn(sample_es, 20)
for phrase in phrases:
    print(len(tokenize(phrase, merges)), tokenize(phrase, merges))

```

If your numbers do not match between two runs, check which sample `merges` came from. To check that you copied correctly, `len(sample_es)` has to give 98 and `len(sample_en)`, 121.

3. With the merges from `sample_es`, tokenize `"un barco sale temprano"` (“a ship leaves early”), which has 22 characters. Predict first. What does the result tell you about “merges in Spanish are good for Spanish”? Go back to your decision about the recipe and the match: do you keep it?
4. Learn 20 merges from the two samples together: `sample_es + " " + sample_en`. Do both phrases improve as much as with their own sample? Why?
5. Write your conclusion in two sentences: what caused the difference between the two phrases and what these numbers do **not** show.

**To pick up later:** keep the table and your two sentences. Use a clean sheet for the last assignment.

## 5. One token fewer (15 min)

Fictional case. A business is going to tokenize what its customers send: messages and also Python programs. To spend less, someone proposes replacing `split_text` with this function:

```python
def split_b(text):
    pieces = []
    previous = ""
    for letter in text:
        if letter != " " or previous != " ":
            pieces.append(letter)
        previous = letter
    return pieces
```

The report says: “`té  verde`, with two spaces, goes from 9 pieces to 8. I did not touch `merge` or `glue`, so the text still comes back. I checked it with three messages: `hola, vecina`, `¿hay pan?` and `son 3 cajas`. All three came back the same. It is approved for everything they send us”.

The messages are in Spanish: “green tea”, “hello, neighbor”, “is there any bread?” and “that is 3 boxes”.

Authorize, reject or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up later:** keep the report before opening the solution. Write which part seems weakest to you.

The programs, texts and assignments are our own.
