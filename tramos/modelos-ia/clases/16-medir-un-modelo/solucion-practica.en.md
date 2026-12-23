---
original: 6773976d1a0e
---
# What is enough and what is not

The outputs are from Python 3.14.3; with 3.9.6 the result was the same.

## 1. Ten answers by hand

- **Right answers:** A, 4 (cases 1, 3, 4 and 6). B, 2 (cases 3 and 6). Always 4: none.
- **Both:** 2 (3 and 6). **Only A:** 2 (1 and 4). **Only B:** 0. **Neither:** 6.
- **By group:** up to 3 steps there are five cases (0, 1, 3, 4 and 6): A gets 4 right and B, 2. With 4 steps or more there are another five (2, 5, 7, 8 and 9): neither gets any.

Choosing A or not choosing are both valid, if you wrote down how confident you are. The difference comes from two cases.

## 2. Sixty with a program

The two gaps are the correct answer, `case[0]`, and the fixed answer, `"4"`, in quotes:

```python
    if case[column] == case[0]:
        if case[0] == "4":
```

```text
the first 10 | cases: 10 | A: 4 | B: 2 | always 4: 0
all | cases: 60 | A: 20 | B: 18 | always 4: 0
short | cases: 36 | A: 18 | B: 14 | always 4: 0
long | cases: 24 | A: 2 | B: 4 | always 4: 0
```

A gets 20 out of 60 right (33%) and B, 18 out of 60 (30%). Up to 3 steps: 18 out of 36 (50%) against 14 out of 36 (39%). With 4 or more: 2 out of 24 (8%) against 4 out of 24 (17%). **It is not the same one that wins:** A is ahead on the short ones and B on the long ones, although there it is 2 cases against 4.

**“Always 8” will not do.** It was chosen by looking at the test answers. The fixed answer comes from the training data. In these 60 the count for “always 4” is 0 and it is fine to report it like that: in the 1319 it gets 35 right.

If you wrote `4` without quotes, the program runs and also gives 0, but for another reason: a text is never equal to a number. That is why the test with 8 helps: with `"8"` it gives 3 for the 60, and with `8` without quotes it stays at 0.

## 3. What was already in the training text

Three of the ones you can see by eye: `always at the club tito waters tomatoes`, `today at the club leo reads newspapers` and `Today at the square ana drinks mate.` Almost the same: `always at the club ana waters plants`, which in the training text starts with `today`. Others are valid too: compare with the output.

**Three** benefits more. If it saw the whole sentence, its three words of context lead it straight to that ending. **Pair** puts together everything that came after `waters` and answers the most repeated.

```python
    return sentence.lower().replace(".", "").split()
    if likeness(sentence) < 6:
```

```text
identical letter by letter: 5
all | cases: 20 | pair: 10 | three: 11 | always mate: 2
7 always at the club tito waters tomatoes | pair: plants | three: tomatoes
5 always at the school ana waters plants | pair: plants | three: none
6 always at the club ana waters plants | pair: plants | three: plants
7 Always at the school tito drinks coffee. | pair: mate | three: coffee
5 today at the square tito cooks noodles | pair: noodles | three: none
7 today at the club leo reads newspapers | pair: stories | three: newspapers
6 today at the square tito reads stories | pair: stories | three: stories
5 today at the school marta drinks mate | pair: mate | three: none
7 Always at the school marta reads poems. | pair: stories | three: poems
5 today at the square marta waters tomatoes | pair: plants | three: none
7 today at the square marta cooks rice | pair: noodles | three: rice
5 always at the square tito plays guitar | pair: guitar | three: none
7 always at the square ana plays piano | pair: guitar | three: piano
6 today at the school leo cooks noodles | pair: noodles | three: noodles
5 today at the school ana drinks juice | pair: mate | three: none
7 Today at the square ana drinks mate. | pair: mate | three: mate
5 today at the club ana reads stories | pair: stories | three: none
7 always at the school ana sweeps papers | pair: leaves | three: papers
5 always at the club leo sweeps leaves | pair: leaves | three: none
5 always at the club marta cooks soup | pair: noodles | three: none
without copies | cases: 12 | pair: 9 | three: 3 | always mate: 1
without copies or near copies | cases: 9 | pair: 6 | three: 0 | always mate: 1
```

1. Letter by letter, 5. With a run of 7, 8. The three that were missed start with a capital letter and end with a full stop.
2. This is the count:

| | Cases | Pair | Three | Always `mate` |
| --- | --- | --- | --- | --- |
| All | 20 | 10 | **11** | 2 |
| Without copies | 12 | **9** | 3 | 1 |
| Without copies or near copies | 9 | **6** | 0 | 1 |

3. It answered `none` on all 9. All its right answers were sentences it had already seen, whole or almost. With new sentences of this kind it is no use.
4. No. With the words in that sentence the longest run is short. The program finds identical texts, not sentences that say the same thing.

