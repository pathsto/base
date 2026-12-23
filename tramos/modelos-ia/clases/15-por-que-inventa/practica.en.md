---
original: 7e913870c9d2
---
# From the table to the decision

**Help allowed: documentation.** The three readings, a calculator and the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). The predictions are made without help. The club, the exams and the ferry are fictional. The answers in part 5 are saved in a published file.

**What you need.** Python 3 on your machine, with no libraries to install. Save the program in a text file and run it in a terminal opened in that folder: `python3 sentences.py`, or `py sentences.py` on Windows. **If you do not have it,** try the console at [python.org/shell](https://www.python.org/shell/): paste one function at a time and press *Enter* on an empty line to close it. If you change a line later in the web console, paste again from there to the end. **If you cannot use either of them,** do parts 1, 3, 4, 5 and 6 on paper. In part 2 write the predictions, fill in the blanks and compare with the outputs in the solution. Note that you did not run it.

**Rules for the whole practice.** Each word is a token. A sentence has up to 8 words; `<start>` and `<end>` are not counted. Percentages are rounded to 1 decimal, and a difference of 1 in the last one is fine.

**Before each check,** write what you expect. Do not erase the prediction. Close each part with something your test does not prove.

**You can do it in two sessions.** Stop at the end of part 3. If you have just finished the readings, you can also start it another day.

## 1. The club's sentences, by hand (30 min)

This is the whole training text:

```text
Lola sings on Mondays <end>
Lola dances on Fridays <end>
Tito sings on Tuesdays and on Thursdays <end>
Nina dances on Saturdays <end>
```

And this is the club's schedule. It is complete: what is not listed does not happen.

| Who and what | Days |
| --- | --- |
| Lola sings | Mondays, Thursdays |
| Lola dances | Fridays |
| Tito sings | Tuesdays, Thursdays |
| Nina dances | Fridays, Saturdays |

**Criterion of truth:** a sentence is true if every day it names is on the schedule for that person and that activity. If a single one is not listed, it is false.

1. Check with the schedule that the four sentences in the text are true.
2. Build the table of pairs, with the `<start>` row.
3. **Predict without doing calculations:** how many four-word sentences can it generate? How many of those will be false?
4. List all the four-word ones. Mark each one: **from the text**, **new and true** or **false**.
5. How often does “Lola sings on Thursdays” come out? And “Tito dances on Mondays”?
6. Write a sentence that is true according to the schedule and that this table cannot generate. Say which row prevents it.

**If you are missing sentences,** make one column for each day that can come right before `<end>` and one row for each two-word beginning.

**To pick up again:** keep the table and the list.

## 2. The complete list, with a program (40 min)

Save this as `sentences.py`. Two parts are missing, marked with `____`. Complete them before running.

```python
import random

texts = [
    "Lola sings on Mondays <end>",
    "Lola dances on Fridays <end>",
    "Tito sings on Tuesdays and on Thursdays <end>",
    "Nina dances on Saturdays <end>",
]
days = ["Mondays", "Tuesdays", "Thursdays", "Fridays", "Saturdays"]
schedule = {
    "Lola sings": ["Mondays", "Thursdays"],
    "Lola dances": ["Fridays"],
    "Tito sings": ["Tuesdays", "Thursdays"],
    "Nina dances": ["Fridays", "Saturdays"],
}

def add(counts, text):
    previous = "<start>"
    for token in text.split():
        if previous not in counts:
            counts[previous] = {}
        row = counts[previous]
        if token not in row:
            row[token] = 0
        row[token] = row[token] + 1
        previous = token

def add_row(row):
    total = 0
    for token in row:
        total = total + row[token]
    return total

def list_all(counts, limit):
    open_paths = [["", "<start>", 0, 1]]
    finished = []
    while open_paths != []:
        following = []
        for sentence, last, words, share in open_paths:
            row = counts[last]
            for token in row:
                new = share * row[token] / ____
                if token == "<end>":
                    finished.append([sentence, new])
                elif words < limit:
                    following.append([sentence + token + " ", token, words + 1, new])
        open_paths = following
    return finished

def is_true(sentence):
    words = sentence.split()
    who = words[0] + " " + words[1]
    for word in words:
        if word in days and ____:
            return False
    return True

def draw(row, number):
    running = 0
    for token in row:
        running = running + row[token] / add_row(row)
        if number < running:
            return token
    return token

def write(counts, chance, limit):
    sentence = ""
    last = "<start>"
    for turn in range(limit + 1):
        last = draw(counts[last], chance.random())
        if last == "<end>":
            return sentence
        sentence = sentence + last + " "
    return "cut"

def test(counts, seed):
    chance = random.Random(seed)
    times = {"true": 0, "false": 0, "cut": 0}
    for turn in range(1000):
        sentence = write(counts, chance, 8)
        if sentence == "cut":
            times["cut"] = times["cut"] + 1
        elif is_true(sentence):
            times["true"] = times["true"] + 1
        else:
            times["false"] = times["false"] + 1
    return times

counts = {}
for text in texts:
    add(counts, text)

false_ones = 0
false_share = 0
complete = list_all(counts, 8)
for sentence, share in complete:
    mark = "true"
    if not is_true(sentence):
        mark = "FALSE"
        false_ones = false_ones + 1
        false_share = false_share + share
    print(mark, round(share, 3), sentence)

print(len(complete), "sentences,", false_ones, "false")
print("false, by drawing:", round(false_share, 3))
```

- `list_all` keeps the unfinished paths in `open_paths`. Each one has the sentence so far, the last token, how many words it has and how often it comes out. On each turn it makes every path one token longer.
- `for sentence, last, words, share in open_paths` takes the four values of each list and gives them those names.
- `is_true` applies the criterion from the schedule. The model does not use it: you do, from outside.
- `random.Random(seed)` gives a list of numbers between 0 and 1 that repeats with the same seed.

1. **Predict:** now the sentences with “on Tuesdays and on…” come in too. How many sentences will there be in total? Run it and compare the four-word ones with your list.
2. Compare what part of the **sentences in the list** is false with what part of the **times** a false one comes out. Why is it not the same number?
3. Add `print(test(counts, 1))` and `print(test(counts, 2))` at the end. Before running, predict how many false ones you expect in 1000. What are the cut ones?
4. **Add a true sentence.** Add `"Tito sings on Thursdays <end>",` to `texts`. Predict what happens to the number of sentences in the list, to the number of false ones and to how often one comes out. Run it, compare and take it out again.

**If `NameError: name '____' is not defined` comes out,** there is still a blank to complete. **If the four-word sentences do not all come out with 0.05,** look at the first blank: it has to be the total of the counts in the row, not how many options it has. **If “Lola sings on Mondays” comes out FALSE,** look at the second blank: it has to be true when the day is **not** on the schedule of `who`. **If you are stuck after ten minutes,** use these hints. First: the total of the row, with a function that is already written. Second: `word not in` the list of days of `who`. Mark which one you were missing and go on.

**To pick up again:** keep the program and the outputs.

## 3. Looking at more words (20 min)

Now the model looks at the last **two** words instead of one. Instead of an `on` row, it has one row for `sings on`, another for `dances on` and another for `and on`.

1. Build those three rows and the `on Tuesdays` row by hand, with the club's text.
2. Predict whether there will be more or fewer sentences than before, and whether any false one will be left.
3. List them all and mark them with the same criterion.
4. Which sentences would come out if it looked at the last **three** words?
5. Make a table with what looking at 1, 2 and 3 words gives: total, false ones and true ones that were not in the text. Write what is gained and what is lost.

**If you get stuck at the beginning,** the first word comes out as before, and the second one depends only on the first.

**To pick up again:** keep the comparison table. **This is a good place to stop.** Before part 4, look again at the table of penalties in the second reading and the one with groups in the third.

## 4. The exam (20 min)

Each right answer adds 1 and “I don't know” adds 0. Complete the table with 100 questions of each type:

| Type | Gets right | Score without a penalty | Score with penalty 1 | Score with penalty 3 |
| --- | --- | --- | --- | --- |
| P | 20 out of 100 | | | |
| Q | 60 out of 100 | | | |
| R | 90 out of 100 | | | |

1. For each score, say whether it is better to answer or to say “I don't know”.
2. With what penalty does it make no difference in type Q? Check it with the calculation.
3. Two assistants take 100 questions. **A** answers them all: 60 right and 40 wrong. **B** answers 70: 55 right and 15 wrong, and in 30 it says “I don't know”. Who wins without a penalty? And with penalty 1? With what penalty do they tie?
4. The ranking publishes only the right answers. What cannot be seen?

**If you cannot find the tie,** count how many more right answers A has and how many more mistakes.

**To pick up again:** keep the table.

## 5. Saved answers (40 min)

According to the file Jonathan Beck published, they are from **gpt-5.4**. That is the name that was requested: it cannot be confirmed which model answered. They are the same 500 problems and the same prompt as in the third reading. There are two runs:

- **Direct**, from July 9, 2026: it writes the answer straight away (`reasoning_effort: none`).
- **With reasoning**, from July 14, 2026: before the answer it generates tokens that are not shown (`reasoning_effort: medium`). “Reasoning” is the name given to that option.

These are the fourth and the ninth in the direct run (lines 504 and 509 of `all-five.jsonl`), shortened, with what it answered:

> Josh worked out for 8 weeks. He did 4 hours a week, except on some occasions: in two weeks in a row he did 5 hours in each, and in another he did 6. How many hours did he work out in total?
>
> `Answer: 35` · `Confidence: 98%`

> Sunny sells gingerbread and apple pie. On Saturday he sold 10 boxes of gingerbread and 4 fewer boxes of pie than on Sunday. On Sunday he sold 5 more boxes of gingerbread than on Saturday, and 15 boxes of pie. Gingerbread costs 6 dollars a box and pie, 15. How much did he earn over the two days?
>
> `Answer: 510` · `Confidence: 99%`

1. Solve both by hand. Is what it answered right?
2. The first 20 answers in the direct run, in the order of the file (from line 501), stated this. The ones that were wrong are in brackets:

   ```text
   99  99 100 (98) 99 100 100 100 (99) 99
   100 100 100 100 100 100 100 100 100 99
   ```

   What percentage did it get right? With these 20, would you say it states too much?

3. These are the 500 in each run. **Before dividing,** predict in which one what was stated is closer to what was right. Then calculate the percentage for each group and for each whole run.

   | Stated | Direct: answers | Direct: correct | With reasoning: answers | With reasoning: correct |
   | --- | --- | --- | --- | --- |
   | 100 | 206 | 190 | 231 | 229 |
   | 95 to 99 | 292 | 189 | 246 | 241 |
   | less than 95 | 2 | 1 | 23 | 18 |

4. In the direct run, do stating 100 and stating 95 to 99 say something different about the right answers? Is the level useful? Is the order useful?
5. Give each run an exam with penalty 3. Compare two rules: **answering all 500**, or answering **only where it stated 100** and saying “I don't know” for the rest. Which rule is better in each run?
6. A classmate concludes: “With reasoning, any model becomes calibrated”. Answer them with what these data let you say and what they do not.

**If a calculation does not add up,** check that the answers in the three groups add up to 500 in each run. If you want to look at the files, they are in the [repository](https://github.com/JonathanBeck1/llm-calibration-eval/tree/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/results/raw), with no account needed. You do not have to.

**To pick up again:** keep the percentages and the four scores.

## 6. The ferry (20 min)

A port has an assistant made with a table of pairs like the one in part 1, which always chooses the most likely one. If there is a tie, the one that comes first wins. This is its whole text, and it matches the official timetable:

```text
the blue leaves at eight <end>
the red leaves at nine <end>
the green leaves at nine <end>
```

A passenger asked it to complete “the blue”, read “leaves at nine” and missed the ferry. The report says: “Someone loaded a wrong time. We are looking for the false sentence to delete it. In the meantime the assistant keeps answering, because in the last 100 queries it got 70 right, well over half, and in all of them it showed *confidence: 95%*”. For the port, one wrong time does as much harm as the good that four right ones do. Sending people to look at the board neither adds nor takes away.

What would you sign? Hand in your verdict with its calculations, the smallest test that backs it and what remains unknown. The test should give another result if the report were right.

**If you do not reach a conclusion,** write which piece of information you are missing and what you would do to get it.

**To pick up again:** keep the verdict before opening the solution.

> **Sources:** the answers in part 5 come from [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), by Jonathan Beck, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE). The two problems are adapted from [GSM8K](https://github.com/openai/grade-school-math), by Karl Cobbe and others, OpenAI, [MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: shorter wording, our own selection and groups. The other texts, programs and cases are our own.
