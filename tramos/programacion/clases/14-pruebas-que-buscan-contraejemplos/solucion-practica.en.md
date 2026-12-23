---
original: ce54a7d2391c
---
# What each case uncovers

Fictional cases. The outputs and messages come from running each program with Python 3.14.3. With 3.9.6, 3.11.11, 3.12.8 and 3.13.12 the same came out.

## 1. The boundary and each side

The three tests in the message pass: `300 300`, `500 500` and `None None`. The six cases:

| Kilos | Sentence of the request that decides | Expected | Prediction | Returns |
| --- | --- | --- | --- | --- |
| 1 | up to 2 | 300 | 300 | 300 |
| 2 | up to 2 | 300 | 300 | 300 |
| 3 | from 3 to 10 | 500 | 500 | 500 |
| 9 | from 3 to 10 | 500 | 500 | 500 |
| 10 | from 3 to 10 | 500 | `None` | `None` |
| 11 | more than 10 | `None` | `None` | `None` |

**The counterexample** is 10. If you read line 4 properly, your prediction already disagreed with the expected result before running.

**The correction:** line 4 becomes `if kilos <= 10:`. `if kilos < 11:` also works, because kilos are whole numbers. The six cases and the three from the message match.

**The three changes**, starting from the corrected function:

| Change | Uncovered by | Expected | Returns |
| --- | --- | --- | --- |
| line 2, `kilos < 2` | 2 | 300 | 500 |
| line 2, `kilos <= 3` | 3 | 500 | 300 |
| line 4, `kilos <= 11` | 11 | `None` | 500 |

Each one is uncovered by a single case. The tests in the message, with 1, 5 and 12, uncover none of the three. They did not uncover the original fault either.

The 1 and the 9 uncovered nothing here. With whole numbers, the rule changes between 2 and 3, and again between 10 and 11. Those four values are enough to surround both changes. If your table has only those four, it works too.

It does not show: what happens with 0 kilos or with negative numbers. The request starts at 1.

## 2. Which of the four?

In bold, what does not match.

| List | Expected | `cold_a` | `cold_b` | `cold_c` | `cold_d` |
| --- | --- | --- | --- | --- | --- |
| `[15, 8, 12]` | 2 | 2 | 2 | 2 | 2 |
| `[8, 15, 7]` | 1 | **3** | 1 | 1 | 1 |
| `[15, 12]` | 0 | 0 | 0 | **2** | 0 |
| `[10, 9]` | 2 | 2 | 2 | 2 | **1** |
| `[]` | 0 | 0 | 0 | 0 | 0 |

- `cold_a` keeps the **last** cold day. A list with two or more shows it.
- `cold_c` returns the number of days when none was cold. A list that is not empty and has no cold days shows it.
- `cold_d` counts the 10 as cold. A 10 before the first cold day shows it, or a 10 in a list with no cold days.
- `[15, 8, 12]` and `[]` uncover none. You know that after running. Against another wrong version, the empty one could have been useful.

**The minimum is two.** For example, `[10, 9, 8]` uncovers `cold_a`, which gives 3, and `cold_d`, which gives 1. 2 is expected. Then `[15, 12]` uncovers `cold_c`. `[10]`, which uncovers `cold_c` and `cold_d`, together with `[8, 15, 7]` also works.

It cannot be done with just one. To uncover `cold_c` there must be no cold day at all, and to uncover `cold_a` there must be at least two. No list meets both.

Using the minimum is not an obligation. With one test per suspicion it is easier to understand what went wrong.

**The one that passed everything is `cold_b`.** With the tests you can claim: “With those five lists it returns what was asked”. The reason for any list: each time the loop is about to do another round, `day` is the number of days visited and none of them was under 10 degrees. If one turns up, it is the first, and its number is returned. If the list runs out, there was none and 0 is returned. That reason comes from reading the program.

It does not show: what happens if something that is not a number comes in the list.

## 3. Two suggestions with an explanation

**The neighborhood.** The three tests are true: `square`, `river` and `river`. “It works in all cases” does not follow from there.

The boundary is the tie, where the difference in votes is 0. On each side, the square wins by one or the river wins by one:

| List | Difference | Expected | Returns |
| --- | --- | --- | --- |
| `["square", "square", "river"]` | square by 1 | `square` | `square` |
| `["square", "river"]` | 0 | `tie` | **`square`** |
| `["river", "square", "river"]` | river by 1 | `river` | `river` |

**The shortest counterexample** is `[]`. The request says that with no votes it is a tie, and it returns `square`. There is no shorter list. The shortest one with votes is `["square", "river"]`, or the other way round.

**With `"museum"`** it stops with `KeyError: 'museum'`. It is not a counterexample: the request says that people vote between the square and the river, and not what to do with anything else. It goes down as a question.

**A possible report:**

> It does not meet the request. With `["square", "river"]`, `tie` is expected, because the request says “if they have the same number”, and it returns `square`.
> With `[]` the same happens.
> We still have to ask what to do with a vote for another place.