The baseline is always `mate` because it is the most repeated ending in the training text: 4 out of 25.

Saying “Three wins by one, 11 to 10” is a correct count on a badly built test.

## 4. Drawing the same cases

- **Draw 1:** A is right with 3, 3, 6 and 3: 4. B, with the same ones: 4. They tie.
- **Draw 2:** A is right with 4, 1, 6, 4 and 3: 5. B, with 6 and 3: 2. A wins.
- **B can never win.** Among the ten there is no case where only B is right. The best that can happen to it is a tie, when neither 1 nor 4 comes up.

```python
            place = int(chance.random() * len(pairs))
            difference = difference + pair[0] - pair[1]
```

`difference + (pair[0] - pair[1])` is also valid. The first gap takes the length of the list, not `10`: with `10` only the first ten cases come up. The numbers for the 60 would give “A does not win: 0” and the rule would tell you to choose A, the opposite of what is right.

```text
A wins: 0 | tie: 342 | B wins: 658 | A does not win: 1000
A wins: 889 | tie: 111 | B wins: 0 | A does not win: 111
A wins: 664 | tie: 99 | B wins: 237 | A does not win: 336
A wins: 639 | tie: 75 | B wins: 286 | A does not win: 361
```

- **The control** gives 0, 342 and 658. A cannot win, because no case was right only for A. There is a tie when B’s case does not come up in the 20 picks.
- **They go in pairs** because both answered the same case. If you drew each one’s right answers separately, you would compare A on some problems with B on others.
- **With 60 it is not enough.** A stops winning in 336 out of 1000, and the rule asked for 25 or fewer. The conclusion is “with these 60 there is not enough to prefer one”, not “they are the same”.
- **Ten are not a better test.** A stops winning 111 times and not 336 because the ten lack one type of case: the ones only B gets right. In the 60 there are 7. The draw cannot show what is not in the bag. Even so, 111 does not meet the rule either.
- **With another seed** it gives 361. The number changes and the decision does not.

## 5. The 1319

```text
A wins: 999 | tie: 0 | B wins: 1 | A does not win: 1
A wins: 1000 | tie: 0 | B wins: 0 | A does not win: 0
A wins: 383 | tie: 32 | B wins: 585 | A does not win: 617
```

| Problems | A | B | A does not win | Is the rule met? |
| --- | --- | --- | --- | --- |
| All | 515 (39%) | 458 (35%) | 1 | yes |
| Up to 3 steps | 381 (55%) | 321 (46%) | 0 | yes |
| 4 steps or more | 134 (22%) | 137 (22%) | 617 | no |

In the last row the one ahead is B, by 3. B wins in 585 draws, so it stops winning in 415: it does not meet the rule either.

A decision that holds up: “For problems like these, with up to 3 steps, I prefer A: 381 against 321 out of 697, and it did not stop winning in any of 1000 draws. With 4 steps or more, 134 against 137 is not enough to prefer either. I cannot say anything about problems in Spanish, about other subjects or about today’s models”.

Choosing A overall is also valid, if you make clear that the advantage comes from the short ones and depends on the mix: in a test where almost all the problems are long it could disappear.

That there are 0 in 1000 draws does not mean it is impossible. And if in part 4 you said “it is not enough”, you were not wrong: with 60 cases it was not enough.

## 6. A model’s card

One possible table. The date is the same in all of them: model from August 25, 2026, card read on December 23, 2026.

| What it claims | With what evidence | What it does not say |
| --- | --- | --- |
| Built-in reasoning significantly improves math and coding | Not given: the table does not compare the same model with and without reasoning | How much it improves and on which test |
| It was tested in twelve languages, Spanish among them | One overall number on a test in several languages, MMLU-ProX lite: 61.06. No results by language are given | How much it changes from one language to another. It warns that it may vary |
| 128K context, with an extension to 512K | RULER with 64K and with 128K: 80.99 and 71.41 | A result with more than 128K |
| 86.67 on AIME25 | The row in the table and the framework it was run with | How many questions, how many times it was run and how many a baseline gets right |

1. The answers of both models are missing, case by case, or at least how many cases each one alone got right, how many both and how many neither. With 79.33 and 77.17 you cannot make the draws.
2. Nothing. Write “the extract does not say”. You cannot conclude either that there are repeated cases or that there are not.
3. Supported: “The card names Spanish among the tested languages and warns that performance may vary compared to English”. Not supported: “In Spanish it gets 74 out of every 100 right on MMLU-Pro”, because the table does not say in which language it was measured.

Your sentences may be different. It is enough for each piece of evidence to be in the extract.

> **Sources:** [GSM8K](https://github.com/openai/grade-school-math), OpenAI, 2021, [MIT license](https://github.com/openai/grade-school-math/blob/master/LICENSE), and the card of [Granite-4.2-8B](https://huggingface.co/ibm-granite/granite-4.2-8b), IBM, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). The calculations are our own.
