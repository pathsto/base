---
original: e5dcdebee907
---

# Challenge 4 · Test and debug loops and functions

It covers classes 12 to 15 and can be solved with what you have seen up to class 15.

**If you did only the essential classes, there is a shorter version.** Making your tests uncover each fault uses classes 14 and 15, to go deeper: you can skip it. Hand in the tests you wrote and your fixed program, and validate with “essential”.

You get a short program that does not meet its request. You write tests that uncover its faults, you fix it, and you validate your work with an agent or with the cases for comparison. There is no written part and you do not have to wait for anyone.

- **Allowed help: documentation.** The class readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html) are fine. The assistant only comes in to validate.
- **Where to do it.** On [Python Tutor](https://pythontutor.com/visualize.html), with Python 3.11, free, with no account and nothing to install. If it does not open, use the console at [python.org/shell](https://www.python.org/shell/) or follow the calls with a pencil.
- **How long it takes.** Between an hour and an hour and a half. This is an estimate: we have not measured it yet. You can stop whenever you like and there is no limit on attempts.
- **It does not block anything.** You can go on to class 16 or to another stage even if you have not finished it.

## The request

Fictional case. A workshop cuts signs from a roll of paper and wants to know how many times it will have to change the roll.

1. It starts with a new roll of `length` meters. Putting it in does not count as a change.
2. It makes the cuts in the order of the list. Each cut uses its meters from the roll that is in place.
3. If what is left is enough, it cuts. If it is exactly enough, it cuts too.
4. If it is not enough, it changes the roll for a new one of `length` meters and makes that cut from the new one. Whatever was left of the old one is thrown away.
5. A cut of more meters than `length` cannot be made. It is skipped: it uses no paper and does not cause a change of roll.

`changes(cuts, length)` returns how many times the roll was changed. With the empty list it returns 0. It shows nothing on the screen and does not modify the list it receives.

**What can come in.** `cuts` is a list of whole numbers from 1 up, and it can be empty. `length` is a whole number from 1 up.

## The program you get

The person who wrote it says: “I tested it three times and it works”. The three tests match, and the program has more than one fault.

```python
def uses(cut, length):
    if cut > length:
        return 0
    return cut
def changes(cuts, length):
    left = length
    times = 0
    for cut in cuts:
        if cut >= left:
            times = times + 1
            left = length
        else:
            left = left - uses(cut, length)
    return times
print(changes([3, 4], 10), 0)
print(changes([8, 8], 10), 1)
print(changes([4, 6, 5], 10), 1)
```

## What you have to achieve

1. **The expected results come from the request.** In all your tests, the second number is the right one according to the five rules.
2. **Your tests uncover the faults.** For each fault in the program there is a test that uncovers it even when the others are already fixed. And if a program breaks one of the five rules, some test of yours does not match.
3. **Your program meets the request.** It returns the right result for any allowed input, not only for the ones you tested.

## What you hand in

A single text with two parts:

- **Your tests**, one per line, with the call and the expected result: `print(changes([3, 4], 10), 0)`. Write as many as you need. Write the expected result before running.
- **Your fixed program**, complete, without the `print` lines you added to look inside.

`changes` has to keep its name and its two parameters. You can write the rest however you like: add functions, remove `uses` or start from scratch.

Keep a copy of the program you got as well. Your tests have to work with both.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button, which keeps the spaces in the code. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your tests and your program, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific case. If something is missing, it gives you a hint and not the solution. Fix it, run all your tests again and paste your work once more.

**The agent can be wrong**, even when it sounds sure: it can get a calculation wrong, say it ran something it did not run, or approve too much. Do not believe it without looking:

- Ask it for the specific input, the expected result and what your program returned. Do that when it says “achieved” too.
- You check **the expected result** with the rules of the request, on paper.
- You check **what your program returns** by running that call on Python Tutor, step by step.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has inputs with their results for your program and faulty versions for your tests. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### Three more questions, if you like

[`autoevaluacion.en.json`](autoevaluacion.en.json) has three multiple choice questions about other cases. They are optional. The site does not show them yet: the file has the options and an `explicacion` (explanation) that says what happens with each one.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have the specific case that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **All your tests match with the program you got.** Take the rules one at a time and ask yourself: if the program broke this one, which list would show it? Go back to [reading 2 of class 14](../../clases/14-pruebas-que-buscan-contraejemplos/lectura-2.en.md).
- **You uncover the program’s faults, but another version gets past you.** Take a list of yours and change one thing only: the order, the `length`, or which cut comes after one that does not fit.
- **A test fails and you do not know why.** Write down what `left` should be at the end of each round and look for the first difference. Go back to [reading 2 of class 15](../../clases/15-depurar-por-hipotesis/lectura-2.en.md).
- **You fixed something and a test that used to pass now fails.** Check the expected result against the request before undoing anything. Go back to [reading 3 of class 15](../../clases/15-depurar-por-hipotesis/lectura-3.en.md).
- **Python stops with an error.** Read the last line and check the colons and the spaces of the line it marks.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the programs and the questions are our own. Trying a set of tests against changed versions of the program adapts the introduction of [Mutation testing](https://en.wikipedia.org/w/index.php?title=Mutation_testing&oldid=1392387244), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
