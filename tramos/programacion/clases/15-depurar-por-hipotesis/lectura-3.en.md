---
original: 5eeeefdaa47c
---
# Correcting and checking that you broke nothing else

Fictional case. A rehearsal room charges by whole hours, from 1 up: **“The first 3 hours cost 500 in total. Each hour after that adds 100. No more than 900 is ever charged”**.

```python
def rehearsal(hours):
    extra = hours - 3
    amount = 500 + extra * 100
    if amount > 900:
        return 900
    return amount
```

There are five tests: 1, 3, 4, 7 and 8 hours. The first one fails. 500 is expected and it returns 300. A look after line 2 shows `extra -2`. With one hour there are no extra hours: 0 was expected. The failure starts there.

## Three corrections that fix the test

- **Ana** changes line 6 to `return amount + 200`.
- **Bruno** adds `if hours == 1:` with `return 500` at the beginning.
- **Carla** adds, after line 2, `if extra < 0:` with `extra = 0`.

In bold, what is not right:

| Hours | Expected | Ana | Bruno | Carla |
| --- | --- | --- | --- | --- |
| 1 | 500 | 500 | 500 | 500 |
| 3 | 500 | **700** | 500 | 500 |
| 4 | 600 | **800** | 600 | 600 |
| 7 | 900 | **1100** | 900 | 900 |
| 8 | 900 | 900 | 900 | 900 |
| 2 | 500 | **600** | **400** | 500 |

**Ana fixed the symptom.** She touched the place where the failure shows, with the number that case was missing. You notice it when you **repeat all the tests**, including the ones that already passed.

**Bruno fixed one case.** It passes all five tests. The sixth comes from the hypothesis: if the problem is that `extra` goes below 0, it must also fail with 2 hours. A good explanation announces other cases. Test them.

**Carla corrected the cause.** It is not the only way. Adding `if hours <= 3:` with `return 500` at the beginning works just as well with any number of hours. Two different corrections can both be right. The question is not whether it looks like yours. It is whether the reason holds for any input the request allows.

## One thing at a time

If you change two lines together and the test passes, you do not know which one was needed. If something breaks, you do not know which one broke it. Change one, run everything and write it down. If the change did not help, **undo it** before trying another.

Sometimes, while you are searching, you see another mistake. Write it down separately and go on with the one you have.

## Before closing

1. Run the test that failed and all the others.
2. Add to your tests the case that failed and the ones your hypothesis announced.
3. Look for the same cause in other lines of the program.
4. Take out the `print` lines you added for looking and run again.
5. Write where it showed, where it started, what you changed and what is left untested.

If another test fails after correcting, your change may have broken it. There may also be a second mistake that did not show before. Do not guess: it is a new hypothesis.

## Decide before testing

Fictional case. A tournament asks for this: **“You receive the points of each game, from 0 to 10. There is at least one. Return the total without counting the lowest game. If several are equal, only one is left out”**.

```python
def without_worst(points):
    total = 0
    worst = 0
    for p in points:
        total = total + p
        if p < worst:
            worst = p
    return total - worst
print(without_worst([8, 3, 5]), 13)
```

`16 13` comes out. Dina suggests that line 8 should say `return total - worst - 3`. Elio suggests that line 3 should say `worst = 10`.

Where does the failure start? Which suggestion do you accept and with which other list would you test it? Keep your decision for the check.

## To take with you

- Write the hypothesis before looking, with the value you would see and the one that rules it out.
- Look where what is left splits in two. One value that matches does not approve everything before it.
- Correct where the failure starts, one thing at a time. Then repeat all the tests and take out the `print` lines you added for looking.
- A correction is accepted for its reason, not because it fixes the case that failed.

> **Source:** not covering up the symptom, dealing with one bug at a time, looking for similar mistakes, taking out what was added for looking and repeating all the tests adapt [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), from MIT course 6.031. That a correction may work only for the case where the failure was seen adapts [Regression testing](https://en.wikipedia.org/w/index.php?title=Regression_testing&oldid=1379868633), by Wikipedia contributors. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, the closing list, programs, table and cases of our own.
