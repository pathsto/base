---
original: 5713f4cfbd24
---
# Is it enough to prefer one?

**Help allowed: documentation.** The four readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/index.html). The calculations by hand and the predictions are done without help.

**Where it runs.** On your computer, with Python 3, without installing libraries or using the internet: the answers are already copied into the programs. In a terminal open in the folder where you save each file, run `python3 measure.py`, or `py measure.py` on Windows. If you installed Python from [python.org](https://www.python.org/downloads/), you can also open the file with IDLE and press F5. **If you cannot run it**, do by hand parts 1, 3 (up to the program), 4 (up to the program) and 6. In the others, predict and compare with the outputs in the solution. Write down that you did not run it.

**Rounding.** Percentages go without decimals. A difference of 1 is fine.

**You can do it in several sessions.** The best breaks are at the end of part 2 and at the end of part 4.

**The rule, written before measuring.** Copy it on your sheet and do not change it afterwards: “I prefer the winner only if it stops winning in 25 or fewer out of 1000 draws”.

## 1. Ten answers by hand (15 min)

These are the first ten test problems in GSM8K, with the final number each model gave in 2021. **A** is the one with 6 billion parameters and a verifier. **B** is the one with 175 billion and no verifier. “Steps” is the number of lines in the published solution: we count one step per line. `none` means that it did not get to a result.

| Case | Correct | A | B | Steps |
| --- | --- | --- | --- | --- |
| 0 | 18 | 224 | 4 | 2 |
| 1 | 3 | 3 | 250 | 2 |
| 2 | 70000 | 115000 | -129025 | 4 |
| 3 | 540 | 540 | 540 | 2 |
| 4 | 20 | 20 | 43 | 2 |
| 5 | 64 | 128 | none | 5 |
| 6 | 260 | 260 | 260 | 3 |
| 7 | 160 | 60 | 40 | 4 |
| 8 | 45 | 500 | 220 | 7 |
| 9 | 460 | 880 | 412 | 5 |

1. Count the right answers of A, of B and of the baseline: always answering 4, the most repeated answer in the training data.
2. Count in how many cases both were right, only A, only B and neither.
3. Separate the cases with up to 3 steps from those with 4 or more. Where are the right answers?
4. With these ten, which one would you choose? Write down how sure you are.

## 2. Sixty with a program (25 min)

These are the first 60, in the order of the original file. Save the program as `measure.py` and complete the two `____`.

| Piece | What it gives |
| --- | --- |
| `case[0]` | the first item in the list `case`: here, the correct answer |
| `CASES[:10]` | the first ten items |
| `a == b` | `True` if they are the same. The numbers go in quotes: they are compared as text |

```python
import random

# Each case: correct answer, A's answer, B's answer, steps in the solution
CASES = [
    ["18", "224", "4", 2], ["3", "3", "250", 2], ["70000", "115000", "-129025", 4],
    ["540", "540", "540", 2], ["20", "20", "43", 2], ["64", "128", "none", 5],
    ["260", "260", "260", 3], ["160", "60", "40", 4], ["45", "500", "220", 7],
    ["460", "880", "412", 5], ["366", "312", "294", 5], ["694", "694", "203", 4],
    ["13", "140", "33", 4], ["18", "1", "10.5", 3], ["60", "300", "25", 5],
    ["125", "2900", "-2971", 3], ["230", "115", "280", 4], ["57500", "1525", "57500", 4],
    ["7", "36", "7", 3], ["6", "3", "8", 4], ["15", "9", "24", 4],
    ["14", "2", "1", 2], ["7", "7", "7", 3], ["8", "3", "8", 2],
    ["26", "5", "19.5", 3], ["2", "2", "2", 5], ["243", "243", "243", 2],
    ["16", "240", "16", 2], ["25", "25", "40", 2], ["104", "94", "10", 3],
    ["109", "10", "0.62", 3], ["80", "51", "93", 4], ["35", "35", "35", 2],
    ["70", "41", "40", 6], ["23", "23", "23", 3], ["9", "180", "5", 3],
    ["75", "300", "15", 3], ["2", "7", "7", 4], ["10", "2", "17", 5],
    ["18", "5", "36", 7], ["8", "12", "8", 2], ["200", "200", "-200", 2],
    ["26", "26", "26", 2], ["48", "4", "40", 4], ["20", "10", "-1200", 4],
    ["104", "180", "104", 5], ["163", "57", "163", 4], ["800", "9600", "24200", 6],
    ["8", "2", "none", 2], ["30", "30", "30", 3], ["294", "3528", "3528", 3],
    ["5", "5", "36", 3], ["15", "6", "0.75", 3], ["40", "40", "360", 3],
    ["40", "43", "52", 3], ["14", "14", "1.4", 2], ["3", "3", "3", 2],
    ["83", "83", "584", 2], ["57", "34", "55", 3], ["187", "187", "187", 2],
]

def is_right(case, column):
    if case[column] == ____:
        return 1
    return 0

def summary(title, cases):
    a = 0
    b = 0
    fixed = 0
    for case in cases:
        a = a + is_right(case, 1)
        b = b + is_right(case, 2)
        if case[0] == ____:
            fixed = fixed + 1
    print(title, "| cases:", len(cases), "| A:", a, "| B:", b, "| always 4:", fixed)

short = []
long = []
for case in CASES:
    if case[3] <= 3:
        short.append(case)
    else:
        long.append(case)

summary("the first 10", CASES[:10])
summary("all", CASES)
summary("short", short)
summary("long", long)
```

Before running it, predict what the first line will give. Then run it and compare with your counts from part 1.

- **`NameError` with `____`**: there is a gap left to fill.
- **`IndentationError`**: check that the lines keep their spaces.
- **The first line does not match your counts**: check which position in the list you used in each gap.

Write down, for the 60: right answers and percentage for A and B, and the same numbers by group.

- Does the same model win in both groups?
- Someone suggests changing the baseline to “always 8”, which gets 3 of these 60 right. What do you tell them?

**To pick up again:** save `measure.py` and your notes. Part 4 is added at the end of that file.

## 3. What was already in the training text (40 min)

In the 60 from part 2 there is no repeated or nearly repeated problem: we looked for them as reading 2 explains. To see a case where there are some, we change models. These two are small, you train them yourself in a second and their text is all in plain sight. The sentences were written for this class.

Both complete the last word of a sentence, by counting:

- **Pair** looks at one word: what came after `waters`.
- **Three** looks at three: what came after `club ana waters`. If it never saw those three, it answers `none`.

If there is a tie, the one that appeared first wins.

Before the program, look at the two lists in the code. Without running anything, find two sentences in `TEST` that are also in `TRAINING`, and one that is almost the same. Predict which of the two models benefits more from the repeated ones and why.

| Piece | What it gives |
| --- | --- |
| `"Ana Reads".lower()` | `"ana reads"`, all in lowercase |
| `"hello.".replace(".", "")` | `"hello"`: it changes each full stop for nothing |
| `"ana reads".split()` | the list `["ana", "reads"]` |
| `tokens[-1]` | the last item |
| `tokens[-4:-1]` | the three before the last one |
| `sentence in TEST` | `True` if that sentence, identical letter by letter, is in the list |
| `max(3, 5)` | `5`, the larger one |

Save this as `repeated.py`. The function `run_length` returns the longest run of consecutive words two sentences share. Complete the two `____`: which punctuation mark has to be removed and from what run a sentence counts as a near copy. The sentences have 7 words; the rule, set beforehand, is that 6 or more in a row is already a near copy.

```python
TRAINING = [
    "today at the club ana waters plants",
    "always at the square leo waters plants",
    "today at the school marta waters plants",
    "always at the club tito waters tomatoes",
    "today at the square ana drinks mate",
    "always at the club leo drinks mate",
    "today at the club marta drinks mate",
    "always at the school tito drinks coffee",
    "always at the school leo drinks mate",
    "today at the school ana reads stories",
    "always at the square tito reads stories",
    "today at the club leo reads newspapers",
    "always at the school marta reads poems",
    "today at the club tito cooks noodles",
    "always at the school leo cooks noodles",
    "today at the square marta cooks rice",
    "always at the club ana cooks soup",
    "today at the square leo plays guitar",
    "always at the club marta plays guitar",
    "today at the school tito plays guitar",
    "always at the square ana plays piano",
    "today at the school leo sweeps leaves",
    "always at the square marta sweeps leaves",
    "today at the square tito sweeps leaves",
    "always at the school ana sweeps papers",
]

TEST = [
    "always at the club tito waters tomatoes",
    "always at the school ana waters plants",
    "always at the club ana waters plants",
    "Always at the school tito drinks coffee.",
    "today at the square tito cooks noodles",
    "today at the club leo reads newspapers",
    "today at the square tito reads stories",
    "today at the school marta drinks mate",
    "Always at the school marta reads poems.",
    "today at the square marta waters tomatoes",
    "today at the square marta cooks rice",
    "always at the square tito plays guitar",
    "always at the square ana plays piano",
    "today at the school leo cooks noodles",
    "today at the school ana drinks juice",
    "Today at the square ana drinks mate.",
    "today at the club ana reads stories",
    "always at the school ana sweeps papers",
    "always at the club leo sweeps leaves",
    "always at the club marta cooks soup",
]

def clean(sentence):
    return sentence.lower().replace(____, "").split()

def train(sentences, length):
    counts = {}
    for sentence in sentences:
        tokens = clean(sentence)
        context = " ".join(tokens[-1 - length:-1])
        follower = tokens[-1]
        if context not in counts:
            counts[context] = {}
        row = counts[context]
        row[follower] = row.get(follower, 0) + 1
    return counts

def answer(counts, sentence, length):
    tokens = clean(sentence)
    context = " ".join(tokens[-1 - length:-1])
    row = counts.get(context, {})
    best = "none"
    for word in row:
        if best == "none" or row[word] > row[best]:
            best = word
    return best

def run_length(one, other):
    a = clean(one)
    b = clean(other)
    longest = 0
    for i in range(len(a)):
        for j in range(len(b)):
            length = 0
            while i + length < len(a) and j + length < len(b) and a[i + length] == b[j + length]:
                length = length + 1
            if length > longest:
                longest = length
    return longest

def likeness(sentence):
    longest = 0
    for seen in TRAINING:
        longest = max(longest, run_length(sentence, seen))
    return longest

pair_table = train(TRAINING, 1)
three_table = train(TRAINING, 3)

def compare(title, sentences):
    pair_right = 0
    three_right = 0
    fixed = 0
    for sentence in sentences:
        right = clean(sentence)[-1]
        if answer(pair_table, sentence, 1) == right:
            pair_right = pair_right + 1
        if answer(three_table, sentence, 3) == right:
            three_right = three_right + 1
        if right == "mate":
            fixed = fixed + 1
    print(title, "| cases:", len(sentences), "| pair:", pair_right, "| three:", three_right, "| always mate:", fixed)

identical = 0
for sentence in TEST:
    if sentence in TRAINING:
        identical = identical + 1
print("identical letter by letter:", identical)

compare("all", TEST)
no_copies = []
no_near_copies = []
for sentence in TEST:
    print(likeness(sentence), sentence, "| pair:", answer(pair_table, sentence, 1), "| three:", answer(three_table, sentence, 3))
    if likeness(sentence) < len(clean(sentence)):
        no_copies.append(sentence)
    if likeness(sentence) < ____:
        no_near_copies.append(sentence)
compare("without copies", no_copies)
compare("without copies or near copies", no_near_copies)
```

The output shows, for each sentence, the longest run and what each model answered. With 7, the whole sentence was in the training text.

1. How many copies does the letter-by-letter comparison find and how many does the run of 7? What do the ones the first one missed have?
2. Write down the right answers of both models with all the sentences, without copies, and without copies or near copies. Who wins in each count?
3. What did **Three** do with the 9 sentences left at the end? What does that show about its right answers?
4. “At the club, Ana gives the plants some water” says almost the same as a sentence in the training text. Would this program find it?

- **“without copies” gives 15 cases instead of 12**: `clean` is not removing the full stop. Check the first gap.
- **`SyntaxError`**: check that the punctuation mark is in quotes.

## 4. Drawing the same cases (30 min)

Go back to the ten cases from part 1. Instead of a bag, use these two strips of ten digits: each digit is the case that came up.

```text
draw 1: 7 0 3 3 8 5 9 2 6 3
draw 2: 4 1 9 6 0 4 2 8 3 7
```

1. For each draw, count the right answers of A and of B. If a case comes up three times, it counts three times. Who wins?
2. Can there be any draw of these ten cases in which B wins? Find the answer in the table from part 1, without drawing.

Now with the program. `random.Random(16)` creates a number generator with a seed: with the same seed the same numbers always come up. Its `random()` gives a number from 0 up to but not including 1. If you multiply it by 10 and remove the decimals with `int`, you get a position from 0 to 9: `int(0.37 * 10)` is `3`.

Add this at the end of `measure.py` and complete the two `____`:

```python
def draw(pairs, times, seed):
    chance = random.Random(seed)
    a_wins = 0
    tie = 0
    b_wins = 0
    for time in range(times):
        difference = 0
        for i in range(len(pairs)):
            place = int(chance.random() * ____)
            pair = pairs[place]
            difference = difference + ____
        if difference > 0:
            a_wins = a_wins + 1
        elif difference == 0:
            tie = tie + 1
        else:
            b_wins = b_wins + 1
    print("A wins:", a_wins, "| tie:", tie, "| B wins:", b_wins, "| A does not win:", tie + b_wins)

def build_pairs(cases):
    pairs = []
    for case in cases:
        pairs.append([is_right(case, 1), is_right(case, 2)])
    return pairs

draw(build_pairs(CASES[:10]), 1000, 16)
draw(build_pairs(CASES), 1000, 16)
draw(build_pairs(CASES), 1000, 17)
```

The three draws are of the ten cases, of the 60, and of the 60 with another seed. Before running it, predict where “A does not win” will be higher: with the ten or with the 60.

- Why does `draw` receive pairs and not two separate lists of right answers?
- Apply your rule to the 60. Is it enough to prefer A?
- With ten cases, A stops winning fewer times than with 60. Does that mean that ten cases are a better test? Use your answer about B and go back to how sure you said you were in part 1.
- The seed changed and the numbers changed. Does your decision change?

**To pick up again:** save the outputs and your decision with 60 cases.

## 5. The 1319 (20 min)

The original file has 1319 problems. Here they are already counted:

| Problems | Both | Only A | Only B | Neither |
| --- | --- | --- | --- | --- |
| All (1319) | 306 | 209 | 152 | 652 |
| Up to 3 steps (697) | 242 | 139 | 79 | 237 |
| 4 steps or more (622) | 64 | 70 | 73 | 415 |

Work out the right answers of A and of B in each row. Predict in which rows your rule will be met. Then add at the end of `measure.py`:

```python
def from_counts(both, only_a, only_b, neither):
    return [[1, 1]] * both + [[1, 0]] * only_a + [[0, 1]] * only_b + [[0, 0]] * neither

draw(from_counts(306, 209, 152, 652), 1000, 16)
draw(from_counts(242, 139, 79, 237), 1000, 16)
draw(from_counts(64, 70, 73, 415), 1000, 16)
```

`[[1, 0]] * 3` gives a list with three pairs `[1, 0]`. The three new lines go in the order of the table.

Write your decision in three sentences: which one you prefer and for which problems, with what numbers, and about which cases you cannot say anything. Name at least two kinds of cases this test does not have.

## 6. A model’s card (30 min)

This is an extract from the card of **Granite-4.2-8B**, a model IBM publishes for download. We read it on **December 23, 2026**, in [this version](https://huggingface.co/ibm-granite/granite-4.2-8b/blob/a7042144125ce5ae64f89610e8289647fc000b9a/README.md). You do not need to know each test: write down what the card says about it.

> **Developers:** Granite Team, IBM. **Release date:** August 25, 2026. **Parameters:** 8B. **License:** Apache 2.0.
>
> **Context length:** natively supports 128K (long-context extension to 512K).
>
> **Tested languages:** English, German, Spanish, French, Japanese, Portuguese, Arabic, Czech, Italian, Korean, Dutch, Chinese (other languages may work but have not been fully tested).
>
> **Built-in reasoning:** native chain-of-thought that significantly improves performance on math, coding, and complex multi-step problems.
>
> **Results** (the full card has more rows):
>
> | Test | 3B | 8B | 30B |
> | --- | --- | --- | --- |
> | AIME25 | 78.33 | 86.67 | 89.17 |
> | GPQA | 54.80 | 64.14 | 66.41 |
> | MMLU-Pro | 67.84 | 74.04 | 77.60 |
> | IFBench (prompt) | 74.33 | 79.33 | 77.17 |
> | RULER 64K | 67.52 | 80.99 | 89.96 |
> | RULER 128K | 55.30 | 71.41 | 81.38 |
>
> Evaluations are run with an evaluation framework based on NeMo Evaluator SDK.
>
> **Limitations:** primarily finetuned using instruction-response pairs mostly in English, but also multilingual data. Although this model handles multilingual dialog, its performance may vary compared to English. While aligned for safety, the model may occasionally produce inaccurate, biased, or unsafe responses.

Build the four-column table from reading 4 with **four** claims: the one about reasoning, the one about languages, the one about context and a row of results of your choice. Under “with what evidence” put only what is in the extract, or “not given”. Then answer:

1. What data are you missing to draw the IFBench cases and find out whether it is enough to prefer the 8B one to the 30B one?
2. What does the extract say about cases repeated between those tests and the training data?
3. Write one sentence about Spanish that the card does support and one that it does not.

Write down what is there and what is missing. There is no need to judge whoever made the model, and something that is not in the extract may be in another document.

> **Sources:** the answers in parts 1, 2, 4 and 5 are from [GSM8K](https://github.com/openai/grade-school-math), by Karl Cobbe et al. (OpenAI, 2021), [MIT license](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: only the final number was kept, the steps were counted and the first 60 problems were taken. The card is from [Granite-4.2-8B](https://huggingface.co/ibm-granite/granite-4.2-8b), Granite Team, IBM, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: extract. The sentences, the programs and the calculations are our own.
