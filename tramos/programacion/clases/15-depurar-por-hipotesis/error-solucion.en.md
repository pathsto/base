---
original: 844848029248
---
# What each value says

Fictional cases. I would correct **K, N, Q and R**.

## Canoes

| Call | Expected | Returns | With `- 300` at the end of line 4 |
| --- | --- | --- | --- |
| `canoes(1, 0)` | 800 | 800 | 500 |
| `canoes(2, 3)` | 1600 | 1900 | 1600 |
| `canoes(4, 1)` | 2400 | 3300 | 3000 |

**J is correct.** 2 × 500 = 1000 is the right value at that point. What fails in this case starts later.

**K is false.** It fixes `canoes(2, 3)`, breaks `canoes(1, 0)`, which worked, and does not fix `canoes(4, 1)`. It makes up for the symptom of one case. I would sign: “With `- 300`, `canoes(2, 3)` gives 1600, but `canoes(1, 0)` gives 500 and 800 is expected. The bug is that line 4 charges the insurance per hour”.

**L is correct.** The insurance is added only once, at the end or at the beginning. Both give 800, 1600 and 2400.

## Steps

| At the end of pass | `day` | expected `times` | `times` you see |
| --- | --- | --- | --- |
| 1 | 300 | 0 | 1 |
| 2 | 200 | 0 | 1 |
| 3 | 400 | 1 | 2 |

**M is correct.** There is only one day and it has no previous one. 0 is expected and it returns 1. A case with a single pass leaves very little to search.

**N is false.** Both values are true. What does not hold is the conclusion: not matching on pass 2 says that it starts on 2 **or before**. On 1 you already saw 1 and 0 was expected. On 2, 200 does not beat 300 and nothing is added, as it should be. I would sign: “At the end of pass 1 you see 1 and 0 was expected. The failure starts on pass 1, because `previous` starts at 0 and the first day beats it”.

**O is correct.** On the first pass `0 > 0` gives `False` and the bug does not get to show.

Subtracting 1 at the end does not correct it either: `[300, 200, 400]` would give 1, but `[]` would give −1 and `[0, 500]`, 0. A possible correction is to start with `previous = None` and compare only if `previous != None`.

## Delivery

| Call | Expected | Returns |
| --- | --- | --- |
| `accepted([20, 5, 30])` | `[20, 5]` | `[5]` |
| `kilos([20, 5])` | 25 | 25 |
| `kilos([5])` | 5 | 5 |
| `charge([20, 5, 30])` | 250 | 50 |
| `charge([10, 5, 30])` | 150 | 150 |

**P is correct.** `kilos` alone is right with the list it should receive. What is missing is seeing which one it receives.

**Q is false.** The 5 shows in `kilos`, but it started earlier: `accepted` passed it `[5]` and the sum of that list is 5. I would sign: “`total` is at 5 because `kilos` receives `[5]` instead of `[20, 5]`. The failure starts on line 4”.

**R is false.** In `[10, 5, 30]` there is no parcel of exactly 20 kilos, and that is the only weight line 4 treats wrongly. It was going to come out right with the bug and without it. A test like that rules out nothing. I would sign: “`charge([10, 5, 30])` gives the expected result. To put `accepted` to the test you need a parcel of 20”.

The correction is `weight <= 20`. With it, `charge([20, 5, 30])` gives 250.

## What to look at

The values that N, Q and R quote are true. What fails is what is drawn from them. Before writing “it starts here” or “it is ruled out”, ask yourself what you would see if the failure started somewhere else.

The programs, tables and notes are our own.
