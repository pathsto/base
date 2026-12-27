---
original: ad35287d34ff
---

You get a short program that does not meet its request. You write tests that uncover its faults and you fix it.

**If you did only the essential classes, there is a shorter version.** Making your tests uncover each fault uses classes 14 and 15, to go deeper: you can skip it. Hand in the tests you wrote and your fixed program, and validate with “essential”.

- **Allowed help: documentation.** The class readings and the [Python tutorial](https://docs.python.org/3.14/tutorial/controlflow.html) are fine. The assistant only comes in to validate.
- **Where to do it.** On [Python Tutor](https://pythontutor.com/visualize.html), with Python 3.11, free, with no account and nothing to install. If it does not open, use the console at [python.org/shell](https://www.python.org/shell/) or follow the calls with a pencil.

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

## What you hand in

A single text with two parts:

- **Your tests**, one per line, with the call and the expected result: `print(changes([3, 4], 10), 0)`. Write as many as you need. Write the expected result before running.
- **Your fixed program**, complete, without the `print` lines you added to look inside.

`changes` has to keep its name and its two parameters. You can write the rest however you like: add functions, remove `uses` or start from scratch.

Keep a copy of the program you got as well. Your tests have to work with both.

## If you validate with an assistant

- **Copy the text once your work is finished, and without reading it all:** it has the faults and several results.
- **Before you send it,** fill in the line “Version I did”, near the top: “essential” or “full”.
- **When it asks for your work,** paste your tests and your program in a single message.
- **For each objective it answers** “achieved” or “not yet”, with a specific case. In the essential version, objective 2 goes as “not applicable” and does not count.
- **If something is missing,** it gives you a hint and not the solution. Fix it, run all your tests again and paste your whole work once more.
- If you look for an input and cannot find it, say so: it shows it to you and you work out the expected result.
- **To check a case,** work out the expected result on paper, with the rules of the request, and run that call on Python Tutor. If it does not match what the assistant said, what you checked is what counts: show it and ask it to review its answer.
- **If it makes up rules, gives you the solution or stays confused,** start a new chat or validate with “Compare your solution”.

## If you get stuck

- **All your tests match with the program you got.** Take the rules one at a time and ask yourself: if the program broke this one, which list would show it? Go back to [reading 2 of class 14](../../clases/14-pruebas-que-buscan-contraejemplos/lectura-2.en.md).
- **You uncover the program’s faults, but another version gets past you.** Take a list of yours and change one thing only: the order, the `length`, or which cut comes after one that does not fit.
- **A test fails and you do not know why.** Write down what `left` should be at the end of each round and look for the first difference. Go back to [reading 2 of class 15](../../clases/15-depurar-por-hipotesis/lectura-2.en.md).
- **You fixed something and a test that used to pass now fails.** Check the expected result against the request before undoing anything. Go back to [reading 3 of class 15](../../clases/15-depurar-por-hipotesis/lectura-3.en.md).
- **Python stops with an error.** Read the last line and check the colons and the spaces of the line it marks.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the programs and the questions are our own. Trying a set of tests against changed versions of the program adapts the introduction of [Mutation testing](https://en.wikipedia.org/w/index.php?title=Mutation_testing&oldid=1392387244), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
