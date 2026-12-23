---
original: 1e4e5c714547
---
# The request decides

Fictional cases. I would correct **J, O, Q and R**.

## Elevator

| People | Expected | Returns | With `people <= 7` |
| --- | --- | --- | --- |
| 5 | `True` | `True` | `True` |
| 6 | `True` | `False` | `True` |
| 7 | `False` | `False` | `True` |

**J is false.** A test speaks about its own case and not about the ones next to it. With 6, `True` is expected, because 6 is the most allowed, and it returns `False`. I would sign: “With 5 and with 7 it returns what was asked; 6 is right where the rule changes and still has to be tested”.

**K is correct.** With 6 both give `True`. That mistake is shown by 7. The same case uncovers one fault and lets another through.

**L is correct.** `goes_up(6)` returns `False` and the request says it goes up. Twenty correct results do not erase that case.

## Till

| List | Expected | Returns |
| --- | --- | --- |
| `[]` | 0 | 0 |
| `[-30]` | -30 | 0 |
| `[100, -30]` | 70 | 100 |

**M is correct.** 0 is expected and it returns 0. It was a test worth doing, and it found nothing.

**N is correct.** With `[-30]`, −30 is expected and it returns 0. A short counterexample is easier to repeat and to explain.

**O is false.** 100 is what the function returns. The request says that refunds are added too: 100 − 30 = 70. I would sign: “For `[100, -30]` the expected result is 70, and it returns 100: it is a counterexample”.

## Shifts

| List | Expected | Returns | With `return None` at the end |
| --- | --- | --- | --- |
| `["Ana", "Ana"]` | `True` | `True` | `True` |
| `["Luz", "Ana", "Ana"]` | `True` | `True` | `True` |
| `["Ana", "Luz", "Ana"]` | `False` | `False` | `None` |
| `[]` | `False` | `False` | `None` |

**P is correct.** In both, `True` is expected. You need at least one list for which `False` is expected.

**Q is false.** The request says twice **in a row**. Ana appears twice, with Luz in between, so `False` is expected and that is what it returns. What was wrong was the test. I would sign: “With `["Ana", "Luz", "Ana"]` it returns what was asked”. In the library of reading 2, a list with that shape was a counterexample, because the request there was a different one.

**R is false.** With the empty list the loop does no rounds and the last line is carried out. It would return `None`, and `False` is expected. I would sign: “If the last line were `return None`, the test with the empty list would show it”. The empty list uncovered nothing in the till, and here it does.

The shifts function has no counterexample in this notebook. That does not prove that it is right. To trust it more, a reason helps: from the second round on, `previous` is the person right before in the list. So the comparison finds any pair in a row.

## What to look at

Notes J and R are settled by doing the test they take for granted. O and Q, by reading the request again. In none of them did you need to know which line to correct.

The programs, tables and notes are our own.
