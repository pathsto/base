---
original: 3fa6dcbc6754
---
# Splitting what is left in two

Fictional case. A club organizes an outing and works out the cost in eight steps:

1. The bus: 100 per person.
2. The insurance: 10 more per person.
3. The venue: 500 more.
4. The club’s contribution: 20 less per person.
5. The food: 50 more per person.
6. With 20 people or more, 300 less.
7. The cleaning: 60 more.
8. The booking: 40 more.

```python
def outing(people):
    amount = people * 100
    amount = amount + people * 10
    amount = amount + 500
    amount = amount - people * 20
    amount = amount + 50
    if people >= 20:
        amount = amount - 300
    amount = amount + 60
    amount = amount + 40
    return amount
print(outing(20), 3100)
```

`2150 3100` comes out. There are eight suspect steps.

## Choose the look that rules out the most

Looking has a cost: for each value you look at, you have to work out the expected one by hand. Choose the point that leaves half of the suspects on each side.

| Look | Hypothesis | Expected | You see | Left |
| --- | --- | --- | --- | --- |
| after step 4 | it starts in 1–4 | 2300 | 2300 | 5, 6, 7 and 8 |
| after step 6 | it starts in 5–6 | 3000 | 2050 | 5 and 6 |
| after step 5 | it starts in 5 | 3300 | 2350 | 5 |

Three looks for eight steps. One by one, from the beginning, it could have been seven. Step 5 adds 50 only once, and the request says per person.

The half is taken from **what is left**, not from the whole program. That is why the second look was at 6. With few values you can also show them all together. Splitting helps when there are many.

## What each result says

- **It does not match.** There is some mistake at that point or before. About what follows, you know nothing.
- **It matches.** What fails in this case starts later. It does not mean that everything before is right. If more than one value is used from there on, compare them all.

Searching by halves assumes that up to one point everything was right and that from there on everything is wrong. Like the water in the pipe. That is not always so.

**Two mistakes.** The same happened in the pipe. With the filter in stretch 3, tap 4 ran clean and you reached stretch 6. Stretch 2 was still making the water dirty. A filter after stretch 8 makes the outlet clean and leaves both stretches just as dirty.

It happens in the program too. If step 7 also subtracted 60, the same three looks would lead to step 5. Once it is corrected, 2980 would come out and not 3100. Halves find one mistake, not all of them. You correct that one and start again.

**A case that hides it.** With `outing(1)` step 5 gives the same right or wrong, because 50 for one person is 50. It matches at every point and the mistake is still there.

**A loop.** The same line is carried out on every pass, so “after line 5” is not a single point. You also have to say **on which pass**. And a value can be wrong and match again later. This tank holds up to 10 liters and the rest spills. Line 4 should not be there:

```python
def tank(loads):
    liters = 0
    for load in loads:
        if load > 3:
            liters = liters + load
        if liters > 10:
            liters = 10
    return liters
print(tank([3, 4, 8]), 10)
```

| At the end of pass | Expected | You see |
| --- | --- | --- |
| 1 | 3 | 0 |
| 2 | 7 | 4 |
| 3 | 10 | 10 |

The cap covered the difference. Someone who looks only at pass 3 says “all right up to here”, and pass 1 was already wrong.

## Complete the reason

Fictional case. A game asks for this: “Add up the jumps. Add a bonus of 10. If it goes over 50, it stays at 50. Double it. Subtract 5”.

```python
def mark(jumps):
    total = 0
    for jump in jumps:
        total = total + jump
    total = total - 10
    if total > 50:
        total = 50
    total = total * 2
    total = total - 5
    return total
print(mark([20, 15]), 85)
```

`45 85` comes out. Copy on your sheet and complete:

- I look after the cap. ____ is expected and I see ____. So the mistake starts in ____.
- I look after the loop. ____ is expected and I see ____. So it starts in ____.
- With `[40, 30]`, ____ is expected and ____ comes out. It does not show because ____.

Keep your answers for the check.

> **Source:** splitting the path of the data and looking in the middle adapts [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), from MIT course 6.031. That there has to be a single change from right to wrong, and that if there are several you find one of them, adapts [Bisection (software engineering)](https://en.wikipedia.org/w/index.php?title=Bisection_(software_engineering)&oldid=1388732152), by Wikipedia contributors, which explains it for versions of a program. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, programs, tables and examples of our own.
