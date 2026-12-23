---
original: 231ce42892bf
---
# One round per element

Fictional case. A club has four ages written down and wants to know how many belong to people under 18.

```python
ages = [15, 40, 12, 18]
minors = 0
for age in ages:
    if age < 18:
        minors = minors + 1
print("Minors:", minors)
```

## The list

`[15, 40, 12, 18]` is a **list**: several values in order, between square brackets and separated by commas. Each value is an **element**. The same element can appear twice. `[]` is the empty list.

## The loop

`for age in ages:` means “for each element of `ages`, call it `age` and carry out what is shifted below”. That is a **loop** and each repetition is a **round**.

- Python takes the elements in order, one per round. In each one, `age` comes to refer to the next one.
- The lines shifted four spaces or more are **the body** of the loop. Python goes through them in every round.
- The first line that goes back to the margin is no longer repeated. It is carried out once, at the end.

That shift is called **indentation**. In Python it decides what is repeated.

## An if inside the loop

The `if` is the one from class 11: it works out the condition and carries out its branch if it gives `True`. What is new is that it is now in the body of the loop, so the question is asked in every round, with the `age` of that round. Line 5 has eight spaces because it depends on the `for` and also on the `if`. No `else` is needed here: if the condition gives `False`, there is nothing to do.

## The counter

`minors` is a **counter**: a variable that starts at 0 and adds 1 each time what you are looking for appears. One row per round:

| Round | `age` | `age < 18` | `minors` at the end of the round |
| --- | --- | --- | --- |
| before the loop | — | | 0 |
| 1 | 15 | `True` | 1 |
| 2 | 40 | `False` | 1 |
| 3 | 12 | `True` | 2 |
| 4 | 18 | `False` | 2 |

Then `Minors: 2` comes out.

If you add the element instead of adding 1, the variable gathers a total: `total = total + age`. It also starts at 0.

## Two lines that cannot go just anywhere

**Line 2 goes before the loop.** If you put it inside, as the first line of each round, the counter goes back to 0 with each age and what was counted is lost. At the end `Minors: 0` comes out, because 18 is not less than 18. Python does not warn you: the program runs.

**Line 6 goes at the margin.** With four spaces it becomes part of the body and comes out once per round: `Minors: 1`, `Minors: 1`, `Minors: 2` and `Minors: 2`. The last line is correct. The others are half-done counts.

## What is left out

Lists allow more things: asking for an element by its position, deleting, sorting. You do not need them for counting. Nor do all the elements have to be of the same type, although here they always are.

The Python rules are explained in our own words from [The Python Tutorial, section 3.1.3](https://docs.python.org/3.14/tutorial/introduction.html#lists) and [section 4.2](https://docs.python.org/3.14/tutorial/controlflow.html#for-statements), by the Python Software Foundation. Link only. The program, the table and the example are our own.
