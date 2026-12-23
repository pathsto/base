---
original: 861da5f7150a
---
# From the covered page to the table

**Help allowed: no help.** Paper, pencil and the three readings. In part 4 you run a program. The workshop and café cases are fictional.

**In each part** first write what you expect and then check. Do not erase your predictions. Close each one with something your result does **not** prove.

**Where to stop:** at the end of part 2. The others do not depend on the covered page.

## 1. Guessing word by word (40 min)

**Which text.** One you have not read, in the language you are studying in: a book, a magazine, a leaflet, the manual of an appliance. An article on a screen also works. It should have sentences, not lists.

**How to cover it without reading it (5 min).** You need two pieces of paper you cannot see through: a sheet and a card wider than the line. A folded sheet works as a card.

1. Open at any page looking at the margin, not at the text. Put the sheet down straight away, so that it covers everything except the first two lines. If there is another page next to it, cover that too. On a screen, cover all of it before opening the article. Move the sheet down little by little until you see the first two lines of the text; the title does not count. If you have to scroll, do it with everything covered except the top edge.
2. Read those two lines. They are your context to start with.
3. Put the card over the third line and only then move the sheet down one line. The card covers that line and the sheet, everything below it.
4. To uncover a word, slide the card to the right. When you finish the line, repeat step 3 with the next one.

If you read with a screen reader, you do not need paper: move forward one word at a time. If you cannot move the papers, do it that way too, or ask someone to do the uncovering.

**The game (30 min).** It is 20 words. Copy this table. The example row is made up: the context was “The train arrived”.

| No. | 1st | 2nd | 3rd | It said | Tries |
| --- | --- | --- | --- | --- | --- |
| ex. | at | late | early | late | 2 |

For each word:

1. Write **three** different candidates, in order, **before** uncovering. The first is the one you expect most. If you cannot think of another, put a dash.
2. Uncover one word and copy it under “It said”.
3. Under “Tries” put 1, 2 or 3, according to which place it was in. If it was not there, put **+3**.

Always use these rules:

- Capital letters and punctuation do not count. “House” and “houses” are different.
- A number or a proper name counts as one word.
- If it is split at the end of the line, uncover all of it.
- If you saw it before writing your candidates, put **seen** under “Tries” and go on.

Also read what you have already uncovered: the context grows with every word. If no candidate comes to you in two minutes, put three dashes and uncover. If you reach 30 minutes with 15 words or more, you can stop there.

**The tally (5 min).** Count how many rows have 1, 2, 3, +3 and seen. The five numbers have to add up to 20, or to the words you did if you stopped earlier.

There is no good number of hits: it depends on the text. What helps is that each row is complete and written in order.

**To pick up again:** keep the table and leave the card marking where you stopped.

## 2. From the order to the scores (20 min)

1. **Before uncovering the next word (7 min),** build its table: at least six continuations with a score from 0 to 10. Include one you think is almost impossible. There can be ties and they do not have to add up to anything in particular.
2. **Uncover it (3 min).** What score did it have? If it was not in your table, add it at the end with the note “I did not have it”. What can you say about your table with this one case?
3. **A lot of doubt and almost none (7 min).** Look in your record for a row where several words were reasonable and another where there was almost no doubt. For each one, point out which words of the context opened or closed the possibilities. If you do not have one with no doubt, use the beginning of a proverb or a greeting.
4. **Where they come from (3 min).** Were the scores in your table decided by a person or do they come from a calculation over examples? Justify it with the second reading.

**To pick up again:** keep the table for that word, marking what you wrote before uncovering. **This is a good place to stop.**

## 3. Rule and examples, by hand (28 min)

A bicycle workshop completes the message “Your bike will be ready on ___”. These are the endings of twelve earlier messages:

> Friday, Tuesday, Friday, Saturday, Thursday, Friday, Tuesday, Saturday, Friday, Sunday, Thursday, Tuesday

The score of each day is built in this order:

1. One point for each earlier message that ended with that day.
2. If that day is tomorrow, 2 are added.
3. If it is Sunday, the score becomes 0.

The workshop suggests the day with the highest score. If there is a tie, it suggests the one that comes earlier in the week, which starts on Monday.

**The table (12 min).** Today is Wednesday. Complete the seven rows.

