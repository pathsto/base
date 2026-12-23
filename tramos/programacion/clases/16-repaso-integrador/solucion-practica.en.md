---
original: 41b860e72d26
---
# One way to solve the helmets

Your plan and your lists may be different. What has to match are the expected numbers and the reasons.

## 1. The plan

**Understand.** Moves go in, in order. A number of helmets comes out, from 0 up. It does not matter who takes them. The order does matter: `[2, -2]` needs 0 and `[-2, 2]` needs 2, with the same numbers.

**Small cases.** “Levels” is how many helmets there would be after each move if you opened with 0 and could owe helmets.

| List | Levels | Minimum | With one less |
| --- | --- | --- | --- |
| `[-2]` | −2 | 2 | With 1, the withdrawal of 2 falls short |
| `[2, -2]` | 2, 0 | 0 | There is nothing less than 0 |
| `[4, -6, 3]` | 4, −2, 1 | 2 | With 1 there are 5 for a withdrawal of 6 |
| `[-3, 2, -4, 5, -2]` | −3, −1, −5, 0, −2 | 5 | With 4 there are 3 left for the withdrawal of 4 |
| `[]` | none | 0 | There is nothing less than 0 |

With the empty list, the request is enough to decide: there are no withdrawals, so with 0 none falls short.

**The three shortcuts.**

| Shortcut | List that rules it out | Gives | Expected | How it fails |
| --- | --- | --- | --- | --- |
| Add everything up | `[-2, 2]` | 0 | 2 | Too few: the end hides what happened in the middle. It never asks for too many |
| The largest withdrawal | `[-1, -1]` | 1 | 2 | Too few: two withdrawals in a row add up |
| The largest withdrawal | `[5, -4]` | 4 | 0 | Too many: it does not see the earlier return |
| Add up the withdrawals | `[2, -2]` | 2 | 0 | Too many: it does not see the return. It never asks for too few |

**A plan.** Suppose that you open with 0 and that you can owe helmets. Keep two numbers: how many helmets there are now and what the lowest number was, counting the 0 at the beginning. With each move update the first and then the second. At the end, open with what is missing for the lowest point to be at 0. There is another one just as good: open with 0 and, each time a withdrawal falls short, add the ones that are missing and go on from 0. At the end, open with all the ones you added.

**Five possible lists:** `[-1]`, the shortest one with a withdrawal; `[-3, 2, -4, 5, -2]`, with the lowest point in the middle; `[3, -1, -4]`, with the lowest point at the end; `[5, -4]`, which never goes below 0; and `[-1, -1]`, with withdrawals in a row. The expected results are 1, 5, 2, 0 and 2.

## 2. Someone else’s program

With `[6, -2, -5, 4, -3]` the levels are 6, 4, −1, 3 and 0. The expected result is 1.

| Round | `m` | `stock` after line 5 | Does it enter the `if`? | `added` at the end |
| --- | --- | --- | --- | --- |
| 1 | 6 | 6 | no | 0 |
| 2 | −2 | 4 | no | 0 |
| 3 | −5 | −1 | yes | 1 |
| 4 | 4 | 3 | no | 1 |
| 5 | −3 | 0 | no | 1 |

It returns 1.

For `stock` to be −1 means that one helmet is missing: people wanted to take one more than there were. Only round 3 changed `added`. In the other four what there was sufficed, also in the last one, which leaves the cupboard at exactly 0.

The three tests in the message are true: it returns 2, 2 and 0. You can sign: “With `[4, -6, 3]`, `[-2, 2]`, `[]` and `[6, -2, -5, 4, -3]` it returns what was asked for. I did not test others”.

## 3. The fault

**Report.** Input: `[-1, -1]`. The expected result is 2, “so that no withdrawal falls short”: with 1 helmet, there is nothing left for the second withdrawal. It returns 3. There is no shorter counterexample: the empty list comes out right, and with a single move it returns 0 or the number withdrawn.

| Round | `m` | `stock` after line 5 | Does it enter the `if`? | `added` at the end |
| --- | --- | --- | --- | --- |
| 1 | −1 | −1 | yes | 1 |
| 2 | −1 | −2 | yes | 3 |

In round 1 one helmet is missing and it is added: right. With that helmet added, the cupboard is at 0, and in round 2 **one** more is missing. The function never wrote down in `stock` the one it added. It sees −2 and adds two: it charges again a debt that was already paid.

If you answered round 1, that is valid too: `stock` is left at −1 there and, with the added helmet, it should be 0. Round 2 is the first one where `added` is wrong. With another list, they are the first and the second round with a negative level.

**Which lists it fails with.** With those that have two or more negative levels, counting from 0. They do not have to be two withdrawals: with `[-2, 1]` the levels are −2 and −1, 2 is expected and it returns 3. Nor is it enough to have two withdrawals: `[6, -2, -5, 4, -3]` has three and comes out right, because only one level is negative. The three tests in the message had one negative level or none. When it fails, it asks for too many.