**The workshop.** `0 0`, `0 100` and `200 200` come out. The one that does not match is the second, and **the test is wrong**. “The first 8 hours carry no surcharge”: with 8, 0 is expected. The surcharge starts in the ninth.

**With the proposed change** the tests for 7 and 8 pass, and now the one for 10 fails, which was correct: it returns 300 and it should be 200. The original function met the request in all three cases. The change breaks it to obey a wrong test.

**A set that works:**

| Hours | Expected | Why |
| --- | --- | --- |
| 7 | 0 | one side |
| 8 | 0 | the boundary, included in the first 8 |
| 9 | 100 | the other side, the first hour with a surcharge |
| 12 | 400 | far away, to see that it adds up for each hour |

It does not show: what happens with an extra half hour.

## 4. Tests first

The request has two boundaries. One is written: 3 days. The other comes from a sum: the cap of 400 is reached exactly at 11 days, because (11 − 3) × 50 = 400.

| `fine_one` | Expected | Why |
| --- | --- | --- |
| 0 | 0 | returned on time |
| 3 | 0 | boundary |
| 4 | 50 | first day that is charged |
| 10 | 350 | one day before the cap |
| 11 | 400 | the sum gives exactly the cap |
| 12 | 400 | the sum gives 450 and is cut |

| `fine_total` | Expected | Why |
| --- | --- | --- |
| `[]` | 0 | empty |
| `[5]` | 100 | just one |
| `[5, 5]` | 200 | repeated: they are two different returns |
| `[5, 2, 6]` | 250 | a mix, with one without a fine in the middle: 100 + 0 + 150 |
| `[20, 20]` | 800 | the cap twice |

**What each person would return:**

| Person | Test that separates it | Expected | Would return |
| --- | --- | --- | --- |
| 1, charges all the days | 4 | 50 | 200 |
| 2, no cap | 12 | 400 | 450 |
| 3, cap on the sum | `[20, 20]` | 800 | 400 |
| 4, only the first | `[5, 5]` | 200 | 100 |
| 5, asks “fewer than 3” | none | | |

The 11 does not separate person 1 or person 2: both give 400. `[5, 5]` does not separate person 3, because the sum does not reach the cap.

**Person 5 cannot be separated.** The only change is what happens with exactly 3 days: instead of returning 0, it works out (3 − 3) × 50, which is also 0. With any other number it does the same as the request. There is no counterexample because there is no mistake. It is another way of writing a program that meets the request, and no correct test has to reject it. If you tried several cases and wrote “I found none”, your answer is valid and says how far you got. What lets you go from “I found none” to “there is none” is the sum.

**A possible program:**

```python
def fine_one(days):
    if days <= 3:
        return 0
    amount = (days - 3) * 50
    if amount > 400:
        return 400
    return amount
def fine_total(delays):
    total = 0
    for days in delays:
        total = total + fine_one(days)
    return total
print(fine_one(3), 0)
print(fine_one(4), 50)
print(fine_one(10), 350)
print(fine_one(11), 400)
print(fine_one(12), 400)
print(fine_total([]), 0)
print(fine_total([5, 2, 6]), 250)
print(fine_total([20, 20]), 800)
```

Yours can be different. To check your work:

1. Each expected result is justified with a sentence from the request or with a sum.
2. You have 3 and 4 days for the first boundary, and 10, 11 and 12 for the second. Without the 10, a program that charges the cap one day early is not uncovered.
3. You have the empty list and one with two returns or more.
4. You have a list whose total fine, according to the request, goes over 400. Without it, person 3 is not uncovered.
5. Persons 1 to 4 fail in at least one of your tests, with the value you worked out.
6. Your program passes the tests in the two tables above.

**What is left.** For example: long lists and negative days were not tested. A possible question: can a book returned early arrive as a negative number?

## 5. The medal

I would not sign the report. With `[20, 30, 40, 0]`, `True` is expected, because the person trained three days in a row, and it returns `False`.

| After | `in_a_row` |
| --- | --- |
| 20 | 1 |
| 30 | 2 |
| 40 | 3 |
| 0 | 0 |

**What the report did well:** the expected results of the six tests are correct and all six match.

**What does not hold up:** “I used every kind of case. It is approved for any list”. In its three `True` tests, the days in a row reach the end of the list. A program that only looks at how the list **ends** passes all six. The case that separates that program from the correct one was missing. The list of kinds helps you get started. It does not replace the question “if it were wrong, where would it show?”.

You can sign either of these two, or another that says the same:

- “Rejected. With `[20, 30, 40, 0]` it returns `False` and the request expects `True`”.
- “Authorized only for lists in which every run of three days or more reaches the last day”. It meets the request, but it is a condition that is hard to guarantee.

It is not enough to ask for more tests without saying which. Nor does it hold up to reject it because `[20, 20, 20]` and `[20, 30, 40]` look alike: one test too many does not make it false.

It does not show: which line the fault is on, or that it is the only one.

The programs, tables, reports and rulings are our own.