| Day | From the examples | From the rule | Score |
| --- | --- | --- | --- |
| Monday | ____ | ____ | ____ |
| … | | | |

The examples column has to add up to 12. Which day does it suggest?

**Whose is each thing (6 min).** For each one write “person” or “examples”, and the reason:

- a) the 4 for Friday in the examples column;
- b) the 2 that is added if that day is tomorrow;
- c) the 0 for Monday;
- d) the 0 for Sunday;
- e) that each message adds one point and not two;
- f) that in a tie the one that comes earlier in the week wins.

**Another day and other examples (10 min).** Predict before redoing the table:

- Today is Saturday. Which rows change and which day does it suggest?
- It is Wednesday again, but two of the “Friday” messages are replaced by two of “Wednesday”. Which numbers move, which do not and which day does it suggest?

**To pick up again:** keep the three tables.

## 4. The workshop’s program (22 min)

Fill in the two gaps with your table from part 3 in view.

```python
examples = ["Friday", "Tuesday", "Friday", "Saturday", "Thursday", "Friday",
            "Tuesday", "Saturday", "Friday", "Sunday", "Thursday", "Tuesday"]
week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
tomorrow = "Thursday"

def count(examples, option):
    times = 0
    for e in examples:
        if e == option:
            times = times + 1
    return times

def score(examples, tomorrow, option):
    total = count(examples, option)
    if option == tomorrow:
        total = ____
    if option == "Sunday":
        total = ____
    return total

table = {}
for option in week:
    table[option] = score(examples, tomorrow, option)
    print(option, table[option])

best = "Monday"
for option in week:
    if table[option] > table[best]:
        best = option

print("Suggests:", best)
```

The last loop keeps the highest score.

**Where to run it.** In [Python Tutor](https://pythontutor.com/visualize.html), free and with no account: paste the program, press *Visualize Execution* and then *Last*. If it does not open, use the console at [python.org/shell](https://www.python.org/shell/) and paste one block at a time, with an empty line after each one. What you write is sent to those sites: do not enter personal data. If neither works, follow the program by hand and note that you did not run it.

**If it gives an error,** read the line it names. A `KeyError: 'Monday'` means that “Monday” is not written the same way in `week` and in `best`. A score lower than you expected is often a day written differently in `examples` and in `week`, for example without the capital letter.

1. **Compare (8 min).** Write the eight lines you expect and run it. If a row does not match your table, first find out which of the two is wrong.
2. **The tie (4 min).** Change `>` to `>=` and predict what it suggests. Did any score change? Who decided the result? Put `>` back.
3. **The order of the rules (6 min).** Set `tomorrow = "Sunday"` and run it. Then put the `if` for Sunday **before** the other one, predict the score for Sunday and run it. Which of the two versions does what was asked? Go back to the original.
4. **The test (4 min).** With `tomorrow = "Thursday"`, add one “Thursday” to the examples. To see the two parts, add `print(count(examples, "Thursday"), table["Thursday"])` at the end. Predict how much its score moves and which part stays fixed. Run it before and after adding it.

**To pick up again:** keep the complete program and what you expected from each run.

## 5. Someone else’s program (15 min)

A café completes “Could you save me a ___?”. Whoever wrote the program noted: “**It learns from the orders. That is why it suggests ‘slice’**”.

```python
orders = ["table", "slice", "table", "chair", "table", "slice"]
learned = {"table": 1, "slice": 3, "chair": 2}

def rule(orders, option):
    times = 0
    for o in orders:
        if o == option:
            times = times + 1
    return times

for option in ["table", "slice", "chair"]:
    print(option, learned[option] + rule(orders, option))
```

Follow it by hand. There are no steps: write a verdict of no more than eight lines that says whether you would sign that sentence, with the calculation that backs it, a change in the data that puts it to the test, your prediction for that change and what you cannot know from reading only this program. Then, if you want, run it.

**To close:** before opening the solution, mark the answer you feel least sure about. Then compare and look for the first difference.

> **Source:** the game in part 1 is a variant of Claude Shannon’s, as told by Dan Jurafsky and James H. Martin in [Speech and Language Processing, section 1.2.2](https://web.stanford.edu/~jurafsky/slp3/1.pdf), draft of August 19, 2026. Link and paraphrase only. Changes: three candidates written before uncovering, so that it can be played without another person. The cases and the programs are our own.