With `[-3, 2, -4, 5, -2]` the expected result is 5 and it returns 11: `added` goes through 3, 4, 9, 9 and 11.

**The proposals.**

| Proposal | `[-1, -1]` | `[-2, 1]` | `[-3, 2, -4, 5, -2]` | What happens |
| --- | --- | --- | --- | --- |
| A | 2 | 1 | 2 | It does not correct it. It keeps the last debt, not the largest |
| B | 2 | 2 | 5 | It corrects it. After adding the missing ones, the cupboard is at 0 |
| C | 2 | 2 | 5 | It corrects it. It keeps the largest debt |

A fixes `[-1, -1]`, where the last debt is also the largest. Someone who tests only their counterexample accepts it. That is why all the tests are done again.

B and C are both valid. B does what the author said. This is B:

```python
def opening(moves):
    stock = 0
    added = 0
    for m in moves:
        stock = stock + m
        if stock < 0:
            added = added - stock
            stock = 0
    return added
print(opening([-1, -1]), 2)
print(opening([-2, 1]), 2)
print(opening([-3, 2, -4, 5, -2]), 5)
print(opening([3, -1, -4]), 2)
print(opening([5, -4]), 0)
print(opening([-1]), 1)
print(opening([4, -6, 3]), 2)
print(opening([-2, 2]), 2)
print(opening([]), 0)
print(opening([6, -2, -5, 4, -3]), 1)
```

`2 2`, `2 2`, `5 5`, `2 2`, `0 0`, `1 1`, `2 2`, `2 2`, `0 0` and `1 1` come out.

**The defense of B.** The sentence is: “For the moves already covered, `added` is the minimum you have to open with, and `stock` is what would be left in the cupboard if you opened with that number”.

- **It starts.** With no moves, the minimum is 0 and 0 are left.
- **It goes on, if there is enough for the new withdrawal or it is a return.** What worked still works, and with less an earlier withdrawal already fell short. `stock` is up to date.
- **It goes on, if it falls short.** Some helmets are missing. Opening with those extra ones raises all the moments equally: the earlier ones are still fine and this one is at exactly 0. With one less, this withdrawal falls short. `added` is the new minimum and `stock` is 0.
- **It ends.** The list has a fixed number of moves and each round uses one.
- **So.** On the way out, the sentence holds for the whole day.

**Both halves** are inside the sentence. It is enough, because no moment is below 0. One less is not, because the last time some were added the cupboard was left at exactly 0: with one less, one would have been missing. If none were ever added, it returns 0 and there is nothing less than 0.

If you chose C, the sentence changes: “`stock` is the level counting from 0 and `added` is the largest debt there was”. It starts: with no moves, both are 0. It goes on: if the new level is the largest debt, it is saved. If not, the earlier one is still the largest. The two halves are the ones for `opening_b`, in part 4: it is the same plan.

**What is left untested.** That the club writes down the moves in the order in which they happened. If the list is written down wrong, the function gives a right answer to another question.

## 4. The other version and the cost

| Round | `m` | `level` after line 5 | `lowest` at the end |
| --- | --- | --- | --- |
| 1 | −3 | −3 | −3 |
| 2 | 2 | −1 | −3 |
| 3 | −4 | −5 | −5 |
| 4 | 5 | 0 | −5 |
| 5 | −2 | −2 | −5 |

It returns 5. **It is authorized,** and the reason answers the club’s doubt. `level` does not say how many helmets there are. It says how many there are above or below the number at opening. Opening with more helmets raises all the levels equally:

- **It is enough.** Opening with 5, the lowest moment is at 0 and the others at 0 or more.
- **One less is not.** That moment would be at −1.

It gives the same as the corrected function with all the lists on this page. The reason is what lets you say “with any of them”.

**The new request.**

| Proposal | `[-3, 2, -4, 5, -2]` | `[5, -4]` |
| --- | --- | --- |
| Expected | 7 | 2 |
| D | 7 | 2 |
| E | 5 | 2 |

**D meets it.** Two more helmets at opening are two more at each moment: the lowest goes from 0 to 2. With one less it would be at 1. **E does not meet it.** It only makes sure that you never open with fewer than 2. With the first list it opens with 5 and in round 3 the cupboard is at 0. With `[5, -4]` it goes unnoticed, because that day you could open with 0.

**The third person** reaches the same answer: they look at the same levels. What changes is the work.

| Moves | Only once | Going back to the beginning |
| --- | --- | --- |
| 4 | 4 | 1 + 2 + 3 + 4 = 10 |
| 8 | 8 | 36 |
| 16 | 16 | 136 |

It is the corridor from the second reading in other clothes. It is not a mistake: the request says nothing about the work. I would mention it to the club as an improvement. On paper, with 16 moves, you notice it.

The programs, the tables and the reasons are our own.
