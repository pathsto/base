---
original: 699ccab09ac9
---

You train a number with small nudges, measure two models on orders they have not seen and write a trick order: one that gives away the model that memorized.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 6 and 8. If you did only the essential classes, leave it until you do those.
-->

- **Allowed help: documentation.** Classes 1 to 8, a calculator and the [surprise table](../../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.en.md) from class 5 are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper. Part 2 can also be done with the program further down, with Python 3 on your machine and no libraries to install. Both ways are equally valid; by hand it takes a little longer.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## Part 1. A number that is trained

Fictional case. The till of a restaurant writes down how each table pays. A model has a single number, **p**: the probability of `cash` after `pays`. `card` gets 1 − p.

| After `pays` | `cash` | `card` |
| --- | --- | --- |
| Training | 7 | 1 |
| Unseen | 3 | 2 |

p starts at 0.5 and the step is 0.1. The rules are those of class 6: the average surprise is measured **on the training data**, p moves to the neighbor that lowers it, and it stops when neither lowers it. A neighbor equal to 0 or 1 is not tried.

1. Do the adjustment until it stops.
2. At each place p went through, including 0.5, write down the two average surprises: the training one and the unseen one.
3. Say where it stopped, from which move on adjusting too much makes the unseen one worse, and which value of p you would use with new tables.

## Part 2. Two models for the kitchen

The same restaurant has order notes. These were used for training:

| Note | Times |
| --- | --- |
| `bar orders soup` | 4 |
| `patio orders flan` | 4 |
| `hall orders rice` | 2 |
| `patio repeats flan` | 1 |

Two models count, as in class 8. **One** looks at one word of context. **Two** looks at two. Somebody set these five notes aside to measure them:

```text
hall repeats rice
bar orders soup
patio orders stew
hall orders rice
bar repeats soup
```

What is already decided:

- The vocabulary comes **only from the training data**, plus `<end>` and `<unknown>`.
- The extra is 0.1 and it is added to the count of each token in the vocabulary.
- Before the first word go as many `<end>` as needed. At the end of each note goes an `<end>`, which is also predicted. Each note has 4 predictions.

1. Decide which of the five notes can be used to measure the unseen part, and why.
2. Write how many tokens the vocabulary has, how many predictions are measured on the unseen notes and how many are `<unknown>`.
3. Work out the four averages: each model, on the training data (11 notes, with their repeats) and on the unseen notes.
4. For **one** unseen note, show the 4 probabilities with each model, with their calculation. Do it even if you use the program.
5. Say which model you would use with new orders and which one memorized more, with the numbers.

By hand you do not need to work out 44 predictions: repeated notes give the same result. Work out each different note once and multiply by its times.

```python
import math

TRAINING = ["bar orders soup"] * 4 + ["patio orders flan"] * 4
TRAINING = TRAINING + ["hall orders rice"] * 2 + ["patio repeats flan"]
VOCABULARY = ["<end>", "<unknown>"]
for note in TRAINING:
    for word in note.split():
        if word not in VOCABULARY:
            VOCABULARY.append(word)

def prepare(note):
    tokens = ["<end>", "<end>"]
    for word in note.split():
        if word not in VOCABULARY:
            word = "<unknown>"
        tokens.append(word)
    return tokens + ["<end>"]

def count(length):
    counts = {}
    for note in TRAINING:
        tokens = prepare(note)
        for i in range(2, len(tokens)):
            context = " ".join(tokens[i - length:i])
            if context not in counts:
                counts[context] = {}
            row = counts[context]
            row[tokens[i]] = row.get(tokens[i], 0) + 1
    return counts

def measure(notes, length, detail):
    counts = count(length)
    total = 0
    measured = 0
    for note in notes:
        tokens = prepare(note)
        for i in range(2, len(tokens)):
            context = " ".join(tokens[i - length:i])
            row = counts.get(context, {})
            p = (row.get(tokens[i], 0) + 0.1) / (sum(row.values()) + 0.1 * len(VOCABULARY))
            if detail:
                print("  ", context, "->", tokens[i], round(p, 3), round(-math.log2(p), 2))
            total = total - math.log2(p)
            measured = measured + 1
    return round(total / measured, 2)

for length in [1, 2]:
    print("context", length, "training", measure(TRAINING, length, False))
```

`["a"] * 4` builds a list with four `"a"`. To measure other notes, add `print(measure(["patio repeats soup"], 1, True))` at the end: the second value is the context and `True` shows each prediction.

## Part 3. The trick order

Write a note of **three words**, all from the vocabulary and not in the training data, that meets both conditions:

- for model **one** it is a normal order: its average surprise is **1.50 or less**;
- for model **two** it is strange: its average surprise is at least **0.50 higher** than that of model one.

Show both averages. Then point to the prediction where the models differ most and explain it with the rows of each one: which context it looks at, which counts it has and why that shows memory.

## What you hand in

A single text with three parts. Write the calculations and not only the results. A difference of up to 0.08 from using the surprise table is fine.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the calculations, the possible trick orders and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.**
3. **Find the detail of your work that shows each objective** and check it.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all three objectives are “achieved”** and you have checked one detail of each. You decide.

**To check a detail:**

- **A probability:** use the counts of its row. It is (count + 0.1) divided by (total + 0.1 times the number of tokens in the vocabulary).
- **A surprise:** look it up in the table from class 5.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste your three parts in a single message. If you wrote on paper, type them out.
- **For each objective it answers** “achieved” or “not yet”, with a specific detail of your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- Ask it for the row, the probability and the surprise it relies on. Do that when it says “achieved” too.
- Check what it says with the list above. If it does not match, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know which probability to look up for each case.** `cash` is looked up under p and `card` under 1 − p. Go back to [reading 1 of class 6](../../clases/06-ajustar-un-numero/lectura-1.en.md).
- **You do not know which notes to take out.** Ask yourself which ones the model has already counted. Go back to [reading 1 of class 8](../../clases/08-memorizar-no-es-aprender/lectura-1.en.md).
- **A context has no row.** All its counts are 0 and so is its total. Go back to [reading 2 of class 8](../../clases/08-memorizar-no-es-aprender/lectura-2.en.md).
- **You cannot find the trick order.** Look for a frequent pair of words and change what came before it.
- **The program gives an error.** Check that the lines have kept their spaces. If you cannot fix it, go on by hand: part 2 works out just the same.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the cases, the numbers and the program are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
