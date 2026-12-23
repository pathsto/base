---
original: cff7bbb8da62
---
# From your table to your program

**Help allowed: documentation.** The four readings and sections [7.2](https://docs.python.org/3.14/tutorial/inputoutput.html#reading-and-writing-files) and [5.5](https://docs.python.org/3.14/tutorial/datastructures.html#dictionaries) of the Python tutorial. Part 1 and all the predictions are done without help. The texts are fictional.

**What you need.** Paper, a text editor and Python 3 on your computer, without installing any libraries. Create a folder and save everything there. Open the terminal in that folder and run each program with `python3 name.py`. On Windows it may be `py name.py`.

**If something fails:**

- `FileNotFoundError`: the file is not in the folder you are running from, or it was saved under another name, such as `cat.txt.txt`.
- `UnicodeDecodeError`: save the text again choosing UTF-8.
- The first token comes out with `\ufeff` in front: save it again as UTF-8, not as “UTF-8 with BOM”.
- `IndentationError` or `SyntaxError`: count the spaces of the line it marks and of the one above, and check the colons.
- Another error, or you do not have Python: go on with paper, using the tables. The solution has the programs and their outputs. Write down what you did not run.

**Before running** write what you expect to see. **When comparing**, stop at the first difference and do not erase your prediction. Proportions are rounded to two decimals, and a difference of 0.01 is fine.

**You can do it in two sessions.** Stop when you finish part 2.

## 1. The table by hand (35 min)

The text has twelve words:

> the cat eats and the cat sleeps and the dog eats alone

- Add `<end>`, which becomes token number thirteen. Before writing the pairs, say how many there will be.
- Write all the pairs, in order, and then the table of counts with one row per distinct token. Put the total of each row.
- Make the table of proportions, as a fraction and with two decimals. Check each row with the fractions.
- `eats` appears twice. What difference is there between its row and the one for `sleeps`? Why do both add up to 1?
- Which row cannot be turned into proportions? Explain why without saying only “because it is empty”.
- Someone sees two words, `dog eats`, and wants to know what comes next. What does your table answer? And if the two words were `cat eats`? Explain how the two answers are related.

**To pick up again:** keep the two tables. They are the reference for the rest of the practice.

## 2. The text, from a file (20 min)

Save the text from part 1 in `cat.txt`, in UTF-8, without `<end>` and on a single line. Save this as `read.py`:

```python
with open("cat.txt", encoding="utf-8") as file:
    text = file.read()
tokens = text.split()
tokens.append("<end>")
print(tokens)
```

- Predict the output and run it.
- Split the text into three lines, wherever you like, and add two extra spaces between two words. Predict what changes in the list and run it. Then leave the file as it was.
- Save another file, `cafe.txt`, with `the café opens today`. Read it first with `encoding="utf-8"` and then with `encoding="cp1252"`. How many tokens are there in each case? Which ones changed? Did Python warn you about anything?
- Empty `cafe.txt` and predict the list.

**To pick up again:** leave `cat.txt` as at the beginning and `read.py` with `encoding="utf-8"`. If you stop here, the next session starts with the program in part 3.

## 3. One row per token (30 min)

Copy this program as `pairs.py` and complete the four places marked with `____`.

```python
def read_tokens(name):
    with open(name, encoding="utf-8") as file:
        text = file.read()
    tokens = text.split()
    tokens.append(____)
    return tokens

def count_pairs(tokens):
    counts = {}
    for token in tokens:
        counts[token] = ____
    current = ""
    for following in tokens:
        if current != "":
            row = counts[____]
            if following in row:
                row[following] = row[following] + 1
            else:
                row[following] = 1
        current = ____
    return counts

counts = count_pairs(read_tokens("cat.txt"))
for token in counts:
    print(token, counts[token])
```

- Predict the eight lines with your table from part 1. Run it and compare **line by line**.
- Add a check at the end: it should add up all the counts of all the rows and show the total. How much does it have to be?
- Add four spaces to the left of the line `current = following`, so that it is inside `if current != "":`. Predict what comes out and why, and run the program. Then go back to the original.

**To pick up again:** keep the complete `pairs.py`, with the check of the total.

## 4. Divide, check and ask (35 min)

Go on in `pairs.py`. Write a function `proportions(row)` that returns a new dictionary, and another one, `sum_of(row)`, that returns the sum of the values of a row.

- For each token with counts, show its row of proportions with `round` to two decimals. For the one that has none, show `no counts`. Compare with your table made by hand.
- Show whether each row with counts adds up to 1, first with `share_sum == 1` and then with the tolerance from the reading. Are there differences with this text?
- Save this text in `moon.txt` and run everything with it. Before that, predict by hand only the row for `the`, the total of counts and the row that is left without proportions:

> the girl opens the door and the girl sees the snow and the moon guards the door

- Which row fails with `==` and passes with the tolerance? Write the sum the program shows and how far it is from 1. How far would it be if a count were skipped when dividing and the total were still 6? And if it had been lost when counting?
- Ask the program for `counts["<end>"]` and calculate a proportion with it, really dividing by the total. How does it end?
- **With a text of yours.** Write between 15 and 25 words, in lowercase and without punctuation, with a word that appears at least three times and not always with the same one after it. Before running, count by hand the row for that word and the total of counts. Do not use anyone's personal data.

**To pick up again:** keep the outputs of the three texts next to your predictions.

## 5. The river notice (20 min)

A colleague wants to predict which word comes next in a town's notices. Their text, in `river.txt`, is:

> when raining the river rises and the bridge closes and the river falls

They used the `read_tokens` function from the class, and counted with this one:

```python
def count_pairs(tokens):
    counts = {}
    for token in tokens:
        counts[token] = {}
    current = ""
    for following in tokens:
        if current != "":
            row = counts[following]
            if current in row:
                row[current] = row[current] + 1
            else:
                row[current] = 1
        current = following
    return counts
```

They wrote: “The text has 13 words and the counts add up to 13. All the rows with counts add up to 1, with a tolerance of one millionth. A single row is left without counts, as it should be. The table is ready to predict what comes next”.

Approve it, reject it or set a condition. Hand in what you would sign, with your evidence and its limit.

**To pick up again:** keep your ruling before opening the solution. Write down what you expect it to confirm or contradict.

The texts, the programs and the tasks are our own.
