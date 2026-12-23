---
original: 59723f91513d
---
# The club’s helmets

**Allowed help: no help.** Pencil, paper and the readings from this class. Everything can be done on paper. All cases are fictional.

**If you want to run the programs,** use [Python Tutor](https://pythontutor.com/visualize.html): it is free, asks for no account and there is nothing to install. Leave Python 3.11, paste the function and add one line per test at the end, with the call and the expected result: `print(opening([4, -6, 3]), 2)`. Press *Visualize Execution* and then *Last*. Your program is sent to its server, so do not type personal data. If it does not open, try the console at [python.org/shell](https://www.python.org/shell/): paste the function, press *Enter* on an empty line and type the tests one at a time. If neither works, follow each call with a pencil and write down that you did not run it.

**Always in this order:** the expected result, which comes from the request; your prediction, which comes from reading the code; and only then, checking. Do not erase anything.

**Where to stop:** at the end of part 2.

## 1. The plan, without code (35 min)

A club lends bike helmets. Since there are helmets on loan from earlier days, during the day some people take helmets and others return them. The club asks for this:

> **“You receive the day’s moves, in order. A negative number is helmets that someone takes and a positive one, helmets that someone returns. Tell me how many helmets we have to open with, at least, so that no withdrawal falls short”.**

The moves are whole numbers. What is returned can be lent again right away.

1. **Understand (5 min).** Write the request in your own words: what goes in, what comes out and what does not matter. Does the order matter? Show it with two lists that have the same numbers.
2. **Small cases (10 min).** Solve `[-2]`, `[2, -2]`, `[4, -6, 3]`, `[-3, 2, -4, 5, -2]` and `[]` by hand. For each one show both halves: that your number is enough and which withdrawal falls short with one less. If your number is 0, say why there is no need to look at one less.
3. **Three shortcuts (10 min).** Someone proposes three quick ways. For each one look for a list where it fails and say whether it asks for too many helmets or too few.
   - Shortcut 1: add up all the moves. If the result is negative, open with what is missing. If not, with 0.
   - Shortcut 2: open with the largest withdrawal.
   - Shortcut 3: open with the sum of all the withdrawals.
4. **Your plan (10 min).** Write the steps to solve any list going through it **only once**. Say which number or numbers you keep written down. Then make up **five lists that try to break your plan**, each for a different reason. Next to each one, the expected result.

If after fifteen minutes you have no plan, draw the helmets in the cupboard as a line that goes up and down, supposing that you open with 0 and that you can owe helmets. Look at which point of the drawing answers the question. If it still does not come, write down how far you got and go on to part 2.

**To pick it up again:** keep the small cases, the plan and the five lists with their expected results. Do not change them after seeing code.

## 2. Someone else’s program (20 min)

Someone from the club sends this function and explains the idea: “I open with zero. Each time a withdrawal falls short, I add the ones that are missing. At the end I return all the ones I added”. Number the lines, starting from 1.

```python
def opening(moves):
    stock = 0
    added = 0
    for m in moves:
        stock = stock + m
        if stock < 0:
            added = added - stock
    return added
```

On line 7, `stock` is negative, so subtracting it adds: if `added` is 0 and `stock` is −4, it becomes 4.

1. Trace it with `[6, -2, -5, 4, -3]`. First write the expected result, by hand and without looking at the code. Then complete one row per round.

| Round | `m` | `stock` after line 5 | Does it enter the `if`? | `added` at the end |
| --- | --- | --- | --- | --- |
| 1 | 6 | ____ | ____ | ____ |
| ____ | ____ | ____ | ____ | ____ |

2. There cannot be −1 helmets in the cupboard. What does it mean for `stock` to be −1?
3. Which part of the list did not change `added`? Why?
4. The person who wrote it adds: “I tested it with `[4, -6, 3]`, with `[-2, 2]` and with `[]`. All three come out right”. Check it by following the three calls. What would you be willing to sign at this point? Write it in one sentence.

**To pick it up again:** keep the table and your sentence. **This is a good place to stop.**

## 3. Find, correct and defend (35 min)

1. **Test (8 min).** Write your prediction for your five lists and for the small cases in part 1. Then check. If any does not match the expected result, first read the request again. When you have a counterexample, look for the shortest one you can and say why there is no shorter one.
2. **Report (3 min).** Input, expected result with the sentence from the request, and what it returns.
3. **Locate (6 min).** Make the table for your counterexample. In which round does the function stop doing what its author says? Say which value you looked at. Write in one sentence **which lists it fails with**, not just which one.
4. **Three proposals (8 min).** Before checking, predict for each one what it returns with your counterexample and with `[-3, 2, -4, 5, -2]`. Go back to the original function between one and the next.
   - Proposal A: line 7 says `added = -stock`.
   - Proposal B: add `stock = 0` after line 7, inside the `if`.
   - Proposal C: line 6 says `if -stock > added:` and line 7, `added = -stock`.
5. **Defend (10 min).** Choose one that corrects the function, write it out in full and do **all** the tests again. Then defend it for any list: which sentence holds at the end of each round, why it starts, why it goes on and why it ends. Close with both halves: why what it returns is enough and why one less is not.

**If you get stuck.** If after eight minutes you have not been able to shorten the counterexample, try lists with two moves. If after five minutes the sentence for the defense does not come, complete this one: “For the moves already covered, `added` is ____ and `stock` is ____”.

**To pick it up again:** keep the report, your predictions and the defense.

## 4. Another version and another cost (25 min)

**First (17 min).** Another person sends this one. If it looks like your plan, answer all the same.

```python
def opening_b(moves):
    level = 0
    lowest = 0
    for m in moves:
        level = level + m
        if level < lowest:
            lowest = level
    return -lowest
```

On the last line, the minus sign changes the sign: if `lowest` is −4, it returns 4. If it is 0, it returns 0.

- Trace it with `[-3, 2, -4, 5, -2]`.
- The club asks: “There are never −5 helmets in the cupboard. Can we use a function that writes down impossible numbers?”. Authorize it, reject it or set a condition, with your tests and a reason.
- A week later, the club asks for something more: **“At every moment, also when we open, there must be at least 2 helmets in the cupboard”**. There are two proposals. **D:** the last line says `return 2 - lowest`. **E:** line 3 says `lowest = -2`. Predict what each one returns with `[-3, 2, -4, 5, -2]` and with `[5, -4]`, and then check. Which one meets the new request? Why?

**Second (8 min).** A third person works on paper. To know how many helmets there are after each move, they add up the list again from the first one to that one. At the end they choose the lowest, counting the 0 at the beginning too, and open with what is missing for that one to be at 0.

- Will their answer be different from yours?
- Count how many numbers they read in total with 4 moves. Predict how many with 8 and with 16, and then work them out. Compare with going through the list only once.
- Would you report it to the club as a mistake?

**To pick it up again:** keep everything. Before opening the solution, write which part of your defense seems weakest to you. Then compare. If there is a difference, first look for the row or the sentence where it appears.

> **Source:** the case, the programs and the instructions are our own. Of Python Tutor, by Philip Guo, only its use is described.
