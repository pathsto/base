---
original: 33ffdbcfc10f
---
# When it does not match and when everything matches

## If a test does not match

There is a difference between what was expected and what came out. You do not know yet whose mistake it is. Someone writes the tests too.

1. **Go back to the request.** Read it again and redo the sum, without looking at the program.
2. **Look at the input.** Did you run the case you wanted?
3. **Decide** among three results:

| What you found | What you write down |
| --- | --- |
| The request confirms the expected result | Counterexample: the program does not meet it |
| The request says something else | The test was wrong. You correct the expected result and quote the sentence from the request |
| The request does not make it clear | A decision is missing. You ask whoever made the request |

Fictional case. A cinema asks for this: “Children under 6 do not pay. Everyone else pays 400”. Someone expects `price(6)` to give 0, and it gives 400. A 6-year-old is not under 6. The test was wrong. If you “fix” the function so that the test passes, you break a program that met the request.

What is not valid is changing the expected result **because** something else came out. You change it because the request says so.

## Finding is not fixing

A counterexample says **that** there is a fault. It does not say which line it is on. In this class, the work ends in a report that someone else can repeat: the input, the expected result with the sentence from the request, and what came out. If the correction is obvious, like a `>` that had to be `>=`, make it and **run all the tests again**, not only the one that failed.

## If everything matches

Write what you tested, not what you would like to have tested. Back to the museum, with the condition corrected:

> With 5, 19, 20, 21 and 30 people it returns what was asked. I chose those cases because of the change of price at 20. I did not test the other numbers, either between those or above 30. Nor 0 people: the request does not say what to do.

Compare it with “five tests, all fine: approved”. The number of tests does not say what was being looked for. Ten tests from 1 to 10 people pass with all three wrong versions from the previous reading.

To say something about **all** groups you need something else: to read the program and give a reason that holds for any of them, like the invariant of a loop. Tests and reasons help each other. Neither replaces the other. With card A in the opening, the reason is this: after each comparison you have the highest of the numbers you have already looked at.

## Decide before testing

Fictional case. A game asks for this: **“Add up the points of each round. If a round gives 0, what was collected so far is lost and play goes on”**. An assistant suggests this function.

```python
def score(rounds):
    total = 0
    for points in rounds:
        if points == 0:
            return 0
        total = total + points
    return total
```

And it adds: “When a 0 comes up it returns 0, because everything was lost. I tested it with `[5, 3]`, `[5, 0]` and `[0]`, and all three are right”.

Are the three tests true? Which wrong program do you suspect and which list separates it from the correct one? Keep your decision for the check.

## To take away

- The expected result is written before running and comes from the request.
- One counterexample is enough to say that it does not meet the request. Tests that pass do not prove that it always does.
- Choose a typical case, the boundary and each side, the empty one, repeats and one that separates the correct program from the likely wrong one.
- If it does not match, reread the request first. If it matches, write down what was left untested.

> **Source:** that tests also have to be correct according to the specification and that it pays to repeat them after each change adapts [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), from MIT course 6.031, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, the three results, the model report, programs and cases of our own.
