---
original: c7945ee4b89f
---

Part 1 has results. The solution appears from part 2 on. If you use an assistant, it also helps you review what it tells you.

If you ran `comprobar.en.py`, the calculations of parts 1 and 2 are already done, and you can go on to part 3. If you do not have Python on your machine, this is enough.

## 1. Your program

Paste these lines under your program and run it. On each line, the two numbers have to be the same.

```python
print(changes([], 10), 0)
print(changes([5], 10), 0)
print(changes([4, 6], 10), 0)
print(changes([6, 6, 6], 10), 2)
print(changes([11], 10), 0)
print(changes([12, 3], 10), 0)
print(changes([3, 12, 8], 10), 1)
print(changes([7, 10], 10), 1)
print(changes([3, 8, 3], 10), 2)
print(changes([5, 4], 7), 1)
print(changes([9, 7, 8, 6, 9, 7, 1, 8], 7), 3)
```

If one does not match, work it out on paper with the rules and look for the first round in which `left` is not what it should be. Fix it and run everything again before going on to part 2.

**Objective 3 is “achieved”** if all eleven match, if all your own tests match and if this is also true:

- `changes` returns the number with `return` and has no `print`.
- It does not modify the list it receives.
- It has no answers written in by hand for one list, such as `if cuts == [6, 6, 6]:`.
- You can say how much paper is left on the roll at the end of any round, with any list. Eleven cases do not prove it on their own.

## 2. Your tests

This program meets the request:

```python
def uses(cut, length):
    if cut > length:
        return 0
    return cut
def changes(cuts, length):
    left = length
    times = 0
    for cut in cuts:
        needs = uses(cut, length)
        if needs > left:
            times = times + 1
            left = length
        left = left - needs
    return times
```

**First run your tests with it.** If one does not match, its expected result is wrong: do the calculation again with the rules. **Objective 1 is “achieved”** when they all match. <!-- con-niveles If you did the essential version, you finish here: the rest of this part belongs to objective 2.-->

**Then make these changes one at a time.** Run your tests and go back to the correct program before the next one. With each change, at least one of your tests must **not** match. The first three are the faults of the program you got, each on its own.

| Version | Change | Rule it breaks | A test that uncovers it | Expected | Returns |
| --- | --- | --- | --- | --- | --- |
| A | line 10: `if needs >= left:` | 3 | `changes([4, 6], 10)` | 0 | 1 |
| B | line 13: put it inside an `else:` | 4 | `changes([6, 6, 6], 10)` | 2 | 1 |
| C | line 10: `if cut > left:` | 5 | `changes([11], 10)` | 0 | 1 |
| D | line 6: `left = 0` | 1 | `changes([5], 10)` | 0 | 1 |
| E | line 8: `for cut in sorted(cuts):` | 2 | `changes([3, 8, 3], 10)` | 2 | 1 |
| F | line 12: `left = left + length` | 4 | `changes([6, 6, 6], 10)` | 2 | 1 |
| G | line 2: `if cut >= length:` | 3 and 5 | `changes([7, 10], 10)` | 1 | 0 |
| H | line 3: `return length` | 5 | `changes([12, 3], 10)` | 0 | 1 |
| I | line 6: `left = 10` | 1 | `changes([5, 4], 7)` | 1 | 0 |
| J | between lines 8 and 9: `if cut > length:` and, inside it, `return times` | 5 | `changes([3, 12, 8], 10)` | 1 | 0 |

In version E, `sorted` builds another list with the same numbers, from smallest to largest. The classes did not cover it and you do not need it to solve the challenge.

Version B looks like this, from line 10 on:

```python
        if needs > left:
            times = times + 1
            left = length
        else:
            left = left - needs
```

**Objective 2 is “achieved”** when your tests uncover all ten. They do not have to be the ones in the table. If a version gets past you, cover the test column and look for an input of your own.

## 3. Which faults the program had

The line numbers are those of the program you got.

| Fault | Where it starts | What it does |
| --- | --- | --- |
| It is exactly enough and it changes anyway | line 9, `>=` | With `[4, 6]` there are 6 meters left, 6 are needed and it counts a change |
| It does not subtract after a change | lines 10 and 11 | The cut that forced the change uses no paper from the new roll. With `[6, 6, 6]` the second change is lost |
| A cut that does not fit causes a change | line 9, it compares `cut` | `uses` knows rule 5, but it is called too late, when the decision has already been made |

**Why the three tests passed.** `[3, 4]` does not reach any fault. `[8, 8]` changes only once and in the last round: what was not subtracted no longer shows. In `[4, 6, 5]` two faults hide each other. The 6 fitted exactly and it counts one change too many. As it does not subtract either, the 5 does not count the change that was needed. One too many and one too few give 1, the expected result.

That is why, if you fix the subtraction first, `changes([4, 6, 5], 10)` starts to give 2 and a test that used to match now fails. The fix is right: it brought the other fault into view.

**Another way to write it.** This program meets the request too. It first picks out the cuts that can be made and then counts the meters used, instead of the ones left:

```python
def possible(cuts, length):
    going = []
    for cut in cuts:
        if cut <= length:
            going.append(cut)
    return going
def changes(cuts, length):
    used = 0
    times = 0
    for cut in possible(cuts, length):
        if used + cut <= length:
            used = used + cut
        else:
            times = times + 1
            used = cut
    return times
```

If yours is different from both and passes part 1, it is valid.

**A reason for any list.** At the end of each round, `left` is the number of meters on the roll in place and `times` is the number of changes made so far. It holds at the start, by rule 1. In each round, a cut that does not fit needs 0 and changes nothing. If one that fits does not have enough, a change is added and the roll is whole again. In both cases what it needs is subtracted. On leaving the loop, the cuts covered are all of them.

## 4. Your explanation

This is to compare what you wrote in “In your own words”. You do not need to use the same words or the same input. Check whether these three things are there:

- **An allowed input** for which the program returns a different number, with the expected result and what it returns.
- **The round** in which it departs, with what `left` is at that moment and the rule that should apply.
- **The cause:** which line decides wrongly or what it fails to do. “It gives 1 and it should give 0” says what happened, and not why.

The program you got has three different causes. Explaining one of them well is enough:

- **With `[4, 6]` and `length` 10,** in the second round there are 6 meters left and the cut needs 6. It is exactly enough, but `>=` is also true when the two are equal, and it counts a change. 0 is expected and it returns 1.
- **With `[6, 6, 6]` and `length` 10,** in the second round it changes the roll correctly, but it does not subtract the 6 meters of that cut. `left` is 10 instead of 4, so in the third round it finds enough paper. 2 is expected and it returns 1.
- **With `[11]` and `length` 10,** in the first round the cut cannot be made and had to be skipped. The program compares the 11 meters with the 10 that are left before checking whether it fits, and counts a change. 0 is expected and it returns 1.

**If you wrote about your own program,** test your cause: change only that and run the same input. If it still does not match, the cause is another one or there is more than one.

## 5. What to do next

- <!-- con-niveles **The objectives of your version “achieved”:** the challenge is complete. That means all three in the full version, and 1 and 3 in the essential one.--><!-- sin-niveles -->**All three objectives “achieved”:** the challenge is complete.<!-- /sin-niveles --> Keep your tests and your program.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If you use an assistant and it tells you something else,** take its input, work out the expected result with the rules and run the two programs that meet the request, the one in part 2 and the one in part 3. If both match your calculation, the assistant was wrong.

> **Source:** the programs, the versions and the cases are our own.
