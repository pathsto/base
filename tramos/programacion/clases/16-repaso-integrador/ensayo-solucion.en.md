---
original: cbbc3e973c22
---
# One answer for the rehearsal

You do not need to have used these words. Look for whether you said the idea.

**1. The plan.** I would write the days in a row and, next to each name, the last day that person watered. Each time a name appears again, I subtract and keep the shortest wait.

**2. The trace.**

| Round | `p` | `day` | `wait` | `shortest` | `last` at the end |
| --- | --- | --- | --- | --- | --- |
| 1 | Eva | 1 | — | 0 | Eva: 1 |
| 2 | Raúl | 2 | — | 0 | Eva: 1, Raúl: 2 |
| 3 | Eva | 3 | 2 | 2 | Eva: 3, Raúl: 2 |
| 4 | Eva | 4 | 1 | 1 | Eva: 4, Raúl: 2 |

It returns 1.

**3. The decision.** It can be used. At the start of each round, `last` has the last day of each person who has already watered. That is why each turn is compared with the previous one of the same person, and `shortest` keeps the shortest wait. One trace alone is not enough to say so; the reason is. I would test the empty list and one where nobody repeats: both give 0. I do not know whether the garden writes down the days when nobody watered, or whether there are two people with the same name. In both cases the function would give a wrong answer to what the garden wants to know.

If you answered “it depends” and named one of those two things as a condition, that is valid too.

**4. The variant.** The name and one condition change:

```python
def longest_rest(turns):
    last = {}
    longest = 0
    day = 0
    for p in turns:
        day = day + 1
        if p in last:
            wait = day - last[p]
            if wait > longest:
                longest = wait
        last[p] = day
    return longest
print(longest_rest(["Eva", "Raúl", "Noé", "Eva", "Raúl", "Raúl"]), 3)
```

`3 3` comes out. With that list, the shortest wait is 1. `longest == 0 or` is not needed: any wait is greater than 0. If you left it in, it also meets the request.

**5. The change.** Prediction: 2. `last` keeps Eva’s **first** day. In round 3 the wait is still 2. In round 4 it works out 4 − 1 = 3, which is not shorter. It is certain that nothing changes if nobody appears more than twice: with two turns, the first and the previous one are the same.

**Follow-up questions.**

- A wait is 1 or more, because there is one person per day. The 0 is free to mean “none yet”.
- 30 and 60: one round per day.
- That your explanation fits that list. It does not prove that it holds for all of them.

## Checklist to compare

| What | Did you say it? Copy the sentence |
| --- | --- |
| A plan without code, with what has to be remembered | |
| The complete trace, with `last` in each round | |
| A decision, with a reason that is not just the trace | |
| A case you would test and something you do not know | |
| A variant that meets the request, and how you would check it | |
| The prediction with a number and its reason, **before** looking | |
| With which lists the change goes unnoticed | |
| The answer to a follow-up question, with its reason | |

The empty lines tell you what to rehearse again. For that you need a case you do not know: ask someone to make one for you. A complete checklist does not replace the oral either, because nobody asked you about what did not occur to you.

All the material is our own.
