---
original: 5dfc4ed98306
---
# What a test says and what it does not

Fictional case. A museum asks for this: **“Each person pays 50. In groups of 20 people or more, each one pays 40”**. Someone sends this function and writes: “I tested it and it works”.

```python
def total(people):
    if people > 20:
        return people * 40
    return people * 50
print(total(5), 250)
print(total(30), 1200)
```

A short review of class 13: `def` defines the function, `total(5)` calls it with `people` at 5 and `return` returns the result. Each `print` shows two numbers: what the function returns and what it has to give. `250 250` and `1200 1200` come out.

## A test has two parts

A **test** is an input and the **expected result**. The expected result has two rules:

- **It is written before running.**
- **It comes from the request**, with a sum done by hand. It does not come from the program.

If you run `total(20)`, see `1000` and write “expected: 1000”, the test passes. But you have only checked that the program does what it does. The request says 20 or more: 20 × 40 = 800.

You can also read the code and write down what it is going to return. That is a **prediction**. They are two different columns. If they already disagree on paper, you have found something before running.

| People | Expected, from the request | Prediction, from the code | Returns |
| --- | --- | --- | --- |
| 5 | 250 | 250 | 250 |
| 30 | 1200 | 1200 | 1200 |
| 20 | 800 | 1000 | 1000 |

## One is enough to say no

“This function does what was asked with any group” is about all groups. A case in which it does not is a **counterexample**, and a single one makes the sentence false. Here it is the group of 20. It does not matter how many tests passed before.

## Many are not enough to say yes

The tests with 5 and with 30 are true and do not show the fault. The fact that they pass says something small and certain: with 5 and with 30 it returns what was asked. It says nothing about the other groups. Edsger Dijkstra explained it in 1972: testing serves to show that there are bugs, not to show that there are none.

There is one exception: when you tested **all** the cases that exist. In class 11, a condition with two parts had four rows, and those four were everything. With numbers of people that cannot be done.

## Look for what contradicts

In Critical thinking one habit is worked on: we tend to look for what confirms what we already believe. It is called **confirmation bias**. You do not need to have done that stage. The same happens with a program: it is easy to test the cases in which you expect it to work.

Change the question. Instead of “what does it work with?”, ask yourself: **“If it were wrong, where would it show?”**.

> **Source:** the definition of counterexample is an adaptation from Wikipedia contributors, [Counterexample](https://en.wikipedia.org/w/index.php?title=Counterexample&oldid=1392841522), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and the one of the bias, from [Confirmation bias](https://en.wikipedia.org/w/index.php?title=Confirmation_bias&oldid=1392627802), under the same license. The definition of a test, with the result the specification requires, and the idea of trying to make the program fail adapt [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), from MIT course 6.031, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, program, table and examples of our own. Dijkstra’s idea is told in our own words from [The Humble Programmer](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html). Link only.
