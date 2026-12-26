---
original: ba92ebb5bef8
---

# Challenge 2 · Train a model and detect what it memorized

It covers classes 5 to 8 and can be solved with what you have seen up to class 8.

**The whole challenge uses classes to go deeper:** 5, 6 and 8. If you did only the essential classes, leave it until you do those. It is for practice and does not hold anything up.

You will train a number with small nudges, measure two models on orders they have not seen and write a trick order: one that gives away the model that memorized. You validate it with an agent or with the page for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 1 to 8, a calculator and the [surprise table](../../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.en.md) from class 5 are fine. The assistant only comes in to validate.
- **Where to do it.** On paper. Part 2 can also be done with the program further down, with Python 3 on your machine and no libraries to install. Both ways are equally valid.
- **How long it takes.** About an hour and a quarter with the program and an hour and a half by hand. This is an estimate: we have not measured it yet. You can stop between one part and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 9 or to another stage even if you have not finished it.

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

## What you have to achieve

1. **The adjustment is followed and read correctly.** The places, the two columns, where it stops and which value works for new tables.
2. **The measurement is clean.** The notes that remain, the vocabulary, the unknown ones, the four averages and a conclusion that comes from them.
3. **Your order gives the memory away.** It meets both conditions and the explanation names the rows and their counts.

## What you hand in

A single text with three parts. Write the calculations and not only the results. A difference of up to 0.08 from using the surprise table is fine.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste yours, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific fact from your work. If something is missing, it gives you a hint and not the solution. Fix it and paste everything again.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or approve too much. Do not believe it without looking:

- Ask it for the row, the probability and the surprise it relies on. Do that when it says “achieved” too.
- You check **a probability** with the counts of its row: (count + 0.1) divided by (total + 0.1 times the number of tokens in the vocabulary).
- You check **a surprise** with the table from class 5.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the calculations and the possible trick orders. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all the objectives are “achieved”** and you have checked one fact for each. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **You do not know which probability to look up for each case.** `cash` is looked up under p and `card` under 1 − p. Go back to [reading 1 of class 6](../../clases/06-ajustar-un-numero/lectura-1.en.md).
- **You do not know which notes to take out.** Ask yourself which ones the model has already counted. Go back to [reading 1 of class 8](../../clases/08-memorizar-no-es-aprender/lectura-1.en.md).
- **A context has no row.** All its counts are 0 and so is its total. Go back to [reading 2 of class 8](../../clases/08-memorizar-no-es-aprender/lectura-2.en.md).
- **You cannot find the trick order.** Look for a frequent pair of words and change what came before it.
- **The program gives an error.** Check that the lines have kept their spaces. If you cannot fix it, go on by hand: part 2 works out just the same.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open `comparar.en.md` and read only the part you are on.

> **Source:** the cases, the numbers and the program are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
