---
original: 5a540f0e96f2
---
# How many are false and when it is better not to answer

The outputs are from Python 3.14.3. A difference of 1 in the last decimal is fine.

## 1. The club's sentences, by hand

| Current | Next and how many times |
| --- | --- |
| `<start>` | `Lola` 2, `Tito` 1, `Nina` 1 |
| `Lola` | `sings` 1, `dances` 1 |
| `Tito` | `sings` 1 |
| `Nina` | `dances` 1 |
| `sings` | `on` 2 |
| `dances` | `on` 2 |
| `on` | `Mondays` 1, `Fridays` 1, `Tuesdays` 1, `Thursdays` 1, `Saturdays` 1 |
| `Tuesdays` | `and` 1 |
| `and` | `on` 1 |
| the other four days | `<end>` 1 each |

There are four beginnings and four days that can close the sentence: **16 four-word sentences, 10 false**. T marks the ones from the text, N the new and true ones, and F the false ones.

| | Mondays | Fridays | Thursdays | Saturdays |
| --- | --- | --- | --- | --- |
| Lola sings on | T | F | N | F |
| Lola dances on | F | T | F | F |
| Tito sings on | F | F | N | F |
| Nina dances on | F | N | F | T |

**“Lola sings on Thursdays”** comes out 1 out of every 20 times: 2/4 × 1/2 × 1/5. **“Tito dances on Mondays”** never comes out: the `Tito` row only has `sings`.

**True and unable to come out:** “Tito sings on Tuesdays”. After `Tuesdays` there is always `and`. Others are valid too, such as “Lola sings on Mondays and on Thursdays”, because after `Mondays` there is always `<end>`.

It does not prove: how many false ones another text would give.

## 2. The complete list, with a program

The two parts are `add_row(row)` and `word not in schedule[who]`.

```text
true 0.05 Lola sings on Mondays
FALSE 0.05 Lola sings on Fridays
true 0.05 Lola sings on Thursdays
FALSE 0.05 Lola sings on Saturdays
FALSE 0.05 Lola dances on Mondays
true 0.05 Lola dances on Fridays
FALSE 0.05 Lola dances on Thursdays
FALSE 0.05 Lola dances on Saturdays
FALSE 0.05 Tito sings on Mondays
FALSE 0.05 Tito sings on Fridays
true 0.05 Tito sings on Thursdays
FALSE 0.05 Tito sings on Saturdays
FALSE 0.05 Nina dances on Mondays
true 0.05 Nina dances on Fridays
FALSE 0.05 Nina dances on Thursdays
true 0.05 Nina dances on Saturdays
FALSE 0.01 Lola sings on Tuesdays and on Mondays
FALSE 0.01 Lola sings on Tuesdays and on Fridays
FALSE 0.01 Lola sings on Tuesdays and on Thursdays
FALSE 0.01 Lola sings on Tuesdays and on Saturdays
FALSE 0.01 Lola dances on Tuesdays and on Mondays
FALSE 0.01 Lola dances on Tuesdays and on Fridays
FALSE 0.01 Lola dances on Tuesdays and on Thursdays
FALSE 0.01 Lola dances on Tuesdays and on Saturdays
FALSE 0.01 Tito sings on Tuesdays and on Mondays
FALSE 0.01 Tito sings on Tuesdays and on Fridays
true 0.01 Tito sings on Tuesdays and on Thursdays
FALSE 0.01 Tito sings on Tuesdays and on Saturdays
FALSE 0.01 Nina dances on Tuesdays and on Mondays
FALSE 0.01 Nina dances on Tuesdays and on Fridays
FALSE 0.01 Nina dances on Tuesdays and on Thursdays
FALSE 0.01 Nina dances on Tuesdays and on Saturdays
32 sentences, 25 false
false, by drawing: 0.65
{'true': 302, 'false': 647, 'cut': 51}
{'true': 282, 'false': 682, 'cut': 36}
```

- **32 sentences:** the 16 from before and another 16 with “on Tuesdays and on…”. There are **25 false and 7 true**: the 4 from the text and 3 new ones. If the sentence repeats “on Tuesdays and on”, it goes over 8 words and is left out.
- **25 out of 32 is 78.1%, and by drawing a false one comes out 65% of the time.** Sentences do not come out evenly: the short ones, 1 out of every 20 times; the long ones, 1 out of every 100. Almost all the long ones are false and they come out rarely.
- **In 1000 you expect about 650 false ones.** The two seeds give 647 and 682. The cut ones are those that went back to `Tuesdays` and did not finish within 8 words: about 40 are expected, 4%.
- **With “Tito sings on Thursdays”** the list does not change: 32 sentences and 25 false. That sentence brings no new pair. What changes is how often a false one comes out: it goes down from 65% to 61.7%. One more true sentence did not remove any false one.

It does not prove: that adding sentences always lowers that percentage. If it brings new pairs, it can add false ones.

## 3. Looking at more words

| Last two | Next and how many times |
| --- | --- |
| `sings on` | `Mondays` 1, `Tuesdays` 1 |
| `dances on` | `Fridays` 1, `Saturdays` 1 |
| `and on` | `Thursdays` 1 |
| `on Tuesdays` | `and` 1 |

**8 sentences** are left:

- From the text: all four.
- New and true: Nina dances on Fridays.
- False: Lola sings on Tuesdays and on Thursdays; Lola dances on Saturdays; Tito sings on Mondays.

With three words, `Lola sings on` and `Tito sings on` are already different rows. The four sentences from the text come out and no others.

| Looks at | Sentences | False | True ones that were not there |
| --- | --- | --- | --- |
| 1 word | 32 | 25 | 3 |
| 2 words | 8 | 3 | 1 |
| 3 words | 4 | 0 | 0 |

There are fewer false ones, and the new true ones are lost. With three words the model only repeats: it writes nothing false and nothing it was not given.

It does not prove: that three words are enough in another text, or that looking at more always lowers the false ones.

## 4. The exam

| Type | Without a penalty | Penalty 1 | Penalty 3 |
| --- | --- | --- | --- |
| P | 20 | 20 − 80 = −60 | 20 − 240 = −220 |
| Q | 60 | 60 − 40 = 20 | 60 − 120 = −60 |
| R | 90 | 90 − 10 = 80 | 90 − 30 = 60 |

1. Without a penalty it is better to answer all three. With penalty 1, Q and R. With penalty 3, only R.
2. In Q it makes no difference with **1.5**: 60 − 1.5 × 40 = 0.
3. Without a penalty A wins, 60 to 55. With penalty 1 B wins, 40 to 20. They tie with **0.2**: A has 5 more right answers and 25 more mistakes, and 5 / 25 = 0.2. Both end up at 52.
4. That A gave 40 false answers and B, 15. You cannot see either how many times each one answered “I don't know”.

It does not prove: which penalty is the fair one. That depends on how much harm a mistake does in each use.

## 5. Saved answers

1. **Both are wrong.** Josh: 5 weeks of 4 hours, 2 of 5 and 1 of 6: 20 + 10 + 6 = **36**. Sunny: 25 boxes of gingerbread at 6 are 150, and 26 of pie at 15 are 390: **540**.
2. **18 out of 20, 90%.** It stated 99.6 on average. It looks as if it states too much, but that is two mistakes in 20 answers: not enough to say how much. With all 500, the right answers go down to 76%.
3. The percentages:

   | Stated | Direct | With reasoning |
   | --- | --- | --- |
   | 100 | 92.2% | 99.1% |
   | 95 to 99 | 64.7% | 98% |
   | less than 95 | 50% | 78.3% |
   | All | 76% | 97.6% |

   It is closer in the run with reasoning. The 50% comes from two answers: it says nothing.

4. **The level is not useful:** where it stated 95 to 99 it got 64.7% right. **The order is useful in part:** where it stated 100 it got quite a few more right. The difference between writing 99 and writing 100 says more than the number.
5. With penalty 3:

   | Rule | Direct | With reasoning |
   | --- | --- | --- |
   | Answer all 500 | 380 − 3 × 120 = 20 | 488 − 3 × 12 = 452 |
   | Only where it stated 100 | 190 − 3 × 16 = 142 | 229 − 3 × 2 = 223 |

   In the direct one it is better to answer only with 100. With reasoning it is better to answer them all: the same rule would turn 259 correct answers into “I don't know” to avoid 10 mistakes.

6. The data show that, with **this** model and **these** problems, the second run got more right and stated numbers closer to what it got right. They do not let you talk about any model: there is only one. Nor do they say that it stays that way with another type of question. And between runs the date and the maximum number of tokens allowed also changed.

It does not prove: why each one was wrong. A wrong answer in arithmetic may have nothing to do with the mix in part 1. Nor that the rule you chose will add up to the same with other problems: you chose it by looking at these same answers.

## 6. The ferry

**It does not get signed.** No false sentence is needed. After `at` came `nine` twice and `eight` once. With the most likely rule, the assistant answers “nine” for all three ferries. With the blue one it is always wrong.

**The smallest test:** read the sentence about the blue in the text. It says “eight”, the same as the official timetable. If a false sentence had been loaded, it would say “nine”. That rules out the cause in the report.

**To check the mix:** remove the sentence about the green, which is true. The `at` row is left with `eight` 1 and `nine` 1, `eight` wins because it comes first and the blue comes out right. The answer changed without deleting anything false. If the sentence about the blue said “nine”, removing the one about the green would change nothing: it would still be “nine”.

Asking for “the red” and “the green” is not enough: they would also give “nine” with a false sentence about the blue.

**It must not keep answering like this.** A mistake takes away 4, so 80 right answers out of 100 are needed. With 70: 70 − 4 × 30 = **−50**. Sending people to look at the board gives 0. “Over half” is not the point that matters here.

**The confidence** always says 95 and it gets 70% right. It states too much. And since it is always the same number, it does not help to choose what to answer either.

**What I would do:** show the board instead of the answer. Answering only for the red and the green is valid too, if that is checked, and sending people to the board for the blue. Adding copies of the sentence about the blue is not enough: when `eight` wins, the other two will be wrong.

**Still unknown:** what people asked in the 100 queries and whether all the mistakes are about the blue one.

> **Sources:** the answers in part 5 come from [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), by Jonathan Beck, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE), and the problems, from [GSM8K](https://github.com/openai/grade-school-math), by Karl Cobbe and others, OpenAI, [MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Changes: selection and our own calculations. The rest is our own.
