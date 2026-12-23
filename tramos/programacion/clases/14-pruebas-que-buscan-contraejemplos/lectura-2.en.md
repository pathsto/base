---
original: bdffa9f97453
---
# Choosing the cases

You cannot test everything. It pays to choose a few cases that can go wrong for different reasons.

## The boundary and each side

Back to the museum, which charges 40 per person from 20 up. These three versions change a single condition, and all three are wrong. In bold, what does not match the request.

| People | Expected | `people > 20` | `people >= 19` | `people == 20` |
| --- | --- | --- | --- | --- |
| 5 | 250 | 250 | 250 | 250 |
| 19 | 950 | 950 | **760** | 950 |
| 20 | 800 | **1000** | 800 | 800 |
| 21 | 840 | 840 | 840 | **1050** |

The **boundary** is the value where the request changes its rule. You test that value and the one right next to it on each side. Between 19, 20 and 21 all three faults appear, and none of the three cases is enough on its own. The 5 is far from the change and shows none of them.

## The odd cases of a list

Fictional case. A library writes down the member number on each visit and asks for this: **“Tell me how many different people came”**. An assistant suggests:

```python
def distinct(visits):
    how_many = 0
    previous = None
    for member in visits:
        if member != previous:
            how_many = how_many + 1
        previous = member
    return how_many
```

The suggestion can come from a person or from an assistant. You treat it the same way: with the request beside it and tests of your own. A confident explanation is not a test.

| Kind of case | List | Expected | Returns |
| --- | --- | --- | --- |
| Typical | `[7, 9, 4]` | 3 | 3 |
| Empty | `[]` | 0 | 0 |
| Just one | `[7]` | 1 | 1 |
| Repeats together | `[7, 7, 9]` | 2 | 2 |
| Repeats apart | `[7, 9, 7]` | 2 | **3** |

The last one is a counterexample. Member 7 came twice, with someone else in between, and was counted twice. Notice that “I tested with repeats” was not enough: there were two ways of repeating.

## The case that separates

That last list did not come from luck. It came from these questions:

1. **Which wrong program would be easy to write?** One that only compares with the previous visit.
2. **With which input would it give something different from the correct one?** With a repeat that is not right beside.

If the correct program and the wrong one give the same with an input, that test does not help you decide between the two. Reading the code is useful for the first question. The expected result still comes from the request.

## Complete the reason

Fictional case. A school asks for this: **“Tell me whether all the grades are 6 or more”**. Someone suggests:

```python
def all_good(grades):
    for grade in grades:
        if grade >= 6:
            return True
    return False
```

Copy onto your sheet and complete:

- With `[8, 7]` ____ is expected and it returns ____. With `[3, 4]` ____ is expected and it returns ____.
- The wrong program I suspect looks at ____ instead of ____.
- With the list ____, ____ is expected and it returns ____, so it is a counterexample.
- With `[]` the request says ____. That is why I would write down ____.

Keep your answers for the check.

> **Source:** choosing cases that differ from each other, including boundaries, the empty case and repeats, and looking at the code to add cases adapt [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), from MIT course 6.031. The boundary value and the one on each side adapt [Boundary-value analysis](https://en.wikipedia.org/w/index.php?title=Boundary-value_analysis&oldid=1359209013), by Wikipedia contributors. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, programs, tables, the two questions and examples of our own.
